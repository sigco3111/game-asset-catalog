#!/usr/bin/env python3
"""Build download-sizes.json using GitHub metadata, without fetching archives."""
import concurrent.futures
import json
import os
import re
import sys
from collections import defaultdict
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit
from urllib.error import HTTPError
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parent.parent
OWNER = 'sigco3111'
PREFIX = f'https://github.com/{OWNER}/'
API = f'https://api.github.com/repos/{OWNER}/'
OUTPUT = ROOT / 'download-sizes.json'


def github(resource):
    if not resource.startswith(API) and not re.match(r'^https://api\.github\.com/repositories/[0-9]+/', resource):
        raise ValueError('Unexpected GitHub API URL')
    headers = {
        'Accept': 'application/vnd.github+json',
        'User-Agent': 'game-asset-catalog-size-index',
        'X-GitHub-Api-Version': '2022-11-28',
    }
    token = os.environ.get('GITHUB_TOKEN')
    if token:
        headers['Authorization'] = f'Bearer {token}'
    try:
        response = urlopen(Request(resource, headers=headers), timeout=30)
    except HTTPError as error:
        if not token or error.code not in {403, 404}:
            raise
        # A repository-scoped Actions token may not cover another repo.
        del headers['Authorization']
        response = urlopen(Request(resource, headers=headers), timeout=30)
    with response:
        data = json.load(response)
        next_url = re.search(r'<([^>]+)>; rel="next"', response.headers.get('Link', ''))
    return data, next_url.group(1) if next_url else None


def pages(url):
    while url:
        rows, url = github(url)
        yield from rows


def tree_entries(url):
    full, _ = github(url + '?recursive=1')
    if not full.get('truncated'):
        return full['tree']
    # A truncated response is not a complete inventory. Walk its subtrees.
    pending, entries = [('', url)], []
    while pending:
        prefix, target = pending.pop()
        branch, _ = github(target)
        if branch.get('truncated'):
            raise RuntimeError('GitHub returned a truncated nonrecursive Git tree')
        for e in branch['tree']:
            path = prefix + e['path']
            if e['type'] == 'tree':
                pending.append((path + '/', e['url']))
            else:
                entries.append({**e, 'path': path})
    return entries


def size_index(repo, keys):
    base = API + quote(repo, safe='')
    found = {}
    raw_prefix, release_prefix = 'raw/main/', 'releases/download/'
    raw = {unquote(k[len(raw_prefix):]): k for k in keys if k.startswith(raw_prefix)}
    releases = {unquote(k[len(release_prefix):]): k for k in keys if k.startswith(release_prefix)}
    if raw:
        entries = tree_entries(base + '/git/trees/main')
        has_attributes = any(e['path'].rsplit('/', 1)[-1] == '.gitattributes' for e in entries)
        for entry in entries:
            key = raw.get(entry['path'])
            size = entry.get('size')
            if key is None or entry.get('mode') not in ('100644', '100755') or type(size) is not int or size < 0:
                continue
            # Git tree sizes can be pointer lengths for LFS. Do not report those.
            if has_attributes and size <= 1024:
                continue
            found[key] = size
    if releases:
        for release in pages(base + '/releases?per_page=100'):
            tag = release['tag_name']
            names = {k[len(tag)+1:] for k in releases if k.startswith(tag + '/')}
            if not names:
                continue
            if release.get('draft'):
                continue
            files = release['assets']
            if len(files) >= 30 and not names.issubset({entry['name'] for entry in files}):
                files = pages(base + f"/releases/{release['id']}/assets?per_page=100")
            for entry in files:
                key = releases.get(tag + '/' + entry['name'])
                size = entry.get('size')
                if key is not None and entry.get('state') == 'uploaded' and type(size) is int and size >= 0:
                    found[key] = size
    return {f'{repo}/{k}': v for k, v in found.items()}


def main():
    path = ROOT / 'assets-index.min.json'
    if not path.exists():
        path = ROOT / 'assets-index.json'
    assets = json.loads(path.read_text(encoding='utf-8'))['assets']
    needed = defaultdict(set)
    for asset in assets:
        for url in asset['download_urls']:
            if not url.startswith(PREFIX) or urlsplit(url).query or urlsplit(url).fragment:
                continue
            repo, _, key = url[len(PREFIX):].partition('/')
            if re.fullmatch(r'[a-zA-Z0-9_.-]+', repo) and repo not in {'.', '..'} and key:
                needed[repo].add(key)
    if not needed:
        raise ValueError('No downloadable paths in index')
    found = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
        jobs = {repo: pool.submit(size_index, repo, keys) for repo, keys in sorted(needed.items())}
        for repo, job in jobs.items():
            sizes = job.result()
            print(f'{repo}: {len(sizes)}/{len(needed[repo])} files')
            found.update(sizes)
    if not found:
        raise ValueError('No size metadata found; previous file kept')
    tmp = OUTPUT.with_suffix('.tmp')
    tmp.write_text(json.dumps(found, ensure_ascii=False, sort_keys=True, separators=(',', ':')) + '\n', encoding='utf-8')
    tmp.replace(OUTPUT)
    total = sum(bool(a['download_urls']) and (not a['multipart'] or len(set(a['download_urls'])) > 1)
                and len(set(a['download_urls'])) == len(a['download_urls'])
                and all(u.startswith(PREFIX) and u[len(PREFIX):] in found for u in a['download_urls']) for a in assets)
    print(f'Complete pack totals: {total}/{len(assets)}; {OUTPUT.stat().st_size:,} bytes of metadata')


if __name__ == '__main__':
    try:
        main()
    except Exception as error:
        print(f'Download metadata not updated: {error}', file=sys.stderr)
        sys.exit(1)
