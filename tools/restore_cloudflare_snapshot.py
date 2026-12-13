"""Restore the private production publication snapshot, never credentials."""
from pathlib import Path
import argparse,json,sys
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools'))
import fetch_data as data
def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    parser.add_argument('--archive',type=Path,help='Use an already downloaded snapshot ZIP.')
    args=parser.parse_args()
    manifest=json.loads((ROOT/'deployment/cloudflare/data/snapshot-release.json').read_text(encoding='utf-8'))
    asset=manifest['asset']
    if args.verify:
        for member in asset['members']:
            path=data.contained(member['path'])
            if not path.is_file() or path.stat().st_size!=member['size'] or data.digest(path)!=member['sha256']:
                raise SystemExit('Missing or modified snapshot member: '+member['path'])
        print(json.dumps({'status':'passed','members':len(asset['members']),'release_prefix':manifest['release_prefix']}))
        return
    archive=args.archive
    if archive is None:
        token=data.credential()
        release=data.api('/repos/'+manifest['repository']+'/releases/tags/'+manifest['tag'],token)
        remote=next((v for v in release['assets'] if v['name']==asset['name']),None)
        if remote is None:raise SystemExit('The private snapshot release asset is not available.')
        archive=ROOT/'data/.downloads'/asset['name']
        archive.parent.mkdir(parents=True,exist_ok=True)
        if not archive.is_file() or data.digest(archive)!=asset['sha256']:
            partial=archive.with_suffix(archive.suffix+'.download')
            with data.request(remote['url'],token,accept='application/octet-stream') as src,partial.open('wb') as dst:
                for chunk in iter(lambda:src.read(1024*1024),b''):dst.write(chunk)
            if partial.stat().st_size!=asset['size'] or data.digest(partial)!=asset['sha256']:
                raise SystemExit('Snapshot download checksum mismatch.')
            partial.replace(archive)
    if not archive.is_file() or archive.stat().st_size!=asset['size'] or data.digest(archive)!=asset['sha256']:
        raise SystemExit('Snapshot archive checksum mismatch.')
    restored=data.restore(archive,asset['members'])
    print(json.dumps({'status':'restored','files_written':restored,'members':len(asset['members']),
      'note':'Production signing credentials are excluded. For local preview, restore core inputs and rebuild with a fresh local key; see deployment/cloudflare/README.md.'}))
if __name__=='__main__':main()
