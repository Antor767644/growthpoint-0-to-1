# অনলাইন বিজনেস জার্নি 0 to 1 — GrowthPoint BD

ইন্টার‌্যাক্টিভ চেকলিস্ট ওয়েব অ্যাপ। কাস্টমাররা নিজেরা ব্যবহার করে চেকবক্সে টিক দিয়ে
দেখতে পারবে তারা কতটুকু সেটআপ করতে পেরেছে।

**সোর্স:** `0_to_1_-_December_2026.pdf` — "অনলাইন বিজনেস জার্নি 0 to 1" গাইড।
**লাইভ লিংক:** `https://growthpoint-0-to-1.growthpointbd.workers.dev/`

## যা আছে

- **২৮টি ধাপ, ৬টি অংশ** (PDF-এর পুরো কনটেন্ট, কিছু বাদ দেওয়া হয়নি):
  1. ভিত্তি ও মালিকানা (ধাপ ১–৪)
  2. বিজ্ঞাপনের ইঞ্জিন (ধাপ ৫–৭)
  3. ট্র্যাকিং ও অনলাইন ঠিকানা (ধাপ ৮–১০)
  4. বিক্রির বার্তা ও কৌশল (ধাপ ১১–১৬)
  5. প্রথম অর্ডার, প্রথম লিড ও অপারেশন (ধাপ ১৭–২৩)
  6. হিসাব, ডাটা ও সুরক্ষা (ধাপ ২৪–২৮)
- প্রতিটি ধাপে: বাংলা শিরোনাম + ইংরেজি শিরোনাম, ট্যাগ (সেলস + লিড / শুধু সেলস),
  এটা কী / কেন জরুরি / কী করবেন, এবং ⚠ সতর্কতা বক্স।
- **পরিচয়:** প্রথমে নাম ও মোবাইল নম্বর দিতে হয় (ব্রাউজারে সংরক্ষিত থাকে)।
  পরিচয় না দিলে চেকবক্স বন্ধ থাকে।
- **লক্ষ্য বাছাই:** সেলস চাই / লিড চাই / দুটোই। লিড মোডে শুধু সেলসের ৬টি ধাপ
  (৯, ১৭, ১৮, ১৯, ২২, ২৩) লুকিয়ে যায় — মোট ২২ ধাপ, প্রগ্রেস সেই অনুযায়ী বদলায়।
- **প্রগ্রেস:** উপরে স্টিকি প্রগ্রেস বার (X / ২৮ বা /২২, শতাংশ, উৎসাহমূলক বার্তা),
  প্রতিটি অংশের নিজের মিনি প্রগ্রেস বার (যেমন ২/৪ সম্পন্ন), ১০০% হলে অভিনন্দন ব্যানার।
- **টিক সংরক্ষণ:** প্রতিটি ধাপের "আমি এই ধাপ সম্পন্ন করেছি" চেকবক্স — টিক দিলে কার্ড
  সবুজ হয়, সব প্রগ্রেস বার সাথে সাথে আপডেট হয়। সাথে সিঙ্ক স্ট্যাটাস দেখায়
  (সংরক্ষণ হচ্ছে… / সংরক্ষিত ✓ / পরে আবার চেষ্টা হবে)।
- **বোতাম:** "অগ্রগতি কপি করুন" (বাংলা সারাংশ ক্লিপবোর্ডে) ও "অগ্রগতি রিসেট করুন" (কনফার্ম সহ)।
- **ব্র্যান্ডিং:** GrowthPoint BD লাল (#E30613) ও সাদা, প্রিমিয়াম মিনিমাল ডিজাইন,
  অফিসিয়াল লোগো, Noto Sans Bengali + Inter ফন্ট। সম্পূর্ণ মোবাইল রেসপন্সিভ।

## অগ্রগতি কোথায় যায়? (প্রাইভেট সংগ্রহ)

```
কাস্টমারের ব্রাউজার  →  Worker POST /api/progress  →  Google Form
     (localStorage-তেও থাকে)      (একই origin)        →  প্রাইভেট Response Sheet
```

- ব্যবহারকারী টিক দিলে বা লক্ষ্য বদলালে, ~১.৫ সেকেন্ড পর অ্যাপ একই origin-এর
  `/api/progress`-এ JSON পাঠায়: নাম, মোবাইল, লক্ষ্য, সম্পন্ন ধাপের নম্বর,
  মোট ধাপ, শতাংশ, ঢাকা সময়।
- Worker সেটা Google Form-এর `formResponse` এন্ডপয়েন্টে পাঠায়। Form-এর
  উত্তরগুলো Form-এর প্রাইভেট Response Sheet-এ জমা হয়।
- **Sheet-এর লিংক, Form-এর লিংক বা entry ID — কোনোটাই অ্যাপের HTML-এ নেই।**
  Form URL ও entry ID শুধু `worker.js`-এ (সার্ভার-সাইডে) থাকে, যা ব্রাউজারে
  কখনো পাঠানো হয় না। Response Sheet প্রাইভেট — শুধু মালিকের Google
  অ্যাকাউন্ট (mehedihasanantor644@gmail.com) দেখতে পারে; অ্যাপ ব্যবহারকারীরা
  একে অপরের ডাটা দেখতে পায় না।
- সিঙ্ক ব্যর্থ হলেও অ্যাপ থামে না — localStorage-ই ভিজিটরের জন্য সত্যের উৎস
  থাকে, পরের পরিবর্তনে আবার চেষ্টা হয়।

## ফাইল

| ফাইল | কাজ |
|---|---|
| `index.html` | পুরো অ্যাপ — CSS + JS ইনলাইন, শুধু লোগো (base64-এমবেডেড) ও Google Fonts বাইরে থেকে আসে |
| `worker.js` | **ডেপ্লয় হয় এটা।** Worker: অ্যাপ সার্ভ করে + `/api/progress` ফরওয়ার্ড করে। Generated — সরাসরি এডিট করবেন না |
| `tools/build.py` | `index.html` থেকে `worker.js` রিজেনারেট করে (HTML JSON string হিসেবে এমবেড করে) |
| `logo.png` / `logo-small.png` | GrowthPoint BD লোগো (আসল ও ছোট সংস্করণ; অ্যাপে base64-এমবেডেড) |
| `wrangler.toml` | Worker নাম `growthpoint-0-to-1`, main `worker.js` |
| `README.md` | এই ফাইল |

## অ্যাপ বদলালে

`index.html` এডিট করুন, তারপর:

```bash
python3 tools/build.py   # worker.js রিজেনারেট হবে
node --check worker.js   # (ES module হিসেবে চেক করতে .mjs কপি করে নিন)
```

তারপর নিচের মতো আবার ডেপ্লয় করুন।

## ডেপ্লয় (Cloudflare — wrangler login ছাড়া)

Wrangler CLI লগইন করা নেই, তাই Cloudflare কানেক্টর দিয়ে Worker Script API-তে
PUT করা হয় (multipart FormData: metadata + worker.js):

```bash
python3 - << 'EOF'
import json, subprocess
code = open('worker.js', encoding='utf-8').read()
execute_code = (
  "async () => {\n"
  "  const code = " + json.dumps(code, ensure_ascii=False) + ";\n"
  "  const form = new FormData();\n"
  "  form.append('metadata', new Blob([JSON.stringify({main_module: 'worker.js'})], {type: 'application/json'}));\n"
  "  form.append('worker.js', new Blob([code], {type: 'application/javascript+module'}), 'worker.js');\n"
  "  const res = await cloudflare.request({method: 'PUT', path: `/accounts/${accountId}/workers/scripts/growthpoint-0-to-1`, body: form});\n"
  "  return {success: res.success, id: res.result && res.result.id, errors: res.errors};\n"
  "}"
)
args = {"account_id": "dc7f69b908b5811bb34500cd211f7816", "code": execute_code}
subprocess.run(["/opt/hatch/bin/cloudflare", "execute", "--arguments-json", json.dumps(args)], check=True)
EOF
```

লাইভ: `https://growthpoint-0-to-1.growthpointbd.workers.dev/`

যাচাই:

```bash
curl -s https://growthpoint-0-to-1.growthpointbd.workers.dev/ | grep -c "আমি এই ধাপ সম্পন্ন করেছি"
curl -s -X POST https://growthpoint-0-to-1.growthpointbd.workers.dev/api/progress \
  -H 'Content-Type: application/json' \
  -d '{"name":"Test User","phone":"01900000000","goal":"Sales","done":[1,2,3],"total":28,"percent":11,"updated_at":"2026-12-02T00:00:00+06:00"}'
# -> {"ok":true} হলে Form-এ উত্তর জমা হয়েছে; Response Sheet-এ সারি দেখে নিন।
```

## যোগাযোগ

GrowthPoint BD — Your Digital Growth Partner
contact@growthpointbd.com · +880 1895-285495 · growthpointbd.com

## Entry-ID lesson (2026-12-02, verified live)
Google Forms POST entry IDs are the INNER ids in FB_PUBLIC_LOAD_DATA_
(question[4][0][0]), NOT the question ids (question[0]). Posting with the
question ids records timestamp-only blank responses. The Worker also fetches
the form page fresh on every submission to get the current fbzx token
(it rotates per page load) and posts fvv=1, draftResponse=[], pageHistory=0,
submissionTimestamp=-1. Verified live: a POST to /api/progress appears in
the Sheet with every field filled. Test rows were deleted afterwards, so
the Sheet starts clean with only the header row.
