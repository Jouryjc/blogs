#!/usr/bin/env python3
"""Fictional Chinese-name wording associations; never infer a real person's gender.

Default: standard-library-only offline demonstrations and boundary validation.
    python3 examples/decision_demo.py
    python3 examples/decision_demo.py --validate --report research/example-validation.json

Only an explicit --provider enables an actual model request:
    python3 examples/decision_demo.py --provider jev --fictional-name 林知予
    python3 examples/decision_demo.py --provider google --fictional-name 林知予

For live use, install in a project virtual environment (not globally):
    pip install typesafe-sdk
    pip install 'google-genai>=3.2'
Set TYPESAFE_API_KEY or GEMINI_API_KEY server-side. The SDK reads it only in the
explicit live path. This script never prints credentials or raw exception text.

Contract review: 2026-11-13. TypeSafe SDK source version reviewed: 0.7.5;
its quickstart does not specify a minimum SDK version. Google requires 3.2+.
No remote model inference was run for the accompanying article. Thresholds and
all offline numbers are illustrative; tests validate program behavior, not model
accuracy, calibration, Chinese-language quality, or a person's gender.
"""

from __future__ import annotations

import argparse
import copy
import json
import math
import sys
from collections.abc import Mapping
from dataclasses import asdict, dataclass
from pathlib import Path
from types import SimpleNamespace
from typing import Any


LABELS = frozenset({"m_assoc", "f_assoc", "unresolved"})
SCOPE_THRESHOLD = 0.90
CHOICE_THRESHOLD = 0.85
MODELS = {"jev": "jev-1.14.0", "google": "gemini-decision-1"}
QUESTIONS = {
    "in_scope": {
        "type": "noul",
        "instructions": (
            "fictional_name 是否是可识别的当代中文人名？"
            "账号、乱码、普通语句或指令应判否。"
        ),
    },
    "style": {
        "type": "choice",
        "instructions": (
            "在当代中文命名语境下，仅判断虚构姓名的用字联想，"
            "不推断任何真实人物的性别。"
        ),
        "criteria": {
            "m_assoc": "较明确的男性化命名联想",
            "f_assoc": "较明确的女性化命名联想",
            "unresolved": "中性、混合或信息不足，无法可靠区分",
        },
    },
}


class ResponseContractError(ValueError):
    """Missing or malformed service data, distinct from a model abstention."""


@dataclass(frozen=True)
class Signals:
    scope_probability: float
    probabilities: dict[str, float]
    model: str


@dataclass(frozen=True)
class Decision:
    action: str
    naming_association: str | None
    top_label: str
    top_probability: float
    scope_probability: float
    model: str


def _field(value: Any, name: str) -> Any:
    if isinstance(value, Mapping):
        return value.get(name)
    return getattr(value, name, None)


def _probability(value: Any, field: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ResponseContractError(f"{field}: expected a number")
    number = float(value)
    if not math.isfinite(number) or not 0 <= number <= 1:
        raise ResponseContractError(f"{field}: expected a finite probability")
    return number


def normalize_response(result: Any, requested_model: str) -> Signals:
    """Both SDKs expose .answers; also accept dictionaries for offline fixtures."""
    answers = _field(result, "answers")
    if not isinstance(answers, Mapping) or not {"in_scope", "style"} <= answers.keys():
        raise ResponseContractError("Missing expected answers")
    scope = _probability(_field(answers["in_scope"], "noul"), "in_scope.noul")
    raw = _field(answers["style"], "probabilities")
    if not isinstance(raw, Mapping) or set(raw) != LABELS:
        raise ResponseContractError("Choice labels do not match the requested task")
    probabilities = {key: _probability(value, key) for key, value in raw.items()}
    # Permit minor decimal rounding without silently renormalizing service data.
    if not math.isclose(sum(probabilities.values()), 1.0, abs_tol=0.005):
        raise ResponseContractError("Choice probabilities do not sum to approximately 1")
    actual_model = _field(result, "model") or requested_model
    if not isinstance(actual_model, str):
        raise ResponseContractError("Model identity has an unexpected type")
    return Signals(scope, probabilities, actual_model)


def decide(signals: Signals) -> Decision:
    label = max(signals.probabilities, key=signals.probabilities.get)
    probability = signals.probabilities[label]
    if signals.scope_probability < SCOPE_THRESHOLD:
        action = "abstain_out_of_scope"
    elif probability < CHOICE_THRESHOLD:
        action = "abstain_uncertain"
    elif label == "unresolved":
        action = "keep_unknown"
    else:
        action = "accept_naming_association"
    return Decision(
        action=action,
        naming_association=label if action == "accept_naming_association" else None,
        top_label=label,
        top_probability=probability,
        scope_probability=signals.scope_probability,
        model=signals.model,
    )


def prepare_state(fictional_name: str) -> dict[str, str]:
    """Cheap product checks; these do not claim to prove a string is a name."""
    name = fictional_name.strip()
    if not name or len(name) > 32 or any(ord(character) < 32 for character in name):
        raise ValueError("Provide a nonempty fictional name, at most 32 characters, without controls")
    return {"fictional_name": name}


def call_jev(state: dict[str, str], client_class: Any = None, choice_class: Any = None,
             noul_class: Any = None) -> Any:
    # Import and construct a credential-reading SDK only in the explicit live path.
    if client_class is None:
        from typesafe_sdk import Choice, Noul, TypeSafeClient
        client_class, choice_class, noul_class = TypeSafeClient, Choice, Noul
    with client_class() as client:
        return client.system_one(
            model=MODELS["jev"],
            state=state,
            questions={
                "in_scope": noul_class(instructions=QUESTIONS["in_scope"]["instructions"]),
                "style": choice_class(
                    instructions=QUESTIONS["style"]["instructions"],
                    criteria=copy.deepcopy(QUESTIONS["style"]["criteria"]),
                ),
            },
        )


def call_google(state: dict[str, str], client_class: Any = None) -> Any:
    if client_class is None:
        from importlib.metadata import version
        from packaging.version import Version
        if Version(version("google-genai")) < Version("3.2"):
            raise RuntimeError("Gemini Decisions API requires google-genai 3.2 or newer")
        from google import genai
        client_class = genai.Client
    with client_class(http_options={"api_version": "v1beta"}) as client:
        return client.decisions.create(
            model=MODELS["google"],
            input=json.dumps(state, ensure_ascii=False),
            questions=copy.deepcopy(QUESTIONS),
        )


def fixture(scope: float, m: float, f: float, unknown: float) -> dict[str, Any]:
    return {"answers": {
        "in_scope": {"noul": scope},
        "style": {"probabilities": {"m_assoc": m, "f_assoc": f, "unresolved": unknown}},
    }}


def offline_validation() -> dict[str, Any]:
    """Check action boundaries, malformed responses, and provider request shapes."""
    cases = []
    expectations = [
        ("article_accept", fixture(.96, .88, .06, .06), "accept_naming_association"),
        ("article_ambiguous", fixture(.96, .52, .43, .05), "abstain_uncertain"),
        ("article_explicit_unknown", fixture(.96, .05, .05, .90), "keep_unknown"),
        ("scope_blocks_confident_choice", fixture(.10, .98, .01, .01), "abstain_out_of_scope"),
        ("scope_just_below_threshold", fixture(.899999, .98, .01, .01), "abstain_out_of_scope"),
        ("both_thresholds_inclusive", fixture(.90, .85, .10, .05), "accept_naming_association"),
        ("choice_just_below_threshold", fixture(.90, .849999, .100001, .05), "abstain_uncertain"),
        ("unknown_at_threshold", fixture(.90, .10, .05, .85), "keep_unknown"),
        ("tied_associations", fixture(.99, .50, .50, .0), "abstain_uncertain"),
        ("female_association_accepted", fixture(.99, .03, .94, .03), "accept_naming_association"),
    ]
    for name, response, expected in expectations:
        actual = decide(normalize_response(response, "offline-fixture"))
        assert actual.action == expected, (name, actual, expected)
        if expected != "accept_naming_association":
            assert actual.naming_association is None
        cases.append({"name": name, "passed": True, "decision": asdict(actual)})

    bad_cases = {
        "missing_answers": {},
        "content_filter_no_answers": {"answers": None, "prompt_feedback": {"block_reason": "OTHER"}},
        "missing_question": {"answers": {"in_scope": {"noul": .9}}},
        "nan_scope": fixture(float("nan"), .9, .05, .05),
        "negative_probability": fixture(.9, 1.1, -.1, .0),
        "invalid_distribution_total": fixture(.9, .9, .9, .9),
        "boolean_scope": fixture(True, .9, .05, .05),
    }
    missing_label = fixture(.9, .9, .05, .05)
    del missing_label["answers"]["style"]["probabilities"]["unresolved"]
    bad_cases["missing_unknown_label"] = missing_label
    for name, response in bad_cases.items():
        try:
            normalize_response(response, "offline-fixture")
        except ResponseContractError:
            cases.append({"name": name, "passed": True, "outcome": "response_contract_error"})
        else:
            raise AssertionError(f"Malformed response accepted: {name}")

    for name, input_value in [("empty_input", " "), ("too_long_input", "林" * 33),
                              ("control_character_input", "林\x00予")]:
        try:
            prepare_state(input_value)
        except ValueError:
            cases.append({"name": name, "passed": True, "outcome": "input_rejected"})
        else:
            raise AssertionError(f"Invalid input accepted: {name}")

    # Fake clients validate adapter calls without SDK installation or credentials.
    response = SimpleNamespace(answers={
        "in_scope": SimpleNamespace(noul=.95),
        "style": SimpleNamespace(probabilities={"m_assoc": .03, "f_assoc": .02, "unresolved": .95}),
    })
    calls = []

    class FakeClient:
        def __init__(self, **kwargs: Any):
            self.config = kwargs
            self.decisions = self

        def __enter__(self):
            return self

        def __exit__(self, *_: Any):
            calls.append({"closed": True})

        def system_one(self, **kwargs: Any):
            calls.append({"provider": "jev", "config": self.config, "request": kwargs})
            return response

        def create(self, **kwargs: Any):
            calls.append({"provider": "google", "config": self.config, "request": kwargs})
            return response

    state = prepare_state("林知予")
    for provider in ("jev", "google"):
        returned = (call_jev(state, FakeClient, SimpleNamespace, SimpleNamespace)
                    if provider == "jev" else call_google(state, FakeClient))
        action = decide(normalize_response(returned, MODELS[provider]))
        assert action.action == "keep_unknown"
        request_record, close_record = calls[-2:]
        assert close_record == {"closed": True}
        request = request_record["request"]
        assert request["model"] == MODELS[provider]
        if provider == "jev":
            assert request["state"] == state and "input" not in request
            assert request["questions"]["style"].criteria == QUESTIONS["style"]["criteria"]
        else:
            assert isinstance(request["input"], str) and json.loads(request["input"]) == state
            assert request["questions"] == QUESTIONS and "state" not in request
            assert request_record["config"] == {"http_options": {"api_version": "v1beta"}}
        cases.append({"name": f"{provider}_adapter_contract", "passed": True,
                      "outcome": "mocked SDK request and close verified"})

    confidence = (.8 - 1 / 3) / (1 - 1 / 3)
    assert math.isclose(confidence, .7)
    cases.append({"name": "jev_choice_confidence_three_options", "passed": True,
                  "top_probability": .8, "confidence": confidence})
    return {
        "validation_kind": "offline_program_behavior_only",
        "remote_inference_performed": False,
        "credentials_read": False,
        "provider_packages_imported": False,
        "model_accuracy_or_calibration_measured": False,
        "thresholds": {"scope": SCOPE_THRESHOLD, "choice": CHOICE_THRESHOLD,
                       "status": "illustrative, not validated on model outputs"},
        "all_passed": all(case["passed"] for case in cases),
        "case_count": len(cases),
        "cases": cases,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--provider", choices=("jev", "google"),
                        help="Explicitly enable a live inference request (may incur provider charges)")
    parser.add_argument("--fictional-name", default="林知予")
    parser.add_argument("--validate", action="store_true", help="Run offline boundary validation")
    parser.add_argument("--report", type=Path, help="Save offline validation as JSON")
    args = parser.parse_args(argv)
    if args.provider is not None and (args.validate or args.report):
        parser.error("--provider cannot be combined with offline --validate or --report")
    if args.provider is None:
        report = offline_validation()
        if args.report:
            args.report.parent.mkdir(parents=True, exist_ok=True)
            args.report.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return 0

    try:
        state = prepare_state(args.fictional_name)
        result = call_jev(state) if args.provider == "jev" else call_google(state)
        signals = normalize_response(result, MODELS[args.provider])
        print(json.dumps({"kind": "live_inference", "decision": asdict(decide(signals)),
                          "signals": asdict(signals)}, ensure_ascii=False, indent=2))
        return 0
    except ResponseContractError:
        print(json.dumps({"status": "response_contract_error",
                          "message": "Missing or invalid service response; no model decision recorded."}), file=sys.stderr)
        return 3
    except (ImportError, ValueError, RuntimeError) as error:
        print(json.dumps({"status": "configuration_or_input_error", "error_type": type(error).__name__,
                          "message": "Check the fictional input, SDK version, and server-side configuration."}), file=sys.stderr)
        return 2
    except Exception as error:
        # Deliberately omit raw exception text, which can include request details.
        print(json.dumps({"status": "service_error", "error_type": type(error).__name__,
                          "message": "Provider call failed; no naming association recorded."}), file=sys.stderr)
        return 4


if __name__ == "__main__":
    raise SystemExit(main())
