SALMAN TIKTOK DOWNLOADER — সেটআপ গাইড
=====================================

প্রজেক্টে থাকা ফাইল:
- main.py             : বটের মূল কাজ
- api/index.py        : Vercel webhook endpoint
- requirements.txt    : Python package
- vercel.json         : Vercel configuration
- .python-version     : Python version

১) GitHub-এ আপলোড
-----------------
1. ZIP Extract করুন।
2. GitHub-এ নতুন Repository তৈরি করুন।
3. Extract করা ফাইল ও api ফোল্ডারসহ সব ফাইল Repository-তে আপলোড করুন।
4. api ফোল্ডারের ভেতরে index.py থাকতে হবে।

২) Vercel Deploy
----------------
1. Vercel-এ GitHub Repository Import করুন।
2. Framework Preset: Other রাখুন।
3. Environment Variables-এ নিচের দুটি variable যোগ করুন:

BOT_TOKEN = BotFather থেকে পাওয়া Telegram Bot Token
WEBHOOK_SECRET = নিজের তৈরি একটি গোপন string (উদাহরণ: SalmanBotSecret_2026_ChangeMe)

4. Deploy করুন।
5. Deploy শেষে আপনার URL হবে:
   https://YOUR-PROJECT.vercel.app

6. ব্রাউজারে এই URL খুলে দেখুন:
   https://YOUR-PROJECT.vercel.app/api
   অথবা Vercel-এ function route হিসেবে /api/index ব্যবহার করুন।
   (Webhook URL নিচে দেওয়া /api route-এ যাবে।)

৩) Telegram Webhook চালু
------------------------
Browser-এ এই URL খুলুন (নিজের তথ্য বসাবেন):

https://api.telegram.org/botBOT_TOKEN/setWebhook?url=https://YOUR-PROJECT.vercel.app/api&secret_token=WEBHOOK_SECRET

উদাহরণ:
- BOT_TOKEN-এর জায়গায় আসল Bot Token
- YOUR-PROJECT-এর জায়গায় Vercel project domain
- WEBHOOK_SECRET-এর জায়গায় Environment Variable-এ দেওয়া একই secret

সফল হলে Telegram থেকে {"ok":true,...} আসবে।

গুরুত্বপূর্ণ:
- BOT_TOKEN বা WEBHOOK_SECRET কাউকে দেবেন না এবং GitHub-এ লিখবেন না।
- Vercel Environment Variables যোগ/পরিবর্তন করলে Redeploy করুন।
- TikWM একটি unofficial third-party service; API বা availability বদলাতে পারে।
- Vercel-এর Hobby/Free plan-এ execution ও resource limit আছে।
- Telegram-এ URL দিয়ে ভিডিও পাঠানো সবসময় সফল নাও হতে পারে; বড় বা unsupported ভিডিও ব্যর্থ হতে পারে।
- শুধু নিজের তৈরি বা ব্যবহারের অনুমতি আছে এমন ভিডিও ডাউনলোড/শেয়ার করুন।
- Private/restricted ভিডিও অ্যাক্সেস করার চেষ্টা এই বট করে না।

সমস্যা হলে:
1. Vercel → Project → Logs দেখুন।
2. Environment Variables ঠিক আছে কি না দেখুন।
3. Webhook set করার সময় URL ও secret মিলেছে কি না দেখুন।
