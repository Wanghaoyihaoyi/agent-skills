"""Exercise the offline grader, never a model's choice of skill."""
from collections import Counter
import unittest

if __package__:
    from .test_skill_routing import SKILLS, cases, grade
else:
    from test_skill_routing import SKILLS, cases, grade


def trace(name, **changes):
    events = []
    if name != '无':
        path = SKILLS / name / 'SKILL.md'
        command = dict(type='command_execution', command=f"cat '{path}'",
                       exit_code=0, aggregated_output=path.read_text(encoding='utf-8'))
        events.append(dict(type='item.completed', item={**command, **changes}))
    return events + [
        dict(type='item.completed', item=dict(type='agent_message', text='主技能：' + name)),
        dict(type='turn.completed'),
    ]


class RoutingTests(unittest.TestCase):
    def test_catalog(self):
        rows = cases()
        self.assertEqual(len({r['id'] for r in rows}), len(rows))
        self.assertEqual(len({r['request'] for r in rows}), len(rows))
        self.assertEqual(Counter(r['id'][:-2] for r in rows),
                         dict(named=10, natural=12, near=12, plain=6, scope=8, cost=6, failure=6))
        for r in rows:
            with self.subTest(case=r['id']):
                name = r['skill']
                self.assertRegex(r['id'], r'^[a-z]+[0-9]{2}$')
                if r['id'].startswith('named'):
                    self.assertEqual(r['request'].split()[0], '$' + name)
                self.assertIs(grade(trace(name), name, SKILLS), True)
                wrong = 'hunt' if name != 'hunt' else 'check'
                self.assertIs(grade(trace(wrong), name, SKILLS), False)

    def test_read_must_succeed(self):
        path = SKILLS / 'hunt/SKILL.md'
        for change in [dict(exit_code=1), dict(command=f'echo {path}'),
                       dict(command=f'cat {path} && true'), dict(command='cat /tmp/hunt/SKILL.md')]:
            self.assertIs(grade(trace('hunt', **change), 'hunt', SKILLS), False)
        self.assertIs(grade(trace('check')[:1] + trace('hunt')[1:], 'hunt', SKILLS), False)
        self.assertIs(grade(trace('hunt')[1:], 'hunt', SKILLS), False)
        self.assertIs(grade(trace('hunt')[:1] + trace('无'), '无', SKILLS), False)

    def test_incomplete_records(self):
        pending = dict(type='item.started', item=dict(id='missing'))
        for events in [[], trace('hunt')[:-1], trace('hunt', exit_code=None),
                       trace('hunt', aggregated_output='truncated'), [pending] + trace('hunt')]:
            self.assertIsNone(grade(events, 'hunt', SKILLS))

    def test_standalone_guides_match(self):
        copies = [(SKILLS / n / 'references/durable-context.md').read_bytes()
                  for n in ('health', 'think', 'write')]
        self.assertEqual(len(set(copies)), 1)
