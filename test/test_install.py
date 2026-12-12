"""Exercise installer failures without changing the real desktop."""
from pathlib import Path
import os
import shutil
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class InstallTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='widget-install-audit-')
        self.addCleanup(self.temp.cleanup)
        self.work = Path(self.temp.name)
        self.repo = self.work / 'repo with spaces'
        self.repo.mkdir()
        shutil.copy2(ROOT / 'install.sh', self.repo / 'install.sh')
        shutil.copytree(ROOT / 'ai-usage', self.repo / 'ai-usage', ignore=shutil.ignore_patterns('__pycache__'))
        self.home = self.work / 'home'
        self.target = self.home / '.config/inir/widgets/ai-usage'
        self.target.mkdir(parents=True)
        (self.target / 'keep').write_text('previous widget')
        self.tools = self.work / 'tools'
        self.tools.mkdir()
        self.stub('ryoku-shell', 'exit 0')
        self.env = dict(os.environ, HOME=str(self.home), PATH=str(self.tools) + os.pathsep + os.environ['PATH'])
        self.env.pop('XDG_CONFIG_HOME', None)

    def stub(self, name, body):
        path = self.tools / name
        path.write_text('#!/bin/sh\n' + body + '\n')
        path.chmod(0o755)

    def install(self):
        return subprocess.run(['bash', str(self.repo / 'install.sh')], env=self.env,
                              capture_output=True, text=True, timeout=10)

    def test_reloader_does_not_inherit_the_install_lock(self):
        self.stub('ryoku-shell', """python3 - <<'CHECK'
import os
import sys
for entry in os.listdir('/proc/self/fd'):
    try:
        target=os.readlink('/proc/self/fd/'+entry)
    except OSError:
        continue
    if target.endswith('.ai-usage-install.lock'):
        sys.exit(8)
CHECK""")
        result=self.install()
        self.assertEqual(result.returncode,0,result.stderr)

    def test_failed_copy_keeps_the_previous_widget(self):
        self.stub('cp', 'exit 9')
        result = self.install()
        self.assertEqual(result.returncode, 9, result.stderr)
        self.assertEqual((self.target / 'keep').read_text(), 'previous widget')
        self.assertFalse(list(self.target.parent.glob('.ai-usage-stage.*')))

    def test_reload_failure_rolls_back_the_previous_widget(self):
        self.stub('ryoku-shell', 'exit 7')
        result = self.install()
        self.assertEqual(result.returncode, 7, result.stderr)
        self.assertEqual((self.target / 'keep').read_text(), 'previous widget')
        self.assertFalse(list(self.target.parent.glob('.ai-usage-before.*')))

    def test_success_delivers_all_helpers_and_keeps_other_widgets(self):
        other = self.target.parent / 'other-widget'
        other.mkdir()
        (other / 'keep').write_text('other widget')
        result = self.install()
        self.assertEqual(result.returncode, 0, result.stderr)
        source = self.repo / 'ai-usage'
        expected = {file.relative_to(source): file.read_bytes() for file in source.rglob('*') if file.is_file()}
        installed = {file.relative_to(self.target): file.read_bytes()
                     for file in self.target.rglob('*') if file.is_file()}
        self.assertEqual(installed, expected)
        self.assertEqual((other / 'keep').read_text(), 'other widget')
        self.assertFalse(list(self.target.parent.glob('.ai-usage-before.*')))

    def test_missing_component_keeps_installed_widget(self):
        (self.repo / 'ai-usage/components/AiUsageSpendBody.qml').unlink()
        result = self.install()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('AiUsageSpendBody.qml', result.stderr)
        self.assertEqual((self.target / 'keep').read_text(), 'previous widget')

    def test_respects_xdg_config_home(self):
        xdg = self.work / 'custom config'
        self.env['XDG_CONFIG_HOME'] = str(xdg)
        result = self.install()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue((xdg / 'inir/widgets/ai-usage/widget.json').is_file())
        self.assertEqual((self.target / 'keep').read_text(), 'previous widget')


if __name__ == '__main__':
    unittest.main(verbosity=2)
