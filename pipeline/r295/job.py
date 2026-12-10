# job.py (295, Titan Idols anime clips of the 12 heroes) <clip> <generationId> [note]: append a Kling job to kling_tasks_ti.json (ids only: no URLs, no tickets)
import sys, json, os, datetime
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'kling_tasks_ti.json')
J = json.load(open(p, encoding='utf-8')) if os.path.exists(p) else {'model': 'kling-video-v4_0', 'settings': '3 s, 720p, imageCount 1, first = tail = tight picture, 30 credits per clip', 'jobs': []}
clip, gid = sys.argv[1:3]
J['jobs'].append({'clip': clip, 'id': gid, 'at': datetime.datetime.now().strftime('%Y-%m-%d %H:%M'), 'note': ' '.join(sys.argv[3:])})
json.dump(J, open(p, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print(len(J['jobs']), 'jobs logged')
