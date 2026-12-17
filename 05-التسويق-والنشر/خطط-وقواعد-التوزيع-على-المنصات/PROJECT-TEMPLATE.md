# قالب المشروع الجديد — التخطيط والمعيار



> **المرجع:** `DISTRIBUTION-ARCHITECTURE.md §4` · `00-معمارية-المحتوى-والقواعد/03-المجلدات-والتوسع.md`
> **الحالة:** `TEMPLATE_NOT_APPLIED` · **النطاق:** المشاريع الجديدة فقط
> **`V001` ليس قالبًا** — ولا يُستخدم مرجعًا بنيويًا قبل معالجة دروسه.

---

## 1. الشجرة

```text
PROJECT-ID/
  00-PROJECT-MANIFEST.yaml
  01-RESEARCH/
  02-SCRIPT/
  03-LONG-FORM/
    01-VOICE/
    02-VISUALS/
    03-EDITING/
    04-THUMBNAIL/
    05-EXPORT/
  04-SHORTS/
    SHORT-01/
    SHORT-02/
    SHORT-03/
  05-AI-SUMMARY/
  06-PUBLISHING/
  07-ANALYTICS/
  08-DISTRIBUTION-AND-COMMUNITY/
    00-CAMPAIGN-MANIFEST.yaml
    01-LONG-FORM/
    02-SHORT-01/
    03-SHORT-02/
    04-SHORT-03/
    05-YOUTUBE-COMMUNITY/
    06-COMMENT-MANAGEMENT/
    07-CROSS-PLATFORM-REPORT/
  09-APPROVALS/
```

---

## 2. الفرق عن التصميم السابق

| البند | `03-المجلدات-والتوسع.md` | هذا القالب |
|---|---|---|
| `08` | `08-APPROVALS/` | `08-DISTRIBUTION-AND-COMMUNITY/` |
| `09` | — | `09-APPROVALS/` |
| الباقي | كما هو | كما هو |

**لا يتغيّر أي التزام إنتاجي.** راجع جدول المطابقة الكامل في `DISTRIBUTION-ARCHITECTURE.md §4.1`.

---

## 3. قاعدة بيئة المونتاج — ملزمة

| المشروع | البيئة | المرجع |
|---|---|---|
| **كل مشروع جديد** | **`DaVinci Resolve`** | `DEC-024` · `DEC-042` |
| `V001` | `CapCut` — **استثناء تاريخي** | `DEC-042 §3` |

**ممنوع:** كتابة تعليمات `CapCut` في أي مشروع جديد · أو استخدام `V001` قالبًا قبل معالجة دروس مراجعته.

---

## 4. قواعد الإنشاء

1. **لا مجلد بلا مالك ومخرج** — لا شجرة فارغة مقدمًا.
2. **لا إنشاء 1000 مجلد** قبل وجود 1000 مشروع.
3. **`PROJECT-ID`** يبقى `NEEDS_CONFIRMATION` حتى اعتماد صيغته.
4. **لكل مخرج مالك واحد** — لا وكيلان على ملف.
5. **`09-APPROVALS` مصدر حقيقة الاعتماد** — لا نسخة موازية.
6. **`08-DISTRIBUTION-AND-COMMUNITY` لا يُنشأ قبل `GATE B`** — لا حزمة توزيع لمحتوى غير مكتمل.

---

## 5. قائمة الإطلاق (عند إنشاء أول مشروع فعلي)

- [ ] `PROJECT-ID` معتمد
- [ ] `00-PROJECT-MANIFEST.yaml` مكتوب بمالكين ومخرجات
- [ ] فريق المراحل معيَّن
- [ ] `DaVinci` مثبتة ومعلنة بيئة العمل
- [ ] حزمة AI وفق سبعة مستندات معتمدة (لا 4 ملفات)
- [ ] `08-DISTRIBUTION-AND-COMMUNITY` يُنشأ عند `GATE B` فقط