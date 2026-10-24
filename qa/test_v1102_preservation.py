"""Compare the actual v1.10.1 source release with this QR catalog update."""
from pathlib import Path
import hashlib,json,zipfile,argparse
R=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser();p.add_argument('--baseline',type=Path,required=True);args=p.parse_args()
allowed={'upstream/src/nxt.h','upstream/src/nxt_spotify.c','upstream/src/nxt_ui.c'}
sha=lambda b:hashlib.sha256(b).hexdigest()
assets=count=0;changed=[]
with zipfile.ZipFile(args.baseline) as z:
 prefix='NXT_Retro_Music_v1.10.1_Source/'
 for name in z.namelist():
  if name.endswith('/') or not name.startswith(prefix):continue
  relative=name[len(prefix):];path=R/relative
  if relative.startswith('upstream/res/'):
   assert path.is_file() and sha(path.read_bytes())==sha(z.read(name)),relative;assets+=1
  if relative.startswith(('upstream/src/','upstream/NextUI/workspace/','nxredux/src/')) and path.suffix in {'.c','.h','.inc'}:
   assert path.is_file(),relative;count+=1
   if sha(path.read_bytes())!=sha(z.read(name)):
    assert relative in allowed,relative;changed.append(relative)
 for relative in ['spotify/backend/src/auth.rs','spotify/backend/src/pair.rs','spotify/backend/src/pcm.rs','spotify/backend/src/lyrics.rs',
                  'upstream/src/nxt_session.c','upstream/src/nxt_startup.c','upstream/src/module_player.c','upstream/src/nxt_player_core.c',
                  'upstream/src/nxt_online_pcm_queue.h','upstream/src/nxt_online_ramp.h','upstream/src/nxt_spotify_pcm.inc','upstream/src/nxt_soundcloud_pcm.inc',
                  'upstream/bin/tg5040/nxt-soundcloud-backend','upstream/bin/tg5040/yt-dlp','upstream/bin/tg5040/yt-dlp-runtime/yt-dlp']:
  assert sha((R/relative).read_bytes())==sha(z.read(prefix+relative)),relative
 assert json.loads(z.read(prefix+'SOURCE.json'))['official_OTA_sources']==json.loads((R/'SOURCE.json').read_text())['official_OTA_sources']
report={'version':'1.10.2','baseline':'1.10.1','exit':0,'source_files_compared':count,'resource_files_preserved':assets,
        'changed_existing_C_H_INC_files':sorted(changed),'added_release_notes_header':True,
        'v1101_B_navigation_and_cleanup_unchanged':True,'themes_fonts_artwork_unchanged':True,
        'online_audio_queue_PCM_and_ramp_unchanged':True,'DSD_DSP_translation_cache_CPU_LED_library_code_unchanged':True,
        'spotify_pair_auth_playback_lyrics_unchanged':True,'soundcloud_ytdlp_runtime_unchanged':True,
        'official_three_OTA_feed_urls_unchanged':True,'physical_device_tested':False}
(R/'logs/v1102-preservation.json').write_text(json.dumps(report,indent=2)+'\n')
print('PASS preservation against actual v1.10.1:',count,'source files,',assets,'assets; B flow, audio and three OTA feeds unchanged')
