"""Offline acceptance checks for the original local bundle and bounded hooks."""
from pathlib import Path
import json
import re
import unittest
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / 'plugins' / 'dr-codex'
SKILLS = PLUGIN / 'skills'
EXPECTED = {
    'dr-codex', 'dr-codex-final-review', 'dr-codex-evidence',
    'dr-codex-architecture', 'dr-codex-verification', 'dr-codex-skill-evaluation',
    'dr-codex-ci-triage', 'dr-codex-dependency-upgrade', 'dr-codex-release-readiness',
    'dr-codex-database-change', 'dr-codex-performance', 'dr-codex-incident-triage',
    'dr-codex-defensive-review', 'dr-codex-research',
    'dr-codex-system-diagram', 'dr-codex-code-tour',
    'dr-codex-document-coauthoring', 'dr-codex-ui-playtest', 'dr-codex-mcp-design',
    'dr-codex-observability-slo', 'dr-codex-parallel-consult',
    'dr-codex-workspace-guidance', 'dr-codex-skill-design',
    'dr-codex-supply-chain-review', 'dr-codex-rollout-plan',
    'dr-codex-test-design', 'dr-codex-evaluation-design', 'dr-codex-persona',
}
HOOK_FILES = {'hooks/hooks.json', 'hooks/lifecycle.py', 'hooks/README.md'}
HOSTS = {'learn.chatgpt.com', 'developers.openai.com', 'agentskills.io',
         'git-scm.com', 'docs.github.com', 'github.com', 'docs.npmjs.com',
         'docs.astral.sh', 'www.postgresql.org', 'docs.docker.com',
         'c4model.com', 'docs.arc42.org', 'web.dev', 'developer.chrome.com',
         'playwright.dev', 'sre.google', 'opentelemetry.io', 'prometheus.io',
         'owasp.org', 'www.nist.gov', 'csrc.nist.gov', 'www.brendangregg.com', 'openssf.org', 'docs.python.org',
         'semver.org', 'www.rfc-editor.org', 'supabase.com', 'react.dev',
         'www.sqlite.org', 'sqlite.org', 'nodejs.org', 'www.pip-audit.org',
         'developer.mozilla.org', 'www.w3.org', 'reproducible-builds.org',
         'mermaid.js.org', 'diataxis.fr', 'modelcontextprotocol.io', 'cyclonedx.org',
         'slsa.dev', 'kubernetes.io', 'hypothesis.readthedocs.io'}
SKILL_NAME = re.compile(r'(?m)^name:\s*["\x27]?([a-z0-9-]+)')
URL = re.compile(r'https?://[^\s)<>"\x27`]+')
def branch(text, phrase):
    return phrase.casefold() in text.casefold()

class Bundle(unittest.TestCase):
    def test_finite_surface(self):
        manifest = json.loads((PLUGIN / '.codex-plugin/plugin.json').read_text())
        self.assertEqual(set(manifest), {'name', 'version', 'description', 'skills', 'interface'})
        self.assertEqual(manifest['name'], 'dr-codex')
        self.assertEqual(manifest['skills'], './skills/')
        self.assertEqual(manifest['version'], '2.1.0')
        market = json.loads((ROOT / '.agents/plugins/marketplace.json').read_text())
        self.assertEqual(market['name'], 'dr-codex-local-v21')
        self.assertEqual(len(market['plugins']), 1)
        self.assertEqual(market['plugins'][0]['source'], {'source':'local','path':'./plugins/dr-codex'})
        self.assertEqual(len(EXPECTED), 28)
        self.assertEqual({p.name for p in SKILLS.iterdir()}, EXPECTED)
        self.assertEqual({f.relative_to(PLUGIN).as_posix() for f in PLUGIN.rglob('*') if f.is_file()},
                         {'.codex-plugin/plugin.json'} | HOOK_FILES | {f'skills/{s}/{f}' for s in EXPECTED
                          for f in ('SKILL.md', 'agents/openai.yaml')})
    def test_standalone_instructions_and_citations(self):
        for s in sorted(EXPECTED):
            p=SKILLS/s
            t=(p/'SKILL.md').read_text()
            meta=(p/'agents/openai.yaml').read_text()
            with self.subTest(s=s):
                self.assertTrue(t.startswith('---\n'))
                self.assertEqual(SKILL_NAME.search(t)[1],s)
                self.assertRegex(t, r'(?m)^description:\s*\S')
                self.assertIn('allow_implicit_invocation: false',meta)
                self.assertLessEqual(len(t.splitlines()),75)
                self.assertGreaterEqual(len(URL.findall(t)),1)
                for url in URL.findall(t):
                    self.assertIn(urlsplit(url).hostname,HOSTS,url)
    def test_no_forbidden_identifiers_or_executable_mode(self):
        # Construct terms so the fixture does not embed them in the release.
        denied=[bytes.fromhex(x) for x in ('636c61756465','616e7468726f706963',
                 '617374656d75','70726f636573735f656e675f6d616e75666163747572696e67',
                 '70726f636573732d656e67696e656572696e672d636f646578',
                 '6f616975736572636f6e74656e742e636f6d','2e6768652e636f6d')]
        for f in PLUGIN.rglob('*'):
            self.assertFalse(f.is_symlink(),f)
            if f.is_file():
                self.assertFalse(f.stat().st_mode & 0o111,f)
                for s in denied:
                    self.assertNotIn(s,f.read_bytes().lower(),f)
                    self.assertNotIn(s,str(f.relative_to(PLUGIN)).encode().lower(),f)
    def test_authority_and_clean_final_review(self):
        lead=(SKILLS/'dr-codex'/'SKILL.md').read_text()
        routes = set(re.findall(r'`(dr-codex-[a-z-]+)`', lead))
        self.assertEqual(routes, EXPECTED - {'dr-codex'})
        final=(SKILLS/'dr-codex-final-review'/'SKILL.md').read_text()
        ev=(SKILLS/'dr-codex-evidence'/'SKILL.md').read_text()
        for phrase in ('read-only','no automatic','one specialist','ordinary edit','missing authority'):
            self.assertTrue(branch(lead,phrase),phrase)
        for phrase in ('no inherited implementation history','exact candidate','blocked','permissions'):
            self.assertTrue(branch(final,phrase),phrase)
        for phrase in ('observed','measured','expected','unknown','readback'):
            self.assertTrue(branch(ev,phrase),phrase)
    def test_source_export_contains_no_generated_or_comparison_material(self):
        self.assertEqual({p.name for p in ROOT.iterdir() if p.name != '.git'},
                         {'.agents', 'README.md', 'plugins', 'tests'})
        self.assertEqual({p.name for p in (ROOT / 'tests').iterdir()
                          if p.name != '__pycache__'},
                         {'test_bundle.py', 'test_lifecycle_hooks.py'})

    def test_picker_metadata(self):
        labels = set()
        for name in sorted(EXPECTED):
            with self.subTest(name=name):
                raw = (SKILLS / name / 'agents/openai.yaml').read_text()
                # These three UI fields use one quoted scalar per line.
                values = {}
                for key in ('display_name', 'short_description', 'default_prompt'):
                    matches = re.findall(rf'^  {key}: (.+)$', raw, re.M)
                    self.assertEqual(len(matches), 1, key)
                    values[key] = json.loads(matches[0])
                label = values['display_name'].strip().casefold()
                self.assertTrue(label)
                self.assertNotIn(label, labels)
                labels.add(label)
                self.assertIn(len(values['short_description'].strip()), range(25, 65))
                self.assertEqual(re.findall(r'\$([\w-]+)', values['default_prompt']), [name])


if __name__ == '__main__':
    unittest.main()
