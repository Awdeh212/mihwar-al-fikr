# النقل الفعلي للوكلاء المستبعدين — تقرير عائق

> **مُستبدَل بالمهمة `MIHWAR-CORE-EMPLOYEES-ONLY-001`.** هذا التقرير يخص محاولة النقل
> السابقة إلى `skill-migration-001/retired-agents/`. الحالة النهائية في
> `00-الحوكمة-والموارد-البشرية-ونظام-التشغيل/تقارير-الأداء-والمراجعات/CORE-EMPLOYEES-ONLY-001.md`.

**الرمز:** PHYSICAL-AGENT-ARCHIVE-MOVE-001
**التاريخ:** 2026-12-08
**الحالة:** **متوقف — الأداة المطلوبة غير متاحة**

---

## 1. الخلاصة

لم يُنفَّذ النقل الفعلي. السبب **ليس** خطأ في Windows ولا في الصورة، بل أن **أداة النقل الأصلية (`patch` / `Move to`) غير موجودة في كتالوج الأدوات المتاح لهذه الجلسة**، وأن البدائل ممنوعة صراحةً في المهمة:

| المسار | الحالة |
|---|---|
| أداة `patch` بنقل ملفات | ❌ غير موجودة في الكتالوج |
| أداة `move` للملفات | ❌ غير موجودة (الموجود `session.move` فقط) |
| أداة `delete` للملفات | ❌ غير موجودة |
| `shell` + `Move-Item` | ⛔ محجوب بسياسة `shell:*` |
| `filesystem` MCP | ⛔ الخادم معطّل عبر `mcp.use` |
| نسخ ثم حذف | ⛔ ممنوع نصًّا في المهمة |

لذلك توقفت بدل تنفيذ بديل مخالف للتعليمات.

## 2. ما تحققت منه فعليًا

- `.opencode/agents/` يحتوي **25** ملفًا، من بينها الملفات التسعة المعتمدة الستة عشر المستهدفة.
- وجهة الأرشيف `99-الأرشيف/skill-migration-001/retired-agents/` **غير موجودة بعد**، فلا تعارض مسارات.
- `99-الأرشيف/skill-migration-001/` يحتوي حاليًا `pre-change-backup/` فقط.
- الملفات التسعة المعتمدة موجودة كلها: `orchestrator` · `strategy-agent` · `research-agent` · `script-agent` · `visual-agent` · `qa-agent` · `ai-handoff-agent` · `ai-handoff-review-agent` · `sys-maintenance-agent`.
- 25 ملفًا في الأرشيف المتحقق `agent-skill-migration-001/original-agents/` — سليمة.

## 3. الحالة الوظيفية الراهنة

الوكلاء الستة عشر **غير نشطين فعليًا** عبر `agents.<id>.disabled = true` في `opencode.json`، لكن **ملفاتهم ما زالت على القرص**، وهذا هو سبب ظهور 25 ملفًا في المستكشف.

الفرق بين الحالتين:

| الحالة | النشاط | الملفات في `.opencode/agents` |
|---|---|---|
| الحالية | معطَّل | 25 |
| المطلوبة | معطَّل | 9 |

## 4. ما يلزم لإتمام النقل

أمر واحد يُنفَّذ **خارج OpenCode**، لا يغيّر أي سياسة أمنية، ولا يحذف شيئًا:

```powershell
$root = "C:\Users\ALlahabi\OneDrive\Desktop\mihwar-al-fikr"
$src  = Join-Path $root ".opencode\agents"
$dest = Join-Path $root "09-الأرشيف-والمحفوظات-السابقة\00-أرشيف-الشركة\skill-migration-001\retired-agents"
New-Item -ItemType Directory -Force -Path $dest | Out-Null
$names = @(
 "analytics-agent.md","audio-review-agent.md","community-management-agent.md",
 "content-agent.md","content-library-agent.md","content-review-agent.md",
 "image-review-agent.md","long-form-agent.md","packaging-review-agent.md",
 "publishing-agent.md","shorts-agent.md","sys-version-agent.md",
 "video-editing-agent.md","video-review-agent.md","voice-production-agent.md",
 "titles-hooks-agent.md"
)
foreach ($n in $names) {
  Move-Item -LiteralPath (Join-Path $src $n) -Destination (Join-Path $dest $n)
}
"active=$((Get-ChildItem $src -Filter *.md).Count) archived=$((Get-ChildItem $dest -Filter *.md).Count)"
```

**الخرج المتوقع:** `active=9 archived=16`.

## 5. ما لم يتغيّر

- لم يُنقل ولم يُحذف ولم يُكتب أي ملف وكيل.
- لم يُعدَّل `opencode.json`، و`disabled=true` باقية للستة عشر.
- لم تُلمس المهارات الـ19 ولا سجل الموظفين ولا الملفات الوظيفية.
- لم تُلمس السياسات الأمنية ولا أي ملف إنتاج أو V001 أو سجلات العضوية الـ96.

## 6. الحالة

**BLOCKED — TOOL_UNAVAILABLE.** لا يمكن إتمام النقل من داخل OpenCode بهذه الصلاحيات. بعد تشغيل الأمر أعلاه أتحقق من المجلدين وأكمل التقرير النهائي.
