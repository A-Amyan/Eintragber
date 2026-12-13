"""Private GitHub release data access. Tokens stay in memory and out of logs."""
from pathlib import Path
from hashlib import sha256
import argparse,json,os,subprocess,sys,tempfile,urllib.request,urllib.parse,urllib.error,zipfile,stat
ROOT=Path(__file__).resolve().parents[1]
REPO='A-Amyan/Eintragber'
TAG='v0.1.0-wheel-audit'
class SafeRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,req,fp,code,msg,headers,newurl):
        if urllib.parse.urlsplit(newurl).scheme!='https':raise ValueError('Refusing non-HTTPS asset redirect')
        result=super().redirect_request(req,fp,code,msg,headers,newurl)
        if urllib.parse.urlsplit(req.full_url).hostname!=urllib.parse.urlsplit(newurl).hostname:
            result.remove_header('Authorization')
        return result
OPENER=urllib.request.build_opener(SafeRedirect())
def credential():
    value=os.environ.get('GITHUB_TOKEN')
    if value:return value.strip()
    env=dict(os.environ,GIT_TERMINAL_PROMPT='0',GCM_INTERACTIVE='never')
    try:
        p=subprocess.run(['git','credential','fill'],input='protocol=https\nhost=github.com\n\n',capture_output=True,text=True,env=env,timeout=45)
    except (OSError,subprocess.TimeoutExpired):
        raise SystemExit('Set GITHUB_TOKEN in the environment or configure the Git credential helper.')
    fields=dict(line.split('=',1)for line in p.stdout.splitlines()if '='in line)
    if p.returncode or not fields.get('password'):raise SystemExit('No noninteractive private-repository credential available.')
    return fields['password']
def request(path,token,method='GET',data=None,accept='application/vnd.github+json'):
    url=path if path.startswith('https://')else'https://api.github.com'+path
    if urllib.parse.urlsplit(url).hostname not in ('api.github.com','uploads.github.com'):
        raise ValueError('Unexpected authenticated GitHub endpoint')
    headers={'Authorization':'Bearer '+token,'Accept':accept,'User-Agent':'Eintragber-private-data','X-GitHub-Api-Version':'2022-11-28'}
    payload=None if data is None else json.dumps(data).encode()
    if payload is not None:headers['Content-Type']='application/json'
    return OPENER.open(urllib.request.Request(url,data=payload,method=method,headers=headers),timeout=120)
def api(path,token,method='GET',data=None):
    with request(path,token,method,data)as r:return json.load(r)
def digest(path):
    h=sha256()
    with Path(path).open('rb')as f:
        for chunk in iter(lambda:f.read(1024*1024),b''):h.update(chunk)
    return h.hexdigest()
def contained(member,root=ROOT):
    # A release archive can never select an absolute path, parent or symlink.
    p=Path(member)
    if p.is_absolute()or'..'in p.parts or':'in member or'\\'in member:raise ValueError('Unsafe asset member path')
    target=(root/p).resolve()
    if not target.is_relative_to(root.resolve()):raise ValueError('Asset member escapes repository')
    return target
def restore(archive,members,root=ROOT):
    targets={r['path']:r for r in members}
    with zipfile.ZipFile(archive)as z:
        actual={i.filename:i for i in z.infolist() if not i.is_dir()}
        if set(actual)!=set(targets):raise ValueError('Asset membership differs from the committed manifest')
        for name,info in actual.items():
            dest=contained(name,root)
            if stat.S_ISLNK(info.external_attr>>16):raise ValueError('Symlink in data archive')
            if info.file_size!=targets[name]['size']:raise ValueError('Unexpected uncompressed member size')
            if dest.exists()and digest(dest)!=targets[name]['sha256']:
                raise ValueError('Existing modified file will not be overwritten: '+name)
        restored=0
        for name,info in actual.items():
            dest=contained(name,root)
            if dest.exists():continue
            dest.parent.mkdir(parents=True,exist_ok=True)
            partial=dest.with_name(dest.name+'.download')
            h=sha256()
            with z.open(info)as src,partial.open('wb')as out:
                for chunk in iter(lambda:src.read(1024*1024),b''):
                    h.update(chunk);out.write(chunk)
            if h.hexdigest()!=targets[name]['sha256']:
                partial.unlink(missing_ok=True);raise ValueError('Member checksum failed: '+name)
            partial.replace(dest);restored+=1
    return restored
def fetch(group='core',verify=False):
    manifest=json.loads((ROOT/'data/datasets.json').read_text(encoding='utf8'))
    assets=[a for a in manifest['assets']if group=='all'or a['group']==group]
    if not assets:raise ValueError('No matching dataset group')
    if verify:
        for asset in assets:
            for r in asset['members']:
                p=contained(r['path'])
                if not p.is_file()or digest(p)!=r['sha256']:raise ValueError('Missing or modified dataset file: '+r['path'])
        print(json.dumps(dict(status='passed',verified_files=sum(len(a['members'])for a in assets))))
        return
    token=credential()
    release=api('/repos/'+manifest['repository']+'/releases/tags/'+manifest['tag'],token)
    remote={a['name']:a for a in release['assets']}
    cache=ROOT/'data/.downloads';cache.mkdir(parents=True,exist_ok=True)
    for asset in assets:
        if all(contained(r['path']).is_file()and digest(contained(r['path']))==r['sha256']for r in asset['members']):
            print(json.dumps(dict(asset=asset['name'],status='already_verified')));continue
        remote_asset=remote.get(asset['name'])
        if not remote_asset:raise ValueError('Release asset missing: '+asset['name'])
        path=cache/asset['name']
        if not path.is_file()or digest(path)!=asset['sha256']:
            partial=path.with_name(path.name+'.download')
            with request(remote_asset['url'],token,accept='application/octet-stream')as src,partial.open('wb')as out:
                for chunk in iter(lambda:src.read(1024*1024),b''):out.write(chunk)

            if partial.stat().st_size!=asset['size']or digest(partial)!=asset['sha256']:
                partial.unlink(missing_ok=True);raise ValueError('Downloaded asset failed checksum: '+asset['name'])
            partial.replace(path)
        amount=restore(path,asset['members'])
        print(json.dumps(dict(asset=asset['name'],status='restored',files=amount)),flush=True)
def main():
    parser=argparse.ArgumentParser(description='Restore checksummed private wheel-only release data.')
    parser.add_argument('--group',choices=['core','checkpoints','archive','review','ocr','all'],default='core')
    parser.add_argument('--verify',action='store_true')
    args=parser.parse_args()
    try:fetch(args.group,args.verify)
    except urllib.error.HTTPError as e:raise SystemExit('GitHub API request failed with HTTP '+str(e.code)+'. Check private-repository access.')
if __name__=='__main__':main()


