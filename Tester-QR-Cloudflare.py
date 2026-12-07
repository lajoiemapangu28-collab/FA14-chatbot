import json, os, pathlib, ssl, urllib.request, urllib.error
import certifi
base='https://innova-recapitulatif.lajoiemapangu28.workers.dev'
keyfile=pathlib.Path(os.environ.get('LOCALAPPDATA',str(pathlib.Path.home())))/'INNOVA'/'recap-key.txt'
key=keyfile.read_text(encoding='utf-8-sig').strip() if keyfile.is_file() else os.environ.get('INNOVA_API_KEY','').strip()
ctx=ssl.create_default_context(cafile=certifi.where())
headers={'User-Agent':'Mozilla/5.0 INNOVA-Kiosk/1.0','Accept':'application/json'}
try:
    with urllib.request.urlopen(urllib.request.Request(base+'/health',headers=headers),context=ctx,timeout=12) as r:
        print('HEALTH:',r.status,r.read(250).decode('utf-8','replace'))
except Exception as e:
    print('ECHEC HEALTH:',repr(e));raise SystemExit(1)
if not key:
    print('CLE ABSENTE : lancez Configurer-QR-Permanent.bat');raise SystemExit(2)
payload=json.dumps({'turns':[{'question':'Test INNOVA','answer':'Test du QR de la borne','links':[]}],'lang':'fr'}).encode()
req=urllib.request.Request(base+'/api/recaps',data=payload,method='POST',headers={**headers,'Content-Type':'application/json','X-Innova-Key':key})
try:
    with urllib.request.urlopen(req,context=ctx,timeout=20) as r:
        result=json.load(r)
        url=result.get('url') or result.get('link') or (base+'/reprise/'+result['token'] if 'token' in result else '')
        print('TRANSFERT REUSSI:',r.status)
        print('LIEN TELEPHONE:',url or '(aucun lien recu)')
except urllib.error.HTTPError as e:
    print('ECHEC TRANSFERT HTTP',e.code)
    if e.code==401: print('La cle du PC ne correspond pas au secret INNOVA_API_KEY sur Cloudflare.')
    else: print(e.read(350).decode('utf-8','replace'))
except Exception as e: print('ECHEC TRANSFERT:',repr(e))
