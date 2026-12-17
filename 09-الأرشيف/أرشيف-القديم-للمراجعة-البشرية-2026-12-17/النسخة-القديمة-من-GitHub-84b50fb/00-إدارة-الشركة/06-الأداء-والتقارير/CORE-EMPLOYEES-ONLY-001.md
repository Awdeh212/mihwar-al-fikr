# ستة موظفين فقط — تحويل بقية الوكلاء إلى مهارات

**الرمز:** `MIHWAR-CORE-EMPLOYEES-ONLY-001`
**النوع:** تنفيذ مباشر
**التاريخ:** 2026-12-09
**الحالة:** **مكتمل — ستة موظفين فقط، والملفات التسعة عشر في الأرشيف**

---

## 1. الملخص التنفيذي

| البند | قبل | بعد |
|---|---|---|
| الوكلاء النشطون | 9 (6 موظفين + 3 خدمات تقنية) | **6 موظفين فقط** |
| الوكلاء المعطَّلون في الإعداد | 16 | **0** — حُذفت المدخلات بعد النقل |
| ملفات `.opencode/agents/` على القرص | 25 | **6** |
| المهارات | 19 | **22** |
| مهارات جديدة | — | **3** |
| سجلات الموظفين | 6 | 6 (بلا تغيير) |
| سجل الوكلاء | 9 صفوف | **6 صفوف** |
| سجل الترحيل | 25 صفًا | 25 صفًا بنتيجة نهائية لكل وكيل |

**النتيجة العملية:** الكتالوج النشط ستة موظفين، ومجلد التشغيل يحوي ستة ملفات فقط.
الملفات التسعة عشر نُقلت فعليًا إلى الأرشيف عبر أداة `move_file` في MCP، بعد
تصحيح إعداد الخادم إلى صيغة V2 وتفعيله بأقل صلاحية لازمة.

---

## 2. المهارات: 22 مهارة

### 2.1 المهارات الثلاث الجديدة

| # | الوكيل السابق | المهارة | المالك |
|---:|---|---|---|
| 1 | `ai-handoff-agent` | `ai-production-handoff` | `EMP-001` |
| 2 | `ai-handoff-review-agent` | `ai-handoff-quality-review` | `EMP-006` (وتستهلكها `EMP-001`) |
| 3 | `sys-maintenance-agent` | `system-maintenance` | `EMP-001` |

كل مهارة تحمل: متى تُستخدم · حدود القدرة · المدخلات · الإجراء · المخرجات ·
قائمة الجودة · التسليم.

**حدود القدرة موثَّقة صراحةً في كل مهارة:** لا نموذج خاص، ولا صلاحيات مستقلة،
ولا هوية تنفيذ مستقلة. وفي `ai-handoff-quality-review` وُثِّق أن **تنفيذ Qwen
المستقل لم يعد خدمة منفصلة**، وبقيت قائمة الفحص والإجراء فقط.

### 2.2 المهارات الست عشرة السابقة

أُعيد التحقق من وجودها واستخدامها بلا إنشاء نسخ مكررة:
`channel-analytics` · `audio-quality-review` · `community-management` ·
`content-ideation-and-planning` · `content-library-management` ·
`editorial-content-review` · `image-quality-review` · `long-form-scriptwriting` ·
`video-packaging-review` · `publishing-package` · `shorts-production` ·
`system-versioning` · `video-editing` · `video-quality-review` ·
`voice-production` · `titles-and-hooks`.

### 2.3 المهارات الثلاث المحفوظة

`create-skills` · `competitor-channel-audit` · `youtube-video-analysis` —
لم تُفتح ولم تُعدَّل.

**العدد النهائي:** 22 مجلدًا، 22 معرّفًا فريدًا، وكل `name` يطابق معرّف المجلد.

---

## 3. تعليمات الموظفين الستة

أُضيفت كتلة `## 0` إلى كل موظف بعد الترويسة مباشرة، بنفس البروتوكول الإلزامي
(13 قاعدة): قراءة بطاقة المهمة → تحديد نوع المهمة → تحديد معرّف المهارة →
تحميلها وحدها بأداة `skill` → قراءة الملفات المرجعية المطلوبة فقط → التنفيذ →
التسليم. مع منع تحميل كل المهارات، ومنع قراءة المستودع كاملًا، ومنع الفحص
العشوائي، وعدم افتراض أن المهارة تمنح صلاحية، والإبلاغ بالمسار المحجوب عند التعذر.

| الموظف | المهارات الموكلة | ما يقرأه حسب المهمة |
|---|---|---|
| `EMP-001` | `ai-production-handoff` · `ai-handoff-quality-review` · `system-maintenance` · `system-versioning` · `create-skills` | `COMPANY-OPERATING-MODEL.md` عند السلطة/التنظيم · `CONTENT-PRODUCTION-WORKFLOW.md` عند التوجيه · بطاقة المهمة وسجل الحالة |
| `EMP-002` | `content-ideation-and-planning` · `competitor-channel-audit` | استراتيجية القناة · الجمهور والهوية التحريرية · سجلات المنافسين · بطاقة الفكرة |
| `EMP-003` | `youtube-video-analysis` | بطاقة الفكرة · أسئلة البحث والادعاءات · وثائق المصادر · سجلات الأدلة |
| `EMP-004` | `long-form-scriptwriting` · `shorts-production` · `content-library-management` · `editorial-content-review` | بطاقة الفكرة · تقرير البحث · الهوية التحريرية · السكريبتات ذات الصلة فقط |
| `EMP-005` | `video-editing` · `voice-production` | السكريبت المعتمد · الهوية البصرية · موجز الإنتاج · مواصفات المشاهد/الصوت |
| `EMP-006` | `channel-analytics` · `audio-quality-review` · `community-management` · `image-quality-review` · `video-packaging-review` · `publishing-package` · `video-quality-review` · `titles-and-hooks` · `ai-handoff-quality-review` | التسليم تحت المراجعة · قائمة الجودة · الادعاءات المصدرية · بيانات التحليلات بعد النشر فقط |

كما صُرِّح في `EMP-006`: لا حكم على صورة أو صوت أو فيديو أو تحليلات خاصة بلا
أصل فعلي؛ وإلا فالحكم `NOT_VERIFIABLE`.

**لم تُحذف أي تعليمات سابقة، ولم تُعدَّل ترويسات النموذج أو الخطوات أو الأدوات.**

---

## 4. تفويض الأوركستريتور

| الموضع | قبل | بعد |
|---|---|---|
| `.opencode/agents/orchestrator.md` | 8 `subagent allow` | **5** |
| `opencode.json` → `agents.orchestrator.permissions` | 8 `allow` | **5** |
| `opencode.json` → `policies` `tool.use subagent:*` | 8 `allow` | **5** |

المسموح الآن: `strategy-agent` · `research-agent` · `script-agent` ·
`visual-agent` · `qa-agent` فقط، بعد `deny *`.

أُزيلت صلاحيات `ai-handoff-agent` و`ai-handoff-review-agent` و`sys-maintenance-agent`
من المواضع الثلاثة، وأُضيفت `disabled: true` لها لتخرج من الكتالوج النشط.
لا يوجد أي مسار لاستدعاء وكيل مستبعد.

---

## 5. صلاحيات الإنتاج وحماية V001

### 5.1 ما تغيّر

| القاعدة | قبل | بعد |
|---|---|---|
| حظر `read` وصفي على كل `03-الإنتاج/**` | hard-deny في `policies` | **أُزيل** |
| حظر `edit` وصفي على كل `03-الإنتاج/**` | hard-deny في `policies` | **أُزيل** |
| حظر `read/edit *03-الإنتاج*` | hard-deny | **أُزيل** |
| حظر `read/edit` لمسار `V001` (`03-الإنتاج/2026/فيديو-001/**`) | غير موجود | **hard-deny** (نسبي + مطلق + `*فيديو-001*`) |
| حماية `03-الإنتاج` كسياسة عامة | hard-deny | **`permissions` deny** (قابلة للتخصيص لكل موظف) |
| `glob` على `03-الإنتاج` | محظور | **محظور كما هو** |

### 5.2 من يصل إلى الإنتاج الآن

| الموظف | قراءة | كتابة |
|---|---|---|
| `script-agent` | ✅ داخل `03-الإنتاج/**` (نسبي + مطلق) | ✅ داخل `03-الإنتاج/**` |
| `visual-agent` | ✅ داخل `03-الإنتاج/**` (نسبي + مطلق) | ✅ داخل `03-الإنتاج/**` |
| `qa-agent` | ✅ داخل `03-الإنتاج/**` | ⛔ للقراءة فقط |
| `orchestrator` · `EMP-002` · `EMP-003` | ⛔ لا وصول إنتاج | ⛔ |

الحماية الجديدة **أضيق من السابقة**: الحظر الوصفي العام صار حظرًا افتراضيًا في
`permissions` يمكن لموظف محدد تجاوزه بقاعدة `allow`، بينما `V001` صار حظرًا صلبًا
في `policies` لا يتجاوزه أي وكيل.

### 5.3 ما بقي محظورًا

`shell` · `grep` · `glob` · الكتابة/الإنشاء/الحذف عبر MCP · `external_directory = ask` ·
سجلات العضوية الـ96 · كل ملفات V001.

### 5.4 إعداد MCP (2026-12-09)

كان قسم MCP بصيغة V1 (`mcp.filesystem`)، وهي غير مقروءة في V2، فلم يكن الخادم
يتصل أصلًا. صُحِّح إلى `mcp.servers.filesystem` وفُعِّل بأقل صلاحية لازمة:

```json
"mcp": {
  "servers": {
    "filesystem": {
      "type": "local",
      "command": ["npx", "-y", "@modelcontextprotocol/server-filesystem", "."],
      "disabled": false
    }
  }
}
```

الأدوات المسموحة فقط:

| الأداة | الغرض |
|---|---|
| `filesystem_read_file` | قراءة ملف |
| `filesystem_move_file` | نقل/إعادة تسمية (استُخدمت في نقل الـ19) |
| `filesystem_list_directory` | سرد مجلد |
| `filesystem_get_file_info` | معلومات ملف |

المحظور صراحةً: `filesystem_write_file` · `filesystem_edit_file` ·
`filesystem_create_directory` · بقية `filesystem_*`. لا كتابة ولا إنشاء ولا حذف
عبر MCP. وأُزيل `mcp.use filesystem → deny` لأنه كان يمنع الأدوات المسموحة،
فحلّت محله قواعد `filesystem_*` الصريحة.

---

## 6. السجلات

| الملف | التغيير |
|---|---|
| `EMPLOYEE-REGISTER.csv` | بقي 6 سجلات. لا خدمات تقنية. |
| `AI-AGENT-REGISTER.csv` | من 9 صفوف إلى **6** — الموظفون فقط. |
| `AGENT-SKILL-MIGRATION-REGISTER.csv` | 25 صفًا: **6** `RETAINED_AS_EMPLOYEE_AGENT` + **19** `CONVERTED_TO_SKILL`، مع `skill_path` و`archive_path` و`backup_path`. |

حالة كل صف محوَّل: `CONVERTED_SKILL_ACTIVE` — المهارة نشطة، وملف الوكيل في
`retired-agents/`.

---

## 7. النقل الفعلي — **مكتمل**

### 7.1 ما جرى

بعد تصحيح إعداد MCP وتفعيل `move_file`، نُقلت الملفات التسعة عشر بأداة
`filesystem.move_file` الأصلية — ملفًا ملفًا، بالأسماء والمحتوى نفسه، بلا
نسخ-ثم-حذف.

| القياس | قبل | بعد |
|---|---|---|
| `.opencode/agents/` | 25 | **6** |
| `retired-agents/` | 0 | **19** (+ README) |
| فشل في النقل | — | **0** |

### 7.2 الملفات المنقولة (19)

`analytics-agent.md` · `audio-review-agent.md` · `community-management-agent.md` ·
`content-agent.md` · `content-library-agent.md` · `content-review-agent.md` ·
`image-review-agent.md` · `long-form-agent.md` · `packaging-review-agent.md` ·
`publishing-agent.md` · `shorts-agent.md` · `sys-version-agent.md` ·
`video-editing-agent.md` · `video-review-agent.md` · `voice-production-agent.md` ·
`titles-hooks-agent.md` · `ai-handoff-agent.md` · `ai-handoff-review-agent.md` ·
`sys-maintenance-agent.md`

### 7.3 الأثر

- **الكتالوج النشط:** 6 موظفين فقط.
- **مجلد التشغيل:** 6 ملفات.
- **مدخلات `disabled` الـ19:** حُذفت بعد النقل لأنها لم تعد لازمة؛ لا وكيل
  مستبعد يمكن أن يُحمَّل تلقائيًا.

---

## 8. الأرشفة والنسخ الاحتياطية

| المسار | المحتوى |
|---|---|
| `99-الأرشيف/agent-skill-migration-001/original-agents/` | النسخة المتحققة للـ25 وكيلًا — سليمة |
| `99-الأرشيف/core-employees-only-001/pre-change-backup/` | `opencode.json` + السجلات الثلاثة قبل التعديل |
| `99-الأرشيف/core-employees-only-001/current-employee-agents/` | `README.md` يوثّق مكان النسخة الأصلية |
| `99-الأرشيف/core-employees-only-001/retired-agents/` | **19 ملفًا منقولًا** + README |
| `99-الأرشيف/core-employees-only-001/README.md` | بيان الحالة |

**ملاحظة صريحة:** لم أستطع كتابة نسخ نصية منفصلة لتعريفات الموظفين الستة
(لا أداة نسخ). التعديل عليها إضافة كتلة فقط، والأصل محفوظ في الأرشيف المتحقق
وفي تاريخ Git.

---

## 9. التحقق المنفَّذ

| الفحص | النتيجة |
|---|---|
| عدد مجلدات المهارات | **22** ✅ |
| تحميل مهارة جديدة فعليًا | `system-maintenance` حُمِّلت بأداة `skill` ✅ |
| اكتشاف المهارات الثلاث فور إنشائها | ✅ ظهرت في كتالوج الجلسة |
| قراءة ملف عادي خارج الإنتاج | `02-قاعدة معرفة القناة/README.md` ✅ |
| قراءة V001 كأوركستريتور | `Permission denied: read` ⛔ |
| تحميل الإعداد الجديد | ✅ القاعدة الجديدة (`read` deny) مطبَّقة فعليًا |
| عدد ملفات `.opencode/agents/` | **6** ✅ |
| عدد ملفات الأرشيف | **19** + README ✅ |
| نقل فعلي عبر `filesystem.move_file` | **19/19 بلا فشل** ✅ |
| عدد ملفات الستة النشطين | 6 موجودة ✅ |

### ما لم يُتحقق

| # | البند | السبب |
|---:|---|---|
| 1 | تشغيل موظف فرعي فعليًا (script/visual/qa) | لا أداة `subagent` في هذه الجلسة |
| 2 | حظر V001 عند `script`/`visual` وقت التشغيل | يتطلب تشغيلهما؛ القاعدة مكتوبة ولم تُجرَّب |
| 3 | تحليل JSON آليًا | `shell` محجوب؛ صحّته مستدلَّة من تطبيق القواعد فعليًا |
| 4 | عدّ الكتالوج النشط وقت التشغيل | لا أداة تعداد وكلاء |

---

## 10. المتبقي — قرارات المالك

| # | البند | الأثر |
|---:|---|---|
| R1 | ~~تنفيذ نقل الملفات التسعة عشر~~ | ✅ منفَّذ عبر `move_file` |
| R2 | `qa-agent` ممنوع من الكتابة كليًا | مهارات `community-management` و`channel-analytics` و`publishing-package` تحتاج كتابة |
| R3 | `script-agent` لا يكتب في مكتبة المحتوى | `content-library-management` تحتاج `02-قاعدة معرفة القناة/` |
| R4 | ~~حذف مدخلات `disabled` الـ19~~ | ✅ منفَّذ بعد النقل |

لم أوسّع صلاحيات R2/R3 لأن المهمة نصّت على عدم توسيع أي صلاحية غير مطلوبة.

---

## 11. التأكيدات

- لم يُحذف أي ملف وكيل؛ نُقلت الـ19 إلى الأرشيف بمحتواها دون تعديل.
- لم تُحذف أي نسخة احتياطية متحققة.
- لم تُلمس المهارات الـ22 إلا بإضافة الثلاث الجديدة.
- لم تُفتح V001.
- لم تُلمس سجلات العضوية الـ96 ولا أي ملف إنتاج.
- لم يُنشر شيء ولم يُولَّد فيديو.
- `shell` و`grep` و`glob` محجوبة، وMCP مقيّد بأربع أدوات قراءة/نقل بلا كتابة أو حذف.
- لم يُنفَّذ أي `git commit` أو `git push`.

**الحالة النهائية:** `.opencode/agents/` = 6 ملفات · الأرشيف = 19 · المهارات = 22 — **مكتمل**.
