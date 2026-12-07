import argparse
import hashlib
import json
from pathlib import Path


def snapshot(root):
    if not root.is_dir():
        raise ValueError(f'Expected a directory: {root}')
    result = {}
    for path in sorted(root.rglob('*')):
        if path.is_symlink() or not path.is_file():
            continue
        with path.open('rb') as stream:
            result[path.relative_to(root).as_posix()] = hashlib.file_digest(stream, 'sha256').hexdigest()
    return result


def compare(before, after):
    return {
        'missing': sorted(before.keys() - after.keys()),
        'modified': sorted(path for path in before.keys() & after.keys()
                           if before[path] != after[path]),
        'new': sorted(after.keys() - before.keys()),
    }


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Check a folder against a SHA-256 snapshot')
    parser.add_argument('action', choices=['snapshot', 'verify'])
    parser.add_argument('folder', type=Path)
    parser.add_argument('manifest', type=Path)
    args = parser.parse_args()
    try:
        if args.manifest.resolve().is_relative_to(args.folder.resolve()):
            raise ValueError('Place the manifest outside the audited folder.')
        current = snapshot(args.folder)
        if args.action == 'snapshot':
            with args.manifest.open('x', encoding='utf-8') as stream:
                json.dump(current, stream, indent=2)
            print(f'Saved hashes for {len(current)} files.')
        else:
            baseline = json.loads(args.manifest.read_text(encoding='utf-8'))
            if not isinstance(baseline, dict):
                raise ValueError('Expected a manifest object.')
            result = compare(baseline, current)
            print(json.dumps(result, indent=2))
            raise SystemExit(int(any(result.values())))
    except (OSError, ValueError) as error:
        parser.exit(2, f'Audit failed: {error}\n')
