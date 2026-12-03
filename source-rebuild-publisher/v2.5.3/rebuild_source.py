"""Materialize, check, and publish the reconstructed complete source.

Only adds source assets. It never replaces installers or writes Google OTA.
"""
import argparse,base64,hashlib,json,os,shutil,stat,struct,subprocess,sys,urllib.error,urllib.parse,urllib.request,zipfile
from pathlib import Path,PurePosixPath

HERE=Path(__file__).resolve().parent
REPO='SpringThong/NXT-Retro-Music'
PREFIX='https://github.com/'+REPO+'/releases/download/v2.5.3/'
def sha(path):
    with path.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def blob(data):return hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()
def plan():return json.loads((HERE/'manifest.json').read_text())
def safe(root,path):
    p=PurePosixPath(path)
    assert not p.is_absolute() and '..' not in p.parts and path and '\\' not in path,path
    target=root.joinpath(*p.parts)
    assert target.resolve().is_relative_to(root.resolve()),path
    return target
def restore(root):
    m=plan();root.mkdir(parents=True,exist_ok=False)
    payload=HERE/'source-new.zip'
    with payload.open('wb') as out:
        for name in json.loads((HERE/'parts.json').read_text()):out.write(safe(HERE,name).read_bytes())
    assert sha(payload)==m['source_payload_sha256']
    runtime={}
    for key in sorted({r['rom'] for r in m['files'] if r['from']=='runtime'}):
        spec=m['runtimes'][key];p=HERE/spec['name']
        request=urllib.request.Request(PREFIX+spec['name'],headers={'User-Agent':'NXT-source-reconstruction'})
        with urllib.request.urlopen(request,timeout=120) as src,p.open('wb') as dst:shutil.copyfileobj(src,dst)
        assert sha(p)==spec['sha256'];runtime[key]=zipfile.ZipFile(p)
    git=subprocess.Popen(['git','cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
    with zipfile.ZipFile(payload) as new:
        for r in m['files']:
            if r['from']=='git':
                git.stdin.write((r['sha']+'\n').encode());git.stdin.flush()
                header=git.stdout.readline().decode().split();assert header==[r['sha'],'blob',str(r['size'])],header
                data=git.stdout.read(r['size']);assert git.stdout.read(1)==b'\n'
            elif r['from']=='runtime':data=runtime[r['rom']].read(r['member'])
            else:data=new.read(r['sha'])
            assert len(data)==r['size'] and blob(data)==r['sha'],r['path']
            target=safe(root,r['path']);target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(data);target.chmod(int(r['mode'],8)&0o777)
    git.stdin.close();assert git.wait()==0
    for z in runtime.values():z.close()
    # Source build must have no original application frontend/backend as inputs.
    assert not list(root.glob('*/bin/tg5040/musicplayer.elf'))
    assert not list(root.glob('*/bin/tg5040/nxt-spotify-backend'))
    print('Verified complete source materialization:',len(m['files']),'files',flush=True)
def api(path,method='GET',data=None):
    body=None if data is None else json.dumps(data).encode()
    req=urllib.request.Request('https://api.github.com/repos/'+REPO+path,data=body,method=method,headers={'Authorization':'Bearer '+os.environ['GH_TOKEN'],'Accept':'application/vnd.github+json','X-GitHub-Api-Version':'2022-11-28','Content-Type':'application/json'})
    with urllib.request.urlopen(req,timeout=120) as response:return json.load(response)
def command(args,**kwargs):return subprocess.check_output(args,**kwargs).decode().strip()
def validate(root):
    binaries={}
    for rel in ['stock/bin/tg5040/musicplayer.elf','nxredux/bin/tg5040/musicplayer.elf','upstream/bin/tg5040/musicplayer.elf','upstream/bin/tg5040/nxt-spotify-backend','upstream/bin/tg5040/nxt-mv-worker']:
        p=root/rel;b=p.read_bytes()[:20];assert b[:6]==b'\x7fELF\2\1' and struct.unpack_from('<H',b,18)[0]==183,rel
        binaries[rel]={'sha256':sha(p),'size':p.stat().st_size}
    assert len({v['sha256'] for k,v in binaries.items() if k.endswith('musicplayer.elf')})==3
    reports=[]
    for folder in ['stock','nxredux','upstream']:
        p=root/folder/'BUILD_INPUTS_v2.5.3.json';assert p.is_file();reports.append(str(p.relative_to(root)))
    m=json.loads((root/'SOURCE.json').read_text());m.update(stage='reconstructed-source-clean-build-verified',software_validation='BUILD_VALIDATION_2.5.3.json',release_ready=False,physical_hardware_tested=False)
    (root/'SOURCE.json').write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n')
    report={'version':'2.5.3','profile':'complete reconstructed editable source','ci_url':f"https://github.com/{REPO}/actions/runs/{os.environ['GITHUB_RUN_ID']}",'publisher_commit':os.environ['GITHUB_SHA'],'source_transport_sha256':sha(HERE/'manifest.json'),'clean_build':True,'original_frontend_binary_used':False,'original_spotify_backend_used':False,'roms':['Stock','NX-Redux','NextUI'],'compiled_c_units_per_rom':len(json.loads((root/'stock/frontend-sources.json').read_text())),'checks':['Three ARM64 C frontends clean build','Rust backend host unit tests','Rust backend ARM64 cross-build with Cargo.lock','Go MV worker host tests and ARM64 build','Podcast-only Sonic speed/pitch and resume tests','Sidecar parsing, transcript translation and recovery fixtures','221-field Folia draft ASan/UBSan and controls routing','26 Mesa GLES2 shader programs compile/link','Native-size synthetic Nebbia/Metaphor rendering'],'binaries':binaries,'build_reports':reports,'physical_hardware_tested':False,'spotify_authenticated_live_tested':False,'bit_identical_to_existing_installers':False,'google_ota_changed':False,'existing_installers_changed':False}
    (root/'BUILD_VALIDATION_2.5.3.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    print('PASS: all reconstructed-source build checks completed.',flush=True)
def publish(root,out):
    m=plan();report=json.loads((root/'BUILD_VALIDATION_2.5.3.json').read_text());assert report['clean_build']
    release=api('/releases/tags/v2.5.3');previous={a['name']:(a['id'],a['size'],a.get('digest')) for a in release['assets']}
    names={r['path'] for r in m['files']}
    names.update({'BUILD_VALIDATION_2.5.3.json','stock/BUILD_INPUTS_v2.5.3.json','nxredux/BUILD_INPUTS_v2.5.3.json','upstream/BUILD_INPUTS_v2.5.3.json'})
    env={**os.environ,'GIT_INDEX_FILE':str(out/'source.index')}
    out.mkdir(parents=True,exist_ok=True)
    command(['git','read-tree','--empty'],env=env)
    entries=[]
    for rel in sorted(names):
        p=safe(root,rel);data=p.read_bytes();b=blob(data)
        result=command(['git','hash-object','-w','--stdin'],input=data);assert result==b
        mode='100755' if p.stat().st_mode&0o111 else '100644'
        entries.append(f'{mode} {b}\t{rel}\0'.encode())
    subprocess.run(['git','update-index','-z','--index-info'],input=b''.join(entries),env=env,check=True)
    tree=command(['git','write-tree'],env=env)
    git_env={**os.environ,'GIT_AUTHOR_NAME':'SpringThong','GIT_AUTHOR_EMAIL':'SpringThong@users.noreply.github.com','GIT_COMMITTER_NAME':'SpringThong','GIT_COMMITTER_EMAIL':'SpringThong@users.noreply.github.com'}
    commit=command(['git','commit-tree',tree,'-p',m['old_source_commit']],input=b'Reconstruct complete editable NXT Retro Music 2.5.3 source; clean builds verified\n',env=git_env)
    # Refuses to replace an existing different source branch.
    try:current=api('/git/ref/heads/'+m['branch'])
    except urllib.error.HTTPError as error:
        if error.code!=404:raise
        current=None
    if current:
        existing=api('/git/commits/'+current['object']['sha']);assert existing['tree']['sha']==tree,'Existing source branch differs; refuse overwrite'
        commit=current['object']['sha']
    else:
        subprocess.run(['git','push','origin',commit+':refs/heads/'+m['branch']],check=True)
    archive=out/(m['source_name']+'.zip')
    with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        for rel in sorted(names):
            p=safe(root,rel);info=zipfile.ZipInfo(m['source_name']+'/'+rel,(2026,12,3,0,0,0));info.create_system=3;info.compress_type=zipfile.ZIP_DEFLATED;info.external_attr=(stat.S_IFREG|stat.S_IMODE(p.stat().st_mode))<<16
            with p.open('rb') as src,z.open(info,'w') as dst:shutil.copyfileobj(src,dst,1024*1024)
    with zipfile.ZipFile(archive) as z:assert z.testzip() is None and len(z.namelist())==len(names)
    checksum=out/'SHA256SUMS_Source_Reconstructed_v2.5.3.txt';checksum.write_text(sha(archive)+'  '+archive.name+'\n')
    validation=out/'BUILD_VALIDATION_Source_Reconstructed_v2.5.3.json';shutil.copyfile(root/'BUILD_VALIDATION_2.5.3.json',validation)
    existing={a['name']:a for a in release['assets']}
    for file in [archive,checksum,validation]:
        expected='sha256:'+sha(file)
        if file.name in existing:
            a=existing[file.name];assert a['size']==file.stat().st_size and a.get('digest')==expected,'Different source asset already exists; refuse overwrite'
        else:
            req=urllib.request.Request('https://uploads.github.com/repos/'+REPO+'/releases/'+str(release['id'])+'/assets?name='+urllib.parse.quote(file.name),data=file.read_bytes(),method='POST',headers={'Authorization':'Bearer '+os.environ['GH_TOKEN'],'Content-Type':'application/zip' if file.suffix=='.zip' else 'application/octet-stream','Accept':'application/vnd.github+json'})
            with urllib.request.urlopen(req,timeout=300) as response:a=json.load(response)
            assert a['size']==file.stat().st_size and a.get('digest')==expected
        print('Verified new release asset:',file.name,file.stat().st_size,expected,flush=True)
    latest=api('/releases/'+str(release['id']))
    now={a['name']:(a['id'],a['size'],a.get('digest')) for a in latest['assets']}
    assert all(now.get(k)==v for k,v in previous.items()),'Existing release asset changed'
    # Verify the user's actual public download route, not just API metadata.
    digest=hashlib.sha256();downloaded=0
    request=urllib.request.Request(PREFIX+archive.name,headers={'User-Agent':'NXT-source-download-verification'})
    with urllib.request.urlopen(request,timeout=180) as response:
        while block:=response.read(1024*1024):digest.update(block);downloaded+=len(block)
    assert downloaded==archive.stat().st_size and digest.hexdigest()==sha(archive),'Public source download mismatch'
    print('PASS: public source ZIP downloaded again and SHA-256 verified.',flush=True)
    marker='<!-- full-source-reconstructed-2.5.3 -->'
    body=latest.get('body') or ''
    if marker not in body:
        body+='\n\n'+marker+'\n### Full source 2.5.3 — bản tái dựng\n\n'
        body+=f'- [Tải full source]({PREFIX}{archive.name}) · [Xem mã nguồn](https://github.com/{REPO}/tree/{m["branch"]})\n'
        body+='- Có C frontend, Rust Spotify/Librespot, Go MV, source helper, tài nguyên và recipe build. Cả ba frontend cùng backend mới đã build sạch trên Actions; không dùng binary frontend cũ.\n'
        body+='- Source 2.5.2 nguyên bản không khôi phục được. Một phần renderer được tái dựng; **không khẳng định giống từng byte với bộ cài đang phát hành**. Cần test build mới trên máy trước khi thay thế.\n'
        body+='- Bộ cài đã đăng và Google Drive OTA được giữ nguyên. Xem SOURCE_PROVENANCE.md và báo cáo BUILD_VALIDATION đính kèm.\n'
        api('/releases/'+str(release['id']),'PATCH',{'body':body})
    print('Published source branch:',commit,flush=True)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('action',choices=['restore','validate','publish']);p.add_argument('root',type=Path);p.add_argument('--out',type=Path,default=Path('source-output'));a=p.parse_args()
    {'restore':lambda:restore(a.root),'validate':lambda:validate(a.root),'publish':lambda:publish(a.root,a.out.resolve())}[a.action]()
