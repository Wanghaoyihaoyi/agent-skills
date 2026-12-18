"""Behavior checks for local skill validation and release-scope reporting."""

from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
RELEASE_GATE = ROOT / 'skills/check/scripts/release_gate.py'


class MaintenanceTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)

    def run_script(self, script, *args):
        return subprocess.run(
            [sys.executable, str(script), *map(str, args)],
            capture_output=True,
            text=True,
            check=True,
        ).stdout

    def git(self, *args):
        subprocess.run(
            ['git', '-C', str(self.root), '-c', 'user.name=Fixture',
             '-c', 'user.email=fixture@example.invalid',
             '-c', 'commit.gpgsign=false', '-c', 'tag.gpgsign=false',
             '-c', 'core.hooksPath=/dev/null', *args],
            capture_output=True,
            check=True,
        )

    def repo_with_component(self):
        self.git('init', '-q')
        app = self.root / 'apps/demo'
        app.mkdir(parents=True)
        (self.root / 'VERSION').write_text('3.0.0\n')
        (app / 'package.json').write_text('{"version": "1.0.0"}\n')
        self.git('add', '.')
        self.git('commit', '-qm', 'fixture')
        self.git('tag', 'v3.0.0')
        return app

    def test_validator_ignores_hidden_entries_and_plain_files(self):
        scripts = self.root / 'scripts'
        scripts.mkdir()
        validator = scripts / 'validate.py'
        shutil.copyfile(ROOT / 'scripts/validate.py', validator)
        skills = self.root / 'skills'
        (skills / 'demo').mkdir(parents=True)
        (skills / 'demo/SKILL.md').write_text(
            '---\nname: demo\ndescription: Fixture skill\n---\n'
        )
        (skills / '.DS_Store').touch()
        (skills / '.staging').mkdir()
        (skills / 'README.txt').touch()
        self.assertIn('PASS: 1 skills', self.run_script(validator))
        (skills / 'incomplete').mkdir()
        result = subprocess.run(
            [sys.executable, str(validator)], capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 1)
        self.assertIn('incomplete: missing SKILL.md', result.stderr)

    def test_installed_conflicts_and_links(self):
        skill = self.root / 'demo'
        (skill / 'agents').mkdir(parents=True)
        manifest = skill / 'SKILL.md'
        manifest.write_text('---\nname: demo\ndescription: Offline fixture\n'
                            'disable-model-invocation: true\n---\n[guide](guide.md)\n')
        policy = skill / 'agents/openai.yaml'
        policy.write_text('policy: {allow_implicit_invocation: true}')
        args = [ROOT / 'scripts/validate.py', '--installed', self.root]
        failed = subprocess.run([sys.executable, *args], capture_output=True, text=True)
        self.assertEqual(failed.returncode, 1)
        self.assertIn('manual skill', failed.stderr)
        self.assertIn('missing linked file', failed.stderr)
        policy.write_text('policy: {allow_implicit_invocation: false}')
        (skill / 'guide.md').touch()
        self.assertIn('PASS: 1 installed', self.run_script(*args))
        (self.root / 'other').mkdir()
        (self.root / 'other/SKILL.md').write_text('---\nname: other\ndescription: Offline fixture\n---\n')
        failed = subprocess.run([sys.executable, *args], capture_output=True, text=True)
        self.assertEqual(failed.returncode, 1)
        self.assertIn('duplicate description', failed.stderr)

    def test_subproject_does_not_use_repository_tag(self):
        app = self.repo_with_component()
        output = self.run_script(RELEASE_GATE, '--root', app)
        self.assertIn('component root; repository tags are not comparable', output)
        self.assertIn('package.json: 1.0.0\nstatus: PASS', output)
        self.assertNotIn('version regressed', output)

    def test_component_prefix_compares_only_its_own_stable_tags(self):
        app = self.repo_with_component()
        self.git('tag', 'demo-v1.1.0')
        self.git('tag', 'demo-v1.2.0-rc.1')
        self.git('tag', 'other-v9.0.0')
        output = self.run_script(RELEASE_GATE, '--root', app, '--tag-prefix', 'demo-')
        self.assertIn('latest stable reachable tag: demo-v1.1.0', output)
        self.assertIn('version regressed\nstatus: FAIL', output)
        self.assertNotIn('other-v9.0.0', output)

    def test_missing_component_tag_does_not_fall_back(self):
        app = self.repo_with_component()
        output = self.run_script(RELEASE_GATE, '--root', app, '--tag-prefix', 'demo-')
        self.assertIn('no stable tag with prefix demo- reachable from HEAD\nstatus: N/A', output)
        self.assertNotIn('version regressed', output)

    def test_repository_root_still_compares_repository_tag(self):
        self.repo_with_component()
        output = self.run_script(RELEASE_GATE, '--root', self.root)
        self.assertIn('manifest exactly matches stable reachable tag\nstatus: PASS', output)


if __name__ == '__main__':
    unittest.main()
