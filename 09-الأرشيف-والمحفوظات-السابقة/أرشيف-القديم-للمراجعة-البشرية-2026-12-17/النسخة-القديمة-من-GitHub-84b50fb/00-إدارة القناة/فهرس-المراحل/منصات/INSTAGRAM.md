# بطاقة منصة — Instagram

> **المنصة:** `INSTAGRAM` · **البطاقة:** `STAGE-PLATFORM-INSTAGRAM` · `v0.1` · `PROTOTYPE`
> **القالب المرجعي الحاكم:** `إدارة-المحتوى/03-التوزيع/PLATFORM-TEMPLATES/INSTAGRAM.md`
> **العودة:** [`../03-النشر.md`](../03-النشر.md)

---

## 1. متى تُفتح

- طلب نشر Reel أو Story على Instagram، أو تجهيز وصفه واستراتيجية رابطه.
- تُفتح **بعد** بطاقة النشر فقط، ومعها اعتماد `G5` صريح.

## 2. ما يُقرأ بالترتيب

1. `إدارة-المحتوى/03-التوزيع/PUBLICATION-AND-DISTRIBUTION-RULES.md`
2. `إدارة-المحتوى/03-التوزيع/PLATFORM-TEMPLATES/INSTAGRAM.md`
3. `إدارة-المحتوى/03-التوزيع/PLATFORM-PUBLICATION-REGISTER.csv`

## 3. ما يُنشر / ما لا يُنشر

- **يُنشر:** Reel · Story مساندة.
- **لا يُنشر:** فيديو طويل كامل · نص طويل كوصف.

## 4. الحقول الحرجة (التفصيل في القالب)

- `post_type` = `REEL` أو `STORY`
- `caption` مستقل قصير · `cover_ref` ✅ للـReel · `story_support` ⬜
- `cta` ✅ · `link_strategy` ✅ أين يوجد الرابط فعلًا · `external_post_url` بعد النشر

## 5. الفحوص الحرجة

- Reel وStory صفان مختلفان إن نُشرا معًا.
- الرابط ليس متاحًا دائمًا في الوصف — يُسجَّل الواقع لا الافتراض.
- Story منتهية ≠ محذوفة — الحالة تُسجَّل كما هي.
- حدود المنصة `PLATFORM_CONSTRAINT_UNVERIFIED`.

## 6. المخرج

صف/صفوف في `PLATFORM-PUBLICATION-REGISTER.csv` بعد النشر الفعلي فقط. **لا رابط ولا معرّف ولا رقم أداء قبل التحقق**؛ `NOT_PROVIDED` أو فراغ، وما لم يُفحص حيًّا `NOT_LIVE_VERIFIED`.
