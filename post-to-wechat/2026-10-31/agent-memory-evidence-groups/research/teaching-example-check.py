"""Check only the article's synthetic grouping rule; no Zep API or NLP involved."""
import json
from collections import defaultdict
from pathlib import Path

S1 = ('O17', '购买', 'X')
S2 = ('O17', '对应安装单', 'I9')
records = {
    'E1': {S1, ('O17', '包含', '上门安装')},
    'E2': {S1, S2},
    'E3': {S2, ('I9', '排期', '周六')},
    'E4': {('O18', '咨询', 'X')},
}

def groups(rows):
    owners = defaultdict(set)
    for episode, signatures in rows.items():
        for signature in signatures:
            owners[signature].add(episode)
    neighbors = {episode: set() for episode in rows}
    for shared in owners.values():
        for episode in shared:
            neighbors[episode].update(shared - {episode})
    unseen, result = set(rows), []
    while unseen:
        pending, component = [min(unseen)], set()
        while pending:
            episode = pending.pop()
            if episode in component:
                continue
            component.add(episode)
            pending.extend(neighbors[episode] - component)
        unseen -= component
        result.append(sorted(component))
    return sorted(result)

cases = [
    ('original', records, [['E1', 'E2', 'E3'], ['E4']]),
    ('different_order_same_relation', {**records, 'E4': {('O18', '购买', 'X')}}, [['E1', 'E2', 'E3'], ['E4']]),
    ('remove_bridge', {k: v for k, v in records.items() if k != 'E2'}, [['E1'], ['E3'], ['E4']]),
]
results = []
for name, data, expected in cases:
    actual = groups(data)
    assert actual == expected, (name, actual)
    results.append({'case': name, 'groups': actual, 'passed': True})
report = {'scope': 'Synthetic complete-signature grouping only; not a Zep test', 'cases': results}
Path(__file__).with_suffix('.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
print(json.dumps(report, ensure_ascii=False))
