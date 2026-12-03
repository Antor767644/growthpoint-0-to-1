#!/usr/bin/env python3
"""Deploy growthpoint-0-to-1 Worker via the Cloudflare connector (no wrangler login).
Run from ~/workspace/growthpoint-0-to-1/ after: python3 tools/build.py
"""
import json
import subprocess
import sys

code = open("worker.js", encoding="utf-8").read()
execute_code = (
    "async () => {\n"
    "  const code = " + json.dumps(code, ensure_ascii=False) + ";\n"
    "  const form = new FormData();\n"
    "  form.append('metadata', new Blob([JSON.stringify({main_module: 'worker.js', bindings: [{type: 'd1', name: 'DB', id: '73a1b35c-6006-45aa-b868-722975253417'}]})], {type: 'application/json'}));\n"
    "  form.append('worker.js', new Blob([code], {type: 'application/javascript+module'}), 'worker.js');\n"
    "  const res = await cloudflare.request({method: 'PUT', path: `/accounts/${accountId}/workers/scripts/growthpoint-0-to-1`, body: form});\n"
    "  return {success: res.success, id: res.result && res.result.id, errors: res.errors};\n"
    "}"
)
args = {"account_id": "dc7f69b908b5811bb34500cd211f7816", "code": execute_code}
r = subprocess.run(
    ["/opt/hatch/bin/cloudflare", "execute", "--arguments-json", json.dumps(args)],
    capture_output=True, text=True, timeout=300,
)
print(r.stdout)
print(r.stderr, file=sys.stderr)
sys.exit(r.returncode)
