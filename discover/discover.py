"""One-off: download catalogue files and pages so series codes can be chosen from real metadata.
Usage: python3 discover/discover.py discover/targets.json discover/out
Saves each answer (up to 25 MB) and out/_report.json with status and size. Never fails the job."""
import json, os, sys, time, urllib.request
targets, out = json.load(open(sys.argv[1])), sys.argv[2]
os.makedirs(out, exist_ok=True)
UA = {'User-Agent': 'Mozilla/5.0 (EconVitalsJapan discovery)'}
rep = {}
for t in targets:
    for attempt in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(t['url'], headers=UA), timeout=60) as r:
                body = r.read(25_000_000); rep[t['name']] = {'status': r.status, 'bytes': len(body)}
                open(os.path.join(out, t['name']), 'wb').write(body); break
        except urllib.error.HTTPError as e:
            rep[t['name']] = {'status': e.code}
            if e.code < 500: break
        except Exception as e:
            rep[t['name']] = {'status': 0, 'error': f'{type(e).__name__}: {e}'}
        time.sleep(10)
    time.sleep(0.7)
json.dump(rep, open(os.path.join(out, '_report.json'), 'w'), indent=1)
print(json.dumps(rep, indent=1))
