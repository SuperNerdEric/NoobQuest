"""Player-facing changelog for a release: python tools/changelog.py <previous tag> <new tag or commit>

Prints Markdown bullets, one per change on main since the previous release, from the commits on main's first-parent
line (the /work merges, the Guide routes bot commits and anything committed to main directly):
  - a "Changelog: <text>" line in a commit message gives a bullet (several lines give several bullets);
    "Changelog: none" marks a change players don't see (tooling, experiments that are off in game, notes)
  - "Version x.y.z" commits are skipped
  - "Guide routes rebuilt for <sha>" bot commits add one "Leveling guides rebuilt" bullet
  - a commit with no Changelog line falls back to its subject (a /work merge: the part after "Merge work/...: ")
Used by .github/workflows/release.yml for the GitHub release notes and the CurseForge upload.
"""
import re
import subprocess
import sys

ROUTES = '- Leveling guides rebuilt with the latest quest data and routing.'
EMPTY = '- Small fixes and data updates.'


def entries(rev_range):
    log = subprocess.run(['git', 'log', '--first-parent', '--reverse', '--format=%s%x00%b%x1e', rev_range],
                         capture_output=True, text=True, encoding='utf-8', check=True).stdout
    out, routes = [], False
    for rec in log.split('\x1e'):
        if not rec.strip():
            continue
        subject, _, body = rec.strip('\n').partition('\x00')
        if re.fullmatch(r'Version \d+(\.\d+)*', subject.strip()):
            continue
        if subject.startswith('Guide routes rebuilt'):
            routes = True
            continue
        lines = [m.group(1).strip() for m in re.finditer(r'^Changelog:[ \t]*(.*)$', body, re.M | re.I)]
        if not lines:
            lines = [re.sub(r'^Merge [^:]*:\s*', '', subject).strip()]
        for text in lines:
            if text and text.lower().rstrip('.') not in ('none', 'n/a', '-'):
                out.append(text[0].upper() + text[1:])
    seen, uniq = set(), []
    for t in out:
        if t.lower() not in seen:
            seen.add(t.lower())
            uniq.append('- ' + t)
    if routes:
        uniq.append(ROUTES)
    return uniq


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    prev, new = sys.argv[1], sys.argv[2]
    lines = entries(f'{prev}..{new}' if prev else new)
    print('\n'.join(lines or [EMPTY]))


if __name__ == '__main__':
    main()
