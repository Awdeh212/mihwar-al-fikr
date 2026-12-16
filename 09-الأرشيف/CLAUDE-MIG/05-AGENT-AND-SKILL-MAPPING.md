# `CLAUDE-MIG-05` — Agent & Skill Mapping

> **المهمة:** `CLAUDE-MIG-05` · **المسؤول:** `orchestrator` · **تاريخ:** 2026-12-08
> **الحالة:** `DELIVERED` (`DESIGN / TARGET`) · **غير معتمد** · لا صلاحية جديدة · لا وكيل جديد
> **المدخل:** `02-OPENCODE-BASELINE-SNAPSHOT.md` (25 وكيلًا) · `03-SHARED-OPERATING-CONTRACT.md` · `DEC-037` · `DEC-043`
> **تنبيه:** كل صف `TARGET` لا يُنشأ الآن. لا `CLAUDE.md` ولا `.claude/**` على القرص.

---

## 1. المبدأ

1. **Mapping 1:1 للوكلاء الـ25:** كل وكيل OpenCode يقابله **Subagent** بنفس الدور والنطاق. لا دمج، لا إضافة، لا حذف.
2. **المراجعون يبقون قراءة فقط** في Claude أيضًا (8 وكلاء).
3. **المهارات إجراءات لا أدوار:** `Skill` يصف طريقة تنفيذ عملية متكررة، ولا يملك سلطة دور.
4. **لا صلاحية جديدة:** نطاقات الكتابة تُنقل كـ**نية حدّ** وتُراجَع بشريًا؛ لا تحويل 1:1 لصلاحيات OpenCode.
5. **لا وكيل جديد:** المهارات لا تنشئ وكلاء؛ تستدعي وكلاء موجودين.

---

## 2. جدول الوكلاء ← Subagents (25 صفًا)

| # | الوكيل | Subagent (TARGET) | كتابة؟ | المهارات المرتبطة | ملاحظة |
|---:|---|---|---|---|---|
| 1 | `research-agent` | `research` | نعم | `/analyze-competitor` | جمع مسنَد فقط |
| 2 | `strategy-agent` | `strategy` | نعم | `/develop-video-idea` | لا سكريبت |
| 3 | `long-form-agent` | `long-form` | نعم | `/develop-video-idea` · `/build-long-form-package` | لا سكريبت نهائي |
| 4 | `script-agent` | `script` | نعم | `/develop-video-idea` · `/review-script` | عربية أصلًا |
| 5 | `shorts-agent` | `shorts` | نعم | `/create-shorts` | بعد GATE B فقط |
| 6 | `visual-agent` | `visual` | نعم | `/build-long-form-package` | لا يولّد صورًا بنفسه |
| 7 | `publishing-agent` | `publishing` | نعم | `/prepare-social-distribution` | لا ينشر فعليًا |
| 8 | `analytics-agent` | `analytics` | نعم | — | لا يعدّل الاستراتيجية |
| 9 | `qa-agent` | `qa` | **قراءة فقط** | `/review-script` | تقريره ليس اعتمادًا |
| 10 | `sys-maintenance-agent` | `sys-maintenance` | نعم | — | بعد الاعتماد لا قبله |
| 11 | `sys-version-agent` | `sys-version` | **قراءة فقط** | — | جرد وفحص |
| 12 | `content-agent` | `content` (انتقالي) | نعم | — | بموافقة صريحة فقط |
| 13 | `titles-hooks-agent` | `titles-hooks` | نعم | `/build-long-form-package` | يكمل publishing |
| 14 | `ai-handoff-agent` | `ai-handoff` | نعم (نطاق ضيق) | `/build-long-form-package` | **بعد GATE A فقط** |
| 15 | `image-review-agent` | `image-review` | **قراءة فقط** | `/build-long-form-package` | بنموذج ذي إدخال صور متحقق فقط |
| 16 | `orchestrator` | `orchestrator` (primary) | نعم (إدارة) | كل المهارات (تنسيق) | الوحيد الذي يستدعي Subagents |
| 17 | `content-review-agent` | `content-review` | **قراءة فقط** | `/review-script` | قبل GATE A |
| 18 | `packaging-review-agent` | `packaging-review` | **قراءة فقط** | `/build-long-form-package` | يكشف الوعد المضلل |
| 19 | `ai-handoff-review-agent` | `ai-handoff-review` | **قراءة فقط** | `/build-long-form-package` | بعد GATE A وقبل ChatGPT |
| 20 | `voice-production-agent` | `voice-production` | نعم | `/build-long-form-package` | لا يدّعي توليد صوت |
| 21 | `audio-review-agent` | `audio-review` | **قراءة فقط** | — | بملف صوتي فعلي فقط |
| 22 | `video-editing-agent` | `video-editing` | نعم | — | DaVinci · لا يدّعي مونتاجًا |
| 23 | `video-review-agent` | `video-review` | **قراءة فقط** | — | بملف فيديو نهائي فقط |
| 24 | `community-management-agent` | `community-management` | نعم (ملف واحد) | `/prepare-social-distribution` | مسودات فقط · لا نشر |
| 25 | `content-library-agent` | `content-library` | نعم | `/audit-content-network` | لا حذف/نقل |

**تحقق العدّ:** 25 صفًا = 25 وكيلًا. 8 قراءة فقط = `qa` · `sys-version` · `image-review` · `content-review` · `packaging-review` · `ai-handoff-review` · `audio-review` · `video-review`.

---

## 3. المهارات الثماني المقترحة

| # | المهارة | الغرض | الوكلاء المستدعَون | المدخل | المخرج | حارس |
|---:|---|---|---|---|---|---|
| 1 | `/analyze-video` | تحليل فيديو منافس (خطاف/جدل/سرد/إقناع/بصري) | `research` → `content-review` | رابط + Transcript + لقطات + تعليقات | تقرير تحليل مسنَد | لا حكم بدون مصدر · لا نسخ حرفي |
| 2 | `/analyze-competitor` | دراسة قناة/منافس | `research` | روابط + بيانات | بطاقة منافس بلقطات | تمييز حقيقي/غير متاح |
| 3 | `/develop-video-idea` | تطوير فكرة → زاوية/جمهور/جدوى | `strategy` → `script` | فكرة أو مشكلة مشاهدة | موجز فكرة + زاوية | لا تعميم من فيديو واحد |
| 4 | `/build-long-form-package` | بناء حزمة الطويل (بعد GATE A): بحث/سكريبت/5 عناوين/3 اتجاهات مصغرة/3 شورتات | `long-form` · `script` · `titles-hooks` · `visual` · `ai-handoff` → المراجعون | سكريبت معتمد | حزمة 7 مستندات + تغليف | **لا قبل GATE A** · لا تغيير السكريبت/الادعاءات |
| 5 | `/create-shorts` | اشتقاق 3 شورتات بوظائفها | `shorts` | محتوى طويل معتمد | 3 سكريبتات شورت | **لا قبل GATE B** · وظائف 01/02/03 محفوظة |
| 6 | `/prepare-social-distribution` | حزم 6 منصات + منشورات مجتمع | `publishing` + `community-management` | فيديو معتمد + حزمته | منشورات 6 منصات + مسودات مجتمع | لا نشر فعلي · لا رابط مخترع |
| 7 | `/review-script` | مراجعة سكريبت/محتوى | `content-review` + `qa` (قراءة فقط) | سكريبت | `PASS/FAIL/NOT_VERIFIED` | لا تعديل · لا اعتماد |
| 8 | `/audit-content-network` | تدقيق شبكة المحتوى والعضوية | `content-library` (+ `sys-version`) | السجلات | تقرير تدقيق | لا حذف · لا نسخ مجلدات |

**قواعد المهارات:**
- SK-1 المهارة **إجراء**؛ لا تمنح صلاحية دور.
- SK-2 المهارة التي تستدعي مراجعًا تحترم كونه **قراءة فقط**.
- SK-3 المهارات لا تُنشئ ملفات معتمدة؛ المخرج يمر بالبوابات كالمعتاد.
- SK-4 أي Skill يمسّ `V001` أو `03-الإنتاج` ممنوع.

---

## 4. ما لا يفعله هذا الـMapping

- لا ينشئ `CLAUDE.md` ولا `.claude/agents` ولا `.claude/skills`.
- لا يحوّل صلاحيات OpenCode 1:1.
- لا يعتمد وكيلًا تشغيليًا (يلزم `DEC-033` — عينات حقيقية).
- لا يغيّر توزيع النماذج ولا حدود الخطوات.
- لا يمسّ `V001` ولا `03-الإنتاج` ولا البوابات.

## فحص ذاتي

**أُنتج:** جدول 25 صفًا (وكيل ← Subagent) + 8 مهارات بمدخل/مخرج/حارس + قواعد.
**تحقَّق:** الأسماء والنطاقات من `02-BASELINE` و`DEC-037`؛ 8 قراءة فقط مطابقة للمصفوفة.
**لم يُتحقَّق:** دلالات Subagents/Skills الفعلية في Claude Code (`UNVERIFIED` عبر Gate-0).
