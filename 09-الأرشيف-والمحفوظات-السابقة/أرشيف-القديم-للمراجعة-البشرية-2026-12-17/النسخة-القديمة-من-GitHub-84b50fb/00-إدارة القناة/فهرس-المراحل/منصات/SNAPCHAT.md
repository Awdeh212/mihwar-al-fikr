# بطاقة منصة — Snapchat

> **المنصة:** `SNAPCHAT` · **البطاقة:** `STAGE-PLATFORM-SNAPCHAT` · `v0.1` · `PROTOTYPE`
> **القالب المرجعي الحاكم:** `إدارة-المحتوى/03-التوزيع/PLATFORM-TEMPLATES/SNAPCHAT.md`
> **العودة:** [`../03-النشر.md`](../03-النشر.md)

---

## 1. متى تُفتح

- طلب نشر Spotlight أو Story على Snapchat، أو تسجيل غياب رابط دائم.
- تُفتح **بعد** بطاقة النشر فقط، ومعها اعتماد `G5` صريح.

## 2. ما يُقرأ بالترتيب

1. `إدارة-المحتوى/03-التوزيع/PUBLICATION-AND-DISTRIBUTION-RULES.md`
2. `إدارة-المحتوى/03-التوزيع/PLATFORM-TEMPLATES/SNAPCHAT.md`
3. `إدارة-المحتوى/03-التوزيع/PLATFORM-PUBLICATION-REGISTER.csv`

## 3. ما يُنشر / ما لا يُنشر

- **يُنشر:** Spotlight · Story.
- **لا يُنشر:** فيديو طويل · محتوى يحتاج قراءة نصية طويلة.

## 4. الحقول الحرجة (التفصيل في القالب)

- `post_type` = `SPOTLIGHT` أو `STORY`
- `caption` قصير · `media_path` أصل عمودي
- `external_post_url` و`external_post_id` ⬜ — الفراغ مقبول
- `notes` ✅ إن كانت المنصة لا تعطي رابطًا دائمًا يُكتب ذلك صراحةً

## 5. الفحوص الحرجة

- Spotlight عام · Story مؤقت — لا يُخلط النوعان.
- غياب الرابط بعد الانتهاء لا يُعدّ فشلًا — `NOT_PROVIDED` مع سبب.
- لا ادعاء نشر دائم على منصة مؤقتة.
- حدود المنصة `PLATFORM_CONSTRAINT_UNVERIFIED`.

## 6. المخرج

صف في `PLATFORM-PUBLICATION-REGISTER.csv` بعد النشر الفعلي فقط. **لا رابط ولا معرّف ولا رقم أداء قبل التحقق**؛ `NOT_PROVIDED` أو فراغ، وما لم يُفحص حيًّا `NOT_LIVE_VERIFIED`.
