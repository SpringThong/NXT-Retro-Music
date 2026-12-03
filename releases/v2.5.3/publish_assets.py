"""Reconstruct the exact checked release ZIPs from public 2.5.2 assets.

Sparse edits carry the locally compiled additions; existing assets are copied
from the exact hash-pinned original release. No compilation happens on the runner.
"""
import hashlib,json,os,shutil,sys,tempfile,urllib.request,zipfile,zlib
from pathlib import Path
REPO='SpringThong/NXT-Retro-Music'
def sha(path):
 with path.open('rb') as stream:return hashlib.file_digest(stream,'sha256').hexdigest()
def restore(payload,output,bases=None):
 assert zlib.ZLIB_RUNTIME_VERSION=='1.3.2','Use the pinned zlib 1.3.2 compression runtime'
 output.mkdir(parents=True,exist_ok=True)
 with zipfile.ZipFile(payload) as package,tempfile.TemporaryDirectory() as temp:
  plan=json.loads(package.read('plan.json'));workspace=Path(temp)
  for asset in plan['assets']:
   target=output/asset['name']
   if asset['kind']=='file':target.write_bytes(package.read(asset['payload']))
   else:
    base=Path(bases)/asset['base_name'] if bases else workspace/asset['base_name']
    if not bases:
     request=urllib.request.Request(asset['base_url'],headers={'User-Agent':'NXT-Retro-Music-release-publisher'})
     with urllib.request.urlopen(request,timeout=120) as source,base.open('wb') as destination:shutil.copyfileobj(source,destination)
    assert sha(base)==asset['base_sha256'],asset['base_name']
    with zipfile.ZipFile(base) as old,zipfile.ZipFile(target,'w') as new:
     for row in asset['entries']:
      if row['kind']=='copy':data=old.read(row['base_name'])
      elif row['kind']=='file':data=package.read(row['payload'])
      else:
       data=bytearray(old.read(row['base_name']));data=data[:row['size']]
       if len(data)<row['size']:data.extend(bytes(row['size']-len(data)))
       for offset,member in row['patches']:
        part=package.read(member);data[offset:offset+len(part)]=part
       data=bytes(data)
      assert hashlib.sha256(data).hexdigest()==row['sha256'],row['name']
      entry=zipfile.ZipInfo(row['name'],tuple(row['date_time']))
      for key,value in row['info'].items():setattr(entry,key,value)
      new.writestr(entry,data)
   assert target.stat().st_size==asset['size'] and sha(target)==asset['sha256'],asset['name']
   print(asset['name'],asset['size'],asset['sha256'],flush=True)
 return plan
def api(path,method='GET',data=None,content_type='application/json'):
 token=os.environ['GH_TOKEN'];body=data
 if data is not None and content_type=='application/json':body=json.dumps(data).encode()
 req=urllib.request.Request('https://api.github.com/repos/'+REPO+path,data=body,method=method,headers={'Authorization':'Bearer '+token,'Accept':'application/vnd.github+json','X-GitHub-Api-Version':'2022-11-28','Content-Type':content_type})
 with urllib.request.urlopen(req,timeout=180) as response:return json.load(response)
def publish(output,notes,plan):
 # Create a draft until every uploaded file has the expected size and digest.
 try:release=api('/releases/tags/v2.5.3')
 except urllib.error.HTTPError as error:
  if error.code!=404:raise
  release=api('/releases','POST',{'tag_name':'v2.5.3','target_commitish':os.environ['GITHUB_SHA'],'name':'NXT Retro Music v2.5.3','body':notes.read_text(),'draft':True,'prerelease':False})
 existing={a['name']:a for a in release['assets']}
 for spec in plan['assets']:
  asset=existing.get(spec['name'])
  if asset:
   assert asset['size']==spec['size'] and asset.get('digest')=='sha256:'+spec['sha256'],'Different asset already exists; stop without replacing it'
   continue
  file=output/spec['name']
  req=urllib.request.Request('https://uploads.github.com/repos/'+REPO+'/releases/'+str(release['id'])+'/assets?name='+urllib.parse.quote(file.name),data=file.read_bytes(),method='POST',headers={'Authorization':'Bearer '+os.environ['GH_TOKEN'],'Content-Type':'application/octet-stream','Accept':'application/vnd.github+json'})
  with urllib.request.urlopen(req,timeout=300) as response:asset=json.load(response)
  assert asset['size']==spec['size'] and asset.get('digest')=='sha256:'+spec['sha256'],file.name
 release=api('/releases/'+str(release['id']))
 actual={a['name']:a for a in release['assets']}
 assert all(actual[s['name']]['size']==s['size'] and actual[s['name']].get('digest')=='sha256:'+s['sha256'] for s in plan['assets'])
 api('/releases/'+str(release['id']),'PATCH',{'draft':False,'make_latest':'true','body':notes.read_text()})
 print('Published '+release['html_url'],flush=True)
if __name__=='__main__':
 import urllib.error,urllib.parse
 payload=Path(sys.argv[1]);output=Path(sys.argv[2]);plan=restore(payload,output,sys.argv[4] if len(sys.argv)>4 else None)
 if len(sys.argv)>3 and sys.argv[3]=='publish':publish(output,payload.with_name('RELEASE_NOTES.md'),plan)
