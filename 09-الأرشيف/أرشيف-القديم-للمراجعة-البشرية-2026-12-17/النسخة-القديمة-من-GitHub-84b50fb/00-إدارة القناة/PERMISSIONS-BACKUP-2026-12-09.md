# نسخة احتياطية — كتل `permissions` قبل P0

> **أُنشئت:** 2026-12-09 · **بأمر:** `CONTENT-SYSTEM-P0-REMEDIATION-001`.
> **الغرض:** التراجع فقط. لا تُقرأ كمرجع تشغيلي، ولا تُعدَّل بعد تطبيق P0.
> **المصدر:** الملفات الفعلية كما كانت قبل التعديل.

---

## 1. `orchestrator.md` — الأصل (الأسطر 7–16)

```yaml
permissions:
  - action: edit
    resource: "*"
    effect: deny
  - action: edit
    resource: "00-إدارة القناة/**"
    effect: allow
  - action: edit
    resource: ".opencode/agents/orchestrator.md"
    effect: allow
```

**ملاحظة:** تليها 11 قاعدة `edit` ملفية (MIHWAR-WRITE-SCOPE-002) لم تُمسّ، وتبقى فعّالة.

---

## 2. `strategy-agent.md` — الأصل (الأسطر 6–12)

```yaml
permissions:
  - action: edit
    resource: "*"
    effect: deny
  - action: edit
    resource: "محور الفكر — نظام الإنتاج/02-قاعدة معرفة القناة/03-استراتيجية المحتوى/**"
    effect: allow
```

---

## 3. `script-agent.md` — الأصل (الأسطر 6–21)

```yaml
permissions:
  - action: edit
    resource: "*"
    effect: deny
  - action: edit
    resource: "محور الفكر — نظام الإنتاج/03-الإنتاج/**"
    effect: allow
  - action: edit
    resource: "C:/Users/ALlahabi/OneDrive/Desktop/mihwar-al-fikr/محور الفكر — نظام الإنتاج/03-الإنتاج/**"
    effect: allow
  - action: read
    resource: "محور الفكر — نظام الإنتاج/03-الإنتاج/**"
    effect: allow
  - action: read
    resource: "C:/Users/ALlahabi/OneDrive/Desktop/mihwar-al-fikr/محور الفكر — نظام الإنتاج/03-الإنتاج/**"
    effect: allow
```

---

## 4. `visual-agent.md` — الأصل (الأسطر 6–21)

```yaml
permissions:
  - action: edit
    resource: "*"
    effect: deny
  - action: edit
    resource: "محور الفكر — نظام الإنتاج/03-الإنتاج/**"
    effect: allow
  - action: edit
    resource: "C:/Users/ALlahabi/OneDrive/Desktop/mihwar-al-fikr/محور الفكر — نظام الإنتاج/03-الإنتاج/**"
    effect: allow
  - action: read
    resource: "محور الفكر — نظام الإنتاج/03-الإنتاج/**"
    effect: allow
  - action: read
    resource: "C:/Users/ALlahabi/OneDrive/Desktop/mihwar-al-fikr/محور الفكر — نظام الإنتاج/03-الإنتاج/**"
    effect: allow
```

---

## 5. التراجع

> **فحص السماح (2026-12-09):** أُضيف هذا السطر بعد إزالة صلاحية تعديل الذات، لإثبات أن `00-إدارة القناة/**` ما زالت قابلة للكتابة.

أعِد الكتلة الأصلية إلى ملفها. لا تُعِد صلاحية تعديل الذات إلى `orchestrator` إلا بقرار مالك صريح.
