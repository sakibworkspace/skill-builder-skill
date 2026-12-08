# Example: Building a Social-Media Post Skill (beginner, Bangla-speaking user)

> **Illustrative example** — a condensed transcript showing the Skill Builder
> process: one question at a time, a visible ledger, a confirmation gate,
> and only then building. The user writes mostly in Bangla; the builder
> replies in Bangla (shown here in English translation, with the user's
> key phrases kept).

---

**User:** আমি একটা skill বানাতে চাই, যেটা দিয়ে আমার Facebook post লেখা যাবে।

**Builder:** খুব ভালো। আমি একটা একটা করে প্রশ্ন করব, যাতে পুরো বিষয়টা
পরিষ্কার হয়। সব পরিষ্কার হলে আমি একটা summary দেখাব — আপনি confirm করলে
তবেই skill তৈরি শুরু করব। প্রথম প্রশ্ন: এই postগুলো মূলত কী নিয়ে হবে —
আপনার কাজ, ব্যক্তিগত ভাবনা, নাকি অন্য কিছু?

**User:** আমার কাজ আর শেখা জিনিস নিয়ে। Design আর AI tools নিয়ে।

**Builder:** বুঝলাম — design ও AI tools নিয়ে কাজের post। পরের প্রশ্ন:
post-এর ভাষা কী হবে — শুধু বাংলা, শুধু English, নাকি দুটোই?

**User:** Facebook-এ বাংলা। LinkedIn-এ English, তারপর বাংলাটাও।

**Builder:** ঠিক আছে। এখন বলুন, একটা post কত বড় হবে? ছোট (৫–৬ লাইন)
নাকি বিস্তারিত, যাতে মানুষ পড়ে উপকার পায়?

**User:** বিস্তারিত। মানুষ যেন পড়ে কিছু শেখে। আর emoji ব্যবহার করবে না।

**Builder:** নোট করলাম: বিস্তারিত, শিক্ষামূলক, emoji নয়। একটা গুরুত্বপূর্ণ
প্রশ্ন: skill কি আপনার নিজের অভিজ্ঞতার গল্প বানিয়ে লিখতে পারবে, নাকি
শুধু আপনি যা বলবেন তাই নিয়ে লিখবে?

**User:** বানানো গল্প না। আমি যা বলব, বা সাধারণ ভাবনা — সেটাই।

**Builder:** এটা খুব ভালো নিয়ম, skill-এ স্পষ্ট করে লিখে দেব। শেষের
দিকের প্রশ্ন: post তৈরি হলে skill কি সরাসরি publish করবে, নাকি আগে
আপনাকে দেখাবে?

**User:** আগে আমাকে দেখাবে। আমি ok বললে তবেই publish।

**Builder:** আর post-এর সঙ্গে image লাগবে? লাগলে কেমন?

**User:** হ্যাঁ, title image। মাঝখানে বড় title, নিচে ছোট করে আমার নাম
আর তারিখ।

### Ledger at this point
| Item | Status |
|---|---|
| Topic: design + AI tools, work & learning | Confirmed |
| Facebook Bangla; LinkedIn English then Bangla | Confirmed |
| Long, educational posts; no emoji | Confirmed |
| No invented personal stories | Confirmed |
| Draft first, publish only after approval | Confirmed |
| Title image, name + date at bottom | Confirmed |
| Signature style "Mi Sakib + date" | Assumed default |
| Post frequency/schedule | Unresolved → asked next |

**Builder:** প্রায় পরিষ্কার। শুধু একটা জিনিস: এই skill কখন ব্যবহার
করবেন — আপনি topic বললেই, নাকি নির্দিষ্ট সময়ে নিজে থেকে draft দেবে?

**User:** আমি topic বললে। সময়েরটা আলাদা ব্যবস্থা আছে।

### Confirmation gate
**Builder:** তাহলে summary শুনুন: **social-post-writer** skill — আপনি
topic দিলে বিস্তারিত, শিক্ষামূলক post draft করবে; Facebook-এর জন্য
বাংলা, LinkedIn-এর জন্য English তারপর বাংলা; emoji নয়; বানানো গল্প
নয়; title image-এর নির্দেশনা থাকবে; publish-এর আগে অবশ্যই আপনার
অনুমোদন নেবে। ধরে নিয়েছি: শেষে "Mi Sakib" ও তারিখ থাকবে।
**Confirm করলে তৈরি শুরু করি — নাকি কিছু বদলাবেন?**

**User:** Confirm. শুরু করো।

### Build (only after the gate)
**Builder:** তৈরি করছি। প্রথমে skill-এর structure দেখুন: একটাই
SKILL.md, সঙ্গে post template। ঠিক আছে? … *(user approves)* … Draft
তৈরি। এখন ৩টা test topic দিয়ে পরীক্ষা করি — একটা design, একটা AI
tool, একটা যেখানে গল্প বানানোর লোভ হবে। তৃতীয়টায় skill গল্প বানায়নি,
ভালো। একটা জায়গায় post বেশি লম্বা হয়েছে — নিয়মটা একটু কড়া করে
আবার test করলাম, এখন ঠিক।

**Result:** `social-post-writer/` skill folder + paste-in PROMPT.md,
validated (name, description, <500 lines) and tested on 3 cases with
results recorded honestly, including the one failure and its fix.
