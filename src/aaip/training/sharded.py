"""Unpublished checkpoint storage across capacity-bounded release shards.
The workflow always uses the original root ID, preserving one concurrency lock.
No complete asset is removed, copied, or published by rotation.
"""
from pathlib import Path
from typing import Any
from aaip.training.durable import DraftStore


class ShardedDraftStore(DraftStore):
    CAPACITY = 900  # GitHub hard limit1000; reserve space before archive+checksum.

    def __init__(self, release_id: str) -> None:
        super().__init__(release_id)
        if not self.release['tag_name'].startswith('aaip2-qwen3-ultimate-'):
            raise RuntimeError('sharding restricted to Ultimate draft family')
        self.root_id = self.release_id
        self.prefix = self.release['tag_name'] + '-storage-part-'
        self.marker = f'AAIP2_ULTIMATE_STORAGE_ROOT={self.root_id}'
        self.stores = [DraftStore(self.root_id)]
        parts = []
        page = 1
        while True:
            releases = self.json_request('GET', f'/releases?per_page=100&page={page}')
            for release in releases:
                tag = release['tag_name']
                if tag.startswith(self.prefix) and tag[len(self.prefix):].isdigit():
                    if not release['draft'] or self.marker not in (release.get('body') or ''):
                        raise RuntimeError('invalid storage shard identity/privacy')
                    parts.append((int(tag[len(self.prefix):]), release['id']))
            if len(releases) < 100:
                break
            page += 1
        for _, rid in sorted(parts):
            self.stores.append(DraftStore(str(rid)))
        self.next_part = max((n for n, _ in parts), default=0) + 1

    def assets(self) -> list[dict[str, Any]]:
        return [asset for store in self.stores for asset in store.assets()]

    def download(self, name: str, destination: Path) -> Path:
        matches = [(store, asset) for store in self.stores for asset in store.assets() if asset['name'] == name]
        if len(matches) != 1:
            raise RuntimeError(f'expected exactly one immutable asset named {name}; got {len(matches)}')
        return matches[0][0].download(name, destination)

    def upload_directory(self, directory: Path, name: str) -> None:
        # Pin an archive and its checksum to the SAME shard. An interrupted pair
        # returns to its original shard rather than scattering duplicate names.
        owners = [store for store in self.stores if any(a['name'] in (name, name+'.sha256') for a in store.assets())]
        if len(owners) > 1:
            raise RuntimeError('checkpoint pair has ambiguous shard ownership')
        target = owners[0] if owners else self.stores[-1]
        if not owners and len(target.assets()) + 2 > self.CAPACITY:
            tag = self.prefix + f'{self.next_part:04d}'
            # No automatic retry of non-idempotent creation on lost response.
            release = self.json_request('POST', '/releases', json={
                'tag_name': tag, 'target_commitish': 'main', 'name': tag,
                'body': self.marker+'\nUnpublished storage shard; original evidence retained.',
                'draft': True, 'prerelease': True,
            })
            target = DraftStore(str(release['id']))
            self.stores.append(target)
            self.next_part += 1
            print(f'[DURABLE] rotated storage root={self.root_id} shard={target.release_id}', flush=True)
        target.upload_directory(directory, name)
