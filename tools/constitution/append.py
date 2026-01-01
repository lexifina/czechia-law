"""Amendment notes of the Constitution of the Czech Republic (ústavní zákon č. 1/1993 Sb.): sb/1993/1.notes.json.

    python tools/constitution/append.py [--commit]

The e-Sbírka amendment record of each version of sb/1993/1.md (amending act, provisions changed, version URL, in-force
day) is already kept in the messages of the commits that added those versions. This script reads those commits
(git log of sb/1993/1.md on the current branch) and writes them as notes, one per version, into sb/1993/1.notes.json
(schema: {"status": [], "notes": [{"provision", "note", "source"}]}). The Constitution is a single file here, so the
notes file sits beside it. Standard library only.
"""
import json, os, re, subprocess, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))


def main():
    out = subprocess.run(['git', '-C', ROOT, 'log', '--reverse', '--format=%H%x00%B%x01', 'HEAD', '--', 'sb/1993/1.md'],
                         capture_output=True, text=True, encoding='utf-8', check=True).stdout
    notes = []
    for rec in out.split('\x01'):
        if '\x00' not in rec:
            continue
        sha, body = rec.strip().split('\x00', 1)
        title = body.strip().split('\n', 1)[0]
        line = next((l for l in body.split('\n') if l.startswith('1/1993 Sb.')), '')
        d = re.search(r'^In-force: (\S+)', body, re.M)
        act = re.search(r'^Act: (\S+)', body, re.M)
        ver = re.search(r'^Version: (\S+/sb/1993/1/\S+)', body, re.M)
        if not (line and d and ver):
            continue
        prov = re.sub(r'^1/1993 Sb\. \([^)]*\): ', '', line)
        prov = re.sub(r'\s*https?://\S+$', '', prov).rstrip('.')
        amending = title.split(':')[0]
        notes.append({'provision': prov, 'note': '%s; účinnost (in force) %s; act %s' % (amending, d.group(1), act.group(1) if act else ''),
                      'source': ver.group(1)})
    path = os.path.join(ROOT, 'sb', '1993', '1.notes.json')
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(json.dumps({'status': [], 'notes': notes}, ensure_ascii=False, indent=2) + '\n')
    print(len(notes), 'notes')
    if '--commit' in sys.argv:
        env = dict(os.environ, GIT_AUTHOR_NAME='e-Sbírka (amendment record)', GIT_AUTHOR_EMAIL='amendment-notes@e-sbirka.invalid',
                   GIT_AUTHOR_DATE='2026-01-01T12:00:00+0100', GIT_COMMITTER_NAME='Lexifina',
                   GIT_COMMITTER_EMAIL='czechia-law@lexifina.com')
        env.pop('GIT_COMMITTER_DATE', None)
        msg = ('Ústava: poznámky ke změnám (sb/1993/1.notes.json)\n\nThe e-Sbírka amendment record of each of the %d '
               'versions of ústavní zákon č. 1/1993 Sb., moved from commit messages into a notes file.\n\n'
               'In-force: 2026-01-01\nSource: https://www.e-sbirka.cz/eli/cz/sb/1993/1\nKind: documentation\n' % len(notes))
        git = ['git', '-C', ROOT, '-c', 'user.name=Lexifina', '-c', 'user.email=czechia-law@lexifina.com']
        subprocess.run(git + ['add', '--sparse', 'sb/1993/1.notes.json', 'tools/constitution/append.py'], check=True)
        subprocess.run(git + ['commit', '-q', '-m', msg], check=True, env=env)


if __name__ == '__main__':
    main()
