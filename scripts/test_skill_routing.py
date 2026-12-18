"""List routing cases or grade single-turn, redacted JSONL traces offline."""
import argparse
import csv
import json
from pathlib import Path
import re
import shlex

HERE = Path(__file__).resolve().parent
SKILLS = HERE.parent / 'skills'


def cases():
    with (HERE / 'routing.tsv').open(encoding='utf-8') as data:
        return list(csv.DictReader(data, delimiter='\t'))


def read_target(item, root):
    """Only accept a successful plain cat of one installed manifest."""
    command = item.get('command')
    if not isinstance(command, str):
        return None
    words = shlex.split(command)
    if len(words) == 3 and words[0] in ('/bin/zsh', '/bin/bash', '/bin/sh') and words[1] in ('-c', '-lc'):
        words = shlex.split(words[2])
    if len(words) != 2 or words[0] not in ('cat', '/bin/cat'):
        return False
    path = Path(words[1])
    if path.name != 'SKILL.md' or path.parent.parent != root or not path.is_absolute():
        return False
    name = path.parent.name
    if not re.fullmatch('[a-z][a-z0-9-]*', name) or not (SKILLS / name / 'SKILL.md').is_file():
        return False
    code = item.get('exit_code')
    if type(code) is not int:
        return None
    if code != 0 or item.get('status', 'completed') != 'completed':
        return False
    output = item.get('aggregated_output')
    if not isinstance(output, str) or not output.strip():
        return None
    return name if output.strip() == path.read_text(encoding='utf-8').strip() else None


def grade(events, expected, root):
    if not events or events[-1].get('type') != 'turn.completed':
        return None
    actions, replies, pending = [], [], set()
    for event in events[:-1]:
        kind = event.get('type')
        if kind in ('item.started', 'item.updated'):
            pending.add(event['item']['id'])
            continue
        if kind in ('thread.started', 'turn.started'):
            continue
        if kind != 'item.completed':
            return None
        item = event['item']
        pending.discard(item.get('id'))
        if item['type'] == 'command_execution':
            actions.append(item)
        elif item['type'] == 'agent_message':
            replies.append(item['text'])
        elif item['type'] != 'reasoning':
            return None
    if pending or not replies:
        return None
    if not re.fullmatch(r'主技能[：:]\s*' + re.escape(expected), replies[-1].strip()):
        return False
    if expected == '无':
        return not actions
    if len(actions) != 1:
        return False
    target = read_target(actions[0], root)
    return None if target is None else target == expected


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    rows = cases()
    parser.add_argument('--only', nargs='+', choices=sorted({r['skill'] for r in rows}))
    parser.add_argument('--records', type=Path, help='one <id>.jsonl per case')
    parser.add_argument('--root', type=Path, default=SKILLS, help='trusted absolute skills directory')
    args = parser.parse_args()
    status = 0
    for row in rows:
        if args.only and row['skill'] not in args.only:
            continue
        if not args.records:
            print(*row.values(), sep='\t')
            continue
        key = row['id']
        try:
            lines = (args.records / (key + '.jsonl')).read_text(encoding='utf-8').splitlines()
            result = grade([json.loads(line) for line in lines], row['skill'], args.root)
        except (OSError, ValueError, KeyError, TypeError, AttributeError):
            result = None
        print(key, {True: '符合', False: '不符', None: '待验证'}[result])
        if result is not True:
            status = 1
    return status


if __name__ == '__main__':
    raise SystemExit(main())
