# V002 — مسودة سجل النشر على قوالب المنصات (DRAFT)

> **الرمز:** `V002_PLATFORM-RECORD_DRAFT` · **الحالة:** **مسودة — لا صف في السجل القانوني**
> **التاريخ:** 2026-12-16 · **المرجع:** `03-التوزيع/PLATFORM-TEMPLATES/*` · `PUBLICATION-AND-DISTRIBUTION-RULES.md` · `DISTRIBUTION-ARCHITECTURE.md §5–6`
> **لماذا مسودة:** السجل `PLATFORM-PUBLICATION-REGISTER.csv` لا يُعبَّأ قبل حسم `content_id` (§13). هذه مسودة عمل داخل المشروع.

---

## 1. العوائق الأربعة — تمنع أي صف قانوني

| # | العائق | الحقل | القاعدة |
|---:|---|---|---|
| ١ | مخطّط `content_id` غير محسوم | `content_id` | `PUB-R-01` · §13 #1 |
| ٢ | صيغة `PROJECT-ID` — `NEEDS_CONFIRMATION` | `production_project_id` | §13 #3 |
| ٣ | لا ملف تصميم معتمد للغلاف | `thumbnail_ref` | قالب YOUTUBE §2 |
| ٤ | لا قائمة أساسية معتمدة | `primary_playlist` | قالب YOUTUBE §2 |

**والأثر:** كل صف أدناه يبقى `NOT_READY` مع سبب مكتوب في `notes` — ولا يُرقّى.

---

## 2. الصفوف المقترحة — ١٦ صفًا

**القيم الثابتة الآن:** `content_id` **فارغ** · `production_project_id` **فارغ** · `publication_record_id` **فارغ** (لم تُحسم الصيغة) · `actual_publish_date` **فارغ** · `external_post_id` **فارغ** · `external_post_url` **فارغ** · `verification_status` = `NOT_LIVE_VERIFIED` · `owner_approval` = `PENDING`.

### ٢-أ. يوتيوب — أربعة أنواع (منفصلة وجوبًا)

| # | `platform` | `post_type` | `media_path` | `copy_file_path` | `planned` | `publication_status` | ملاحظة |
|---:|---|---|---|---|---|---|---:|
| ١ | `YOUTUBE` | `LONG_FORM` | `[يُملأ: ملف الفيديو النهائي]` | `07-النشر/V002_PUBLISH_v1.1.md` | 2026-12-16 | `NOT_READY` | المانع: `thumbnail_ref` + `primary_playlist` + `chapters` تقديرية |
| ٢ | `YOUTUBE` | `PINNED_COMMENT` | — | `07-النشر/V002_POSTS_v1.0.md` §2 | 2026-12-16 | `NOT_READY` | **صف مستقل** — `PUB-R-20` · لا يُنشر قبل الفيديو |
| ٣ | `YOUTUBE` | `COMMUNITY_POST` | — | `07-النشر/V002_POSTS_v1.0.md` §2-ب | 2026-12-16 | `NOT_READY` | يتضمن التصويت · `RELEASE_ANNOUNCEMENT` |
| ٤ | `YOUTUBE` | `SHORT` | `[يُملأ]` | `02_SHORTS/…` | مؤجّل | `NOT_READY` | الشورت ١ — `S-L002-01` · `PUB-R-14` |
| ٥ | `YOUTUBE` | `SHORT` | `[يُملأ]` | `02_SHORTS/…` | مؤجّل | `NOT_READY` | الشورت ٢ |
| ٦ | `YOUTUBE` | `SHORT` | `[يُملأ]` | `02_SHORTS/…` | مؤجّل | `NOT_READY` | الشورت ٣ |
| ٧ | `YOUTUBE` | `SHORT` | `[يُملأ]` | `02_SHORTS/…` | مؤجّل | `NOT_READY` | الشورت ٤ |

### ٢-ب. بقية المنصات — مؤجلة بأمر المالك حتى إقرار الطويل

| # | `platform` | `post_type` | `copy_file_path` | `planned` | `publication_status` | ملاحظة |
|---:|---|---|---|---|---|---|
| ٨ | `X` | `THREAD` | `07-النشر/V002_CROSS_PLATFORM_v1.0.md` §6 | مؤجّل | `NOT_READY` | **السلسلة صف واحد** — منقول من `X.md` §3 |
| ٩ | `INSTAGRAM` | `REEL` | `…CROSS_PLATFORM…` §4-أ | مؤجّل | `NOT_READY` | ٤ Reels — ٤ صفوف (٩–١٢) |
| ١٠ | `INSTAGRAM` | `REEL` | — | مؤجّل | `NOT_READY` | — |
| ١١ | `INSTAGRAM` | `REEL` | — | مؤجّل | `NOT_READY` | — |
| ١٢ | `INSTAGRAM` | `REEL` | — | مؤجّل | `NOT_READY` | — |
| ١٣ | `SNAPCHAT` | `SPOTLIGHT` | `…CROSS…` §8 | مؤجّل | `NOT_READY` | ٤ مقاطع — ٤ صفوف (١٣–١٦) |
| ١٤ | `SNAPCHAT` | `SPOTLIGHT` | — | مؤجّل | `NOT_READY` | — |
| ١٥ | `TIKTOK` | `SHORT` | `…CROSS…` §3 | مؤجّل | `NOT_READY` | 🟠 **انظر §4 — نوع غير مؤكد** |
| ١٦ | `FACEBOOK` | `LONG_FORM` | `…CROSS…` §5 | مؤجّل | `NOT_READY` | رفع أصلي |

---

## 3. حقول يوتيوب الإلزامية للطويل — حالتها

| الحقل | إلزامي | الحال | المطلوب |
|---|:-:|---|---|
| `title` | ✅ | ✅ «لماذا يختفي الكلام من رأسك في اللحظة التي تحتاجه فيها؟» | — |
| `description` | ✅ | ✅ `V002_PUBLISH_v1.1` | — |
| `thumbnail_ref` | ✅ | ❌ وصف `DRAFT` بلا ملف | **ملف تصميم الغلاف + مساره** |
| `primary_playlist` | ✅ | ❌ `NEEDS_CONFIRMATION` | **معرّف قائمة واحد** |
| `chapters` | ✅ | 🟠 ٩ تقديرية | **التوقيتات من الفيديو النهائي** |
| `hashtags` | ⬜ | ✅ ٥ | — |
| `end_screen_video` · `end_screen_playlist` | ⬜ | فراغ | يُملأ بمعرّف متحقق أو يبقى فارغًا |
| `pinned_comment` | ✅ | ✅ | **صف مستقل** — #٢ أعلاه |
| `visibility` | ✅ | ⏳ | قرار المالك |
| `disclosure` | عند الحاجة | لا ينطبق | — |
| `external_post_url` | بعد النشر | فراغ | بعد النشر |

---

## 4. أربع نقاط تحتاج قرارًا — لأن التعداد لا يغطيها

| # | النقطة | المشكلة | المقترح |
|---:|---|---|---|
| ١ | **كاروسيل Instagram (٧ شرائح)** | لا نوع له في تعداد `post_type` | إمّا `STORY` أو إسقاط الكاروسيل من الجدول — يحتاج قرارًا |
| ٢ | **TikTok** | لا نوع `TIKTOK_SHORT` — الأنواع المتاحة ليست تسمية منصة | `SHORT` كأقرب — يُثبَّت بقرار |
| ٣ | **Snapchat Story** | غير مُدرج | `STORY` إن أُريد — مستقل عن `SPOTLIGHT` |
| ٤ | **التعليمات `DISCUSSION-QUESTIONS`** | أسئلتنا في `POSTS` غير مسجّلة بحقولها (`question_text` · `intended_use` · `status`) | تسجيلها عند استخدامها |

---

## 5. ما لا يُكتب في هذه المسودة — بأي حال

| # | ممنوع |
|---:|---|
| ١ | رقم صف `publication_record_id` — الصيغة لم تُحسم |
| ٢ | `content_id` أو `production_project_id` مُخترعان |
| ٣ | رابط أو معرّف منشور قبل النشر — `PUB-R-07` |
| ٤ | `actual_publish_date` — `PUB-R-08` |
| ٥ | رقم أداء — `PUB-R-12` |
| ٦ | `VERIFIED` — `PUB-R-09` |
| ٧ | `PUBLISHED` بناءً على وجود ملف — `PUB-R-18` |

---

## 6. عند النشر الفعلي — ثلاث خطوات

1. يُملأ `actual_publish_date` + `external_post_id` (أو `external_post_url`).
2. يُغيّر `publication_status` إلى `PUBLISHED` **أو** `owner_approval` إلى `OWNER_CONFIRMED`.
3. يُفتح الرابط للتحقق ⇒ `VERIFIED`، وإن تعذّر ⇒ يبقى `NOT_LIVE_VERIFIED`.

---

## سجل التحديث

| التاريخ | ما تغيّر | المصدر |
|---|---|---|
| 2026-12-16 | إنشاء المسودة — ١٦ صفًا مقترحًا بلا صف قانوني | أمر مالك: «أ» |
