# بطاقة منصة — Facebook

> **المنصة:** `FACEBOOK` · **البطاقة:** `STAGE-PLATFORM-FACEBOOK` · `v0.1` · `PROTOTYPE`
> **القالب المرجعي الحاكم:** `إدارة-المحتوى/03-التوزيع/PLATFORM-TEMPLATES/FACEBOOK.md`
> **العودة:** [`../03-النشر.md`](../03-النشر.md)

---

## 1. متى تُفتح

- طلب نشر فيديو أصلي أو Reel على Facebook، أو تجهيز نصه ودعوته.
- تُفتح **بعد** بطاقة النشر فقط، ومعها اعتماد `G5` صريح.

## 2. ما يُقرأ بالترتيب

1. `إدارة-المحتوى/03-التوزيع/PUBLICATION-AND-DISTRIBUTION-RULES.md`
2. `إدارة-المحتوى/03-التوزيع/PLATFORM-TEMPLATES/FACEBOOK.md`
3. `إدارة-المحتوى/03-التوزيع/PLATFORM-PUBLICATION-REGISTER.csv`

## 3. ما يُنشر / ما لا يُنشر

- **يُنشر:** فيديو أصلي · Reel.
- **لا يُنشر:** نص منسوخ حرفيًا من YouTube · منشور رابط بلا قيمة مضافة.

## 4. الحقول الحرجة (التفصيل في القالب)

- `post_type` = `VIDEO_POST` أو `REEL` — لا خلط
- `caption` نص مستقل أول سطرين يحملان المعنى · `cta` دعوة واحدة واضحة
- `media_path` الأصل المرفوع نفسه · `link_strategy` ⬜ قرار مكتوب
- `external_post_url` · `external_post_id` بعد النشر فقط

## 5. الفحوص الحرجة

- الرفع الأصلي ≠ منشور الرابط — نوعان مختلفان في السجل.
- لا إعادة استخدام نص YouTube — يُكتب نص لجمهور Facebook.
- Reel لا يحمل رابطًا داخل الفيديو — التوجيه في النص.
- حدود المنصة `PLATFORM_CONSTRAINT_UNVERIFIED`.

## 6. المخرج

صف في `PLATFORM-PUBLICATION-REGISTER.csv` بعد النشر الفعلي فقط. **لا رابط ولا معرّف ولا رقم أداء قبل التحقق**؛ `NOT_PROVIDED` أو فراغ، وما لم يُفحص حيًّا `NOT_LIVE_VERIFIED`.
