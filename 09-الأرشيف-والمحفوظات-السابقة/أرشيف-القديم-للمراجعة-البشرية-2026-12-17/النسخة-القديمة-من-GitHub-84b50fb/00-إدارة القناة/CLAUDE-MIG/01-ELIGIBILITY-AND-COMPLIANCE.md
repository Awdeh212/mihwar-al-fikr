# `CLAUDE-MIG-01` — Eligibility & Compliance Review (مستخدم في اليمن)

> **المهمة:** `CLAUDE-MIG-01` · **المسؤول:** `research-agent` · **تاريخ التسليم:** 2026-12-08
> **الحالة:** `DELIVERED` — أُودِع بواسطة `orchestrator` · **غير معتمد** (الاعتماد للمالك)
> **الطبيعة:** مراجعة وثائقية خارجية. **صفر تعديل ملفات · صفر تثبيت/تسجيل دخول.**
> **السجل:** [`../TASKS/CLAUDE-MIG.md`](../TASKS/CLAUDE-MIG.md) · **القرار الحاكم:** `DEC-043`

---

# تقرير `CLAUDE-MIG-01` — مراجعة الأهلية والامتثال لـ Anthropic Claude (مستخدم في اليمن)

**التاريخ:** 2026-12-08 · **النطاق:** وثائقي فقط (لا تثبيت، لا تسجيل دخول، لا تعديل ملفات) · **اللغة:** عربي + English technical terms

**Preflight (سجل القراءة):**
- **قرأت:** `CURRENT-TASK.md` غير متاح لي في هذه الجلسة (تكليف مباشر من `orchestrator` عبر رسالة)، وقرأت مصادري الأولية مباشرة: `anthropic.com/supported-countries`، `anthropic.com/legal/supported-regions`، `anthropic.com/terms`، `anthropic.com/legal/commercial-terms`، `support.claude.com`، `code.claude.com/docs`.
- **لم أقرأ:** `هوية القناة والجمهور`، `schema.md`، `سجل-التعارضات.md`، `CURRENT-TASK.md` — لأن التكليف وثائقي خارجي (Compliance)، ولا يمسّ ملفات المعرفة، ولا يعدّل شيئًا. **لا يوجد ما أُبلغ عنه كتعارض معرفي داخلي** (لكن يوجد تعارض توثيقي رسمي بين صفحتين من Anthropic — موثّق أدناه كـ C-EXT-01).

---

## 0. الحكم التنفيذي (Verdict)

**اليمن غير مدرج في «Supported Regions Policy».** الأهلية **تفشل عند Gate-0**، ومن ثمّ **لا يجوز للمشروع تثبيت أو تسجيل الدخول أو تشغيل Claude** ما دام المستخدم متواجدًا فعليًا في اليمن، بصرف النظر عن الواجهة (Desktop / Cowork / Claude Code CLI / API)، وبصرف النظر عن الوسيط السحابي (Bedrock / Vertex / Foundry / reseller).

هذا ليس رأيًا: السياسة تنص حرفيًا على أن «Any country or region not listed is unsupported» وتشمل صراحةً «Use by persons while physically located in an unsupported region».

---

## 1. سؤال البحث

هل يمكن — وفق مصادر Anthropic الرسمية وحدها، بتاريخ 2026-12-08 — لمستخدم موجود فعليًا في **اليمن** أن يستخدم Claude قانونيًا (Desktop، Cowork، Claude Code CLI، API، أو نماذج Claude عبر سحابة خارجية)؟ وما الشروط القابلة للفحص (Gate-0) التي يجب أن تتحقق قبل أي تثبيت أو تسجيل دخول؟

---

## 2. ما وجدته (مع مصدر لكل معلومة)

### 2.1 — هل اليمن في المناطق المدعومة؟ **لا.**

| البند | المحتوى |
|---|---|
| الوثيقة | **Supported Regions Policy** |
| الرابط الأساسي | `https://www.anthropic.com/supported-countries` |
| الرابط القانوني المكافئ | `https://www.anthropic.com/legal/supported-regions` (محتوى مطابق، نفس الصفحة القانونية) |
| **Effective** | **Nov 12, 2026** |
| تاريخ الوصول | 2026-12-08 |

**نصّ حرفي (مقتطف):**
> "Anthropic's products and services — including our apps (such as Claude.ai, Claude Code, and Cowork), our API and developer platform, and Claude models offered through cloud platforms and authorized resellers — are available only in the countries and regions listed below. Territories and dependencies of a listed country are also supported…"
>
> "Any country or region not listed is unsupported. This includes:
> - Use by persons while physically located in an unsupported region, including users and personnel of otherwise supported entities.
> - Use by entities incorporated or headquartered in an unsupported region and their users or personnel, regardless of whether such individuals are physically located in a supported region.
> - Use by entities that are majority-owned or controlled, directly or indirectly, by persons or entities in unsupported regions…"

**الفحص الفعلي للقائمة:**
- **«Yemen» غير موجودة** في قائمة الدول (لا في صفحة السياسة `supported-countries`، ولا في مقالة مركز المساعدة `Where can I access Claude?`).
- **دول مجاورة/إقليمية مدرجة** (تدل على أن الغياب مقصود لا سهو): Saudi Arabia، Oman، United Arab Emirates، Qatar، Kuwait، Bahrain، Jordan، Egypt، Lebanon، Iraq، Palestine، Djibouti، Somalia، Sudan، South Sudan، Ethiopia، Eritrea.
- **دول غائبة أيضًا** (للسياق فقط): Syria، Iran، Afghanistan، Russia، Belarus، Cuba، North Korea.
- **استثناء إقليمي داخل دولة مدرجة:** Ukraine «except Crimea, Donetsk, Kherson, Luhansk, and Zaporizhzhia regions» — أي أن السياسة تعمل بمستوى **sub-national** عند الحاجة، واليمن لم تُدرج بأي شكل.

**صفحة مساعدة ثانية (تؤكد الغياب):** `https://support.claude.com/en/articles/8461763-where-can-i-access-claude` — «Where can I access Claude?» — بتاريخ **March 16, 2026** — قائمة مشابهة، **اليمن غائبة**.

> **ملاحظة اتساق (C-EXT-01):** القائمتان الرسميتان **غير متطابقتين** في نحو 15 مدخلًا: صفحة السياسة (Nov 12, 2026) تضم Sudan، South Sudan، Somalia، Ethiopia، Congo (DRC)، Central African Republic، Libya — ومقالة المساعدة (Mar 16, 2026) **لا** تضمها، وتضم بدلًا منها «Mariana Islands» و«Herzegovina» (ازدواج ظاهر). **هذا تعارض توثيقي داخل مصدر واحد (Anthropic) وليس تعارضًا مع ملفاتنا.** أثره على قرارنا: **صفر** — اليمن غائبة عن **كلتا** القائمتين، فالنتيجة واحدة. لكنه يعني أن أي ادعاء عن «دول أُضيفت/أُزيلت حديثًا» يحتاج تحققًا مستقلًا.

---

### 2.2 — ما الواجهات (Surfaces) التي تغطيها السياسة؟

**السياسة تغطيها كلها بصياغة جامعة واحدة** — وليست سياسة خاصة بـ Claude.ai فقط. النص يسمّي صراحةً:

| Surface | مشمول؟ | الدليل |
|---|---|---|
| **Claude.ai (ويب)** | ✅ مشمول | «our apps (such as Claude.ai, Claude Code, and Cowork)» |
| **Claude Desktop** | ✅ مشمول | تطبيق من «our apps»؛ ولا يوجد أي نص يستثنيه |
| **Cowork** | ✅ مشمول بالاسم | «…and Cowork» |
| **Claude Code (CLI)** | ✅ مشمول بالاسم | «…Claude Code…» |
| **API / Claude Platform (Console)** | ✅ مشمول | «our API and developer platform» |
| **نماذج Claude عبر cloud platforms** | ✅ مشمول | «Claude models offered through cloud platforms» |
| **authorized resellers** | ✅ مشمول | «…and authorized resellers» |

**دليل تنفيذي مستقل (من داخل Claude Code docs):** صفحة أخطاء Claude Code الرسمية، قسم *Unable to connect to Anthropic services*، تقول للمستخدم:
> "If your network is open and the failure persists, Claude Code may not be **[available in your country](https://www.anthropic.com/supported-countries)**"

أي أن **Claude Code CLI نفسه مقيّد بسياسة الدول**، لا مجرد الموقع.

**دليل تنفيذ فعلي (Geo-blocking نشِط):** أثناء جمع البيانات اليوم، أعادت `docs.claude.com` و`platform.claude.com` صفحة حجب رسمية بعنوان **«App unavailable»**:
> "App unavailable in region — Unfortunately, Claude is only available in certain regions right now. Please contact support if you think you're getting this message in error. [View supported countries]"

هذه **ملاحظة مراقبة من بيئة البحث** (access date 2026-12-08)، وليست إثباتًا عن موقع المستخدم تحديدًا — لكنها تُظهر أن Anthropic تُطبّق الحجب على مستوى الشبكة/المنطقة على خوادم التوثيق أيضًا، لا على claude.ai وحده.

---

### 2.3 — هل تُغيّر Bedrock / Vertex / Foundry الأهلية؟ **لا.**

**السياسة تحسم المسألة نصًا:** «Claude models offered through **cloud platforms** and **authorized resellers**» مشمولة بالسياسة نفسها، وتبقى «available only in the countries and regions listed below». وشرط الاستخدام يتعلّق بـ **الشخص المتواجد فعليًا** («physically located»)، وهو شرط **شخصي/جغرافي** لا يُلغيه تغيير جهة استضافة الـ inference.

**لكن يوجد تعارض توثيقي يجب تسجيله (C-EXT-02):** في صفحة Claude Code الرسمية *Enterprise deployment overview* (`https://code.claude.com/docs/en/third-party-integrations`)، جدول مقارنة خيارات النشر يحتوي صفًّا باسم **Regions**:

| الخيار | ما يشير إليه صف «Regions» |
|---|---|
| Claude for Teams/Enterprise | Supported **countries** → `anthropic.com/supported-countries` |
| Anthropic Console | Supported **countries** → `anthropic.com/supported-countries` |
| **Amazon Bedrock** | Multiple **AWS regions** → `docs.aws.amazon.com/.../models-regions.html` |
| **Claude Platform on AWS** | Multiple **AWS regions** |
| **Google Cloud's Agent Platform (formerly Vertex AI)** | Multiple **GCP regions** → `cloud.google.com/.../locations` |
| **Microsoft Foundry** | Multiple **Azure regions** |

**تفسيري (ليس نصًا رسميًا):** صف «Regions» في هذا الجدول يتحدث عن **أين يعمل الـ inference** (infrastructure regions)، بينما الأهلية القانونية للشخص/الكيان يحكمها **Supported Regions Policy**. الجدول **لا ينص** على أن Bedrock/Vertex/Foundry تمنح أهلية لدولة غير مدرجة، ولا ينفي ذلك. لكن **صياغة السياسة أعمّ وأصرح وأحدث**، وهي **مُدرجة بالإحالة (incorporated by reference)** في الشروط التجارية D.2 والشروط الاستهلاكية §3.

**الخلاصة العملية:** لا يوجد في أي مصدر رسمي ما يقول إن استخدام نماذج Claude عبر Bedrock/Vertex/Foundry **يُجيز** لمستخدم في منطقة غير مدعومة. وبما أن السياسة تنص على أن «any country not listed is unsupported» وتشمل «cloud platforms» صراحةً → **الأهلية تبقى محكومة بسياسة Anthropic**. اعتبار السحابة «مخرجًا» هو **استنتاج غير مدعوم** ويجب رفضه.

**قيد إضافي (UNVERIFIED):** أن حساب السحابة نفسه (AWS / GCP / Azure) متاح لمقيم في اليمن هو مسألة **مستقلة** يحكمها مزوّد السحابة، ولم أتحقق منها من مصادره الرسمية في هذه الجلسة.

---

### 2.4 — شروط الاستخدام بشأن الوصول من مناطق غير مدعومة

**(أ) Consumer Terms of Service** — `https://www.anthropic.com/terms` — **Effective Oct 8, 2025** (access 2026-12-08):

- **§3 Use of our Services:**
> "You may access and use our Services only in compliance with our Terms, including our Acceptable Use Policy, **the policy governing the countries and regions Anthropic currently supports** ('**Supported Regions Policy**') … (the '**Permitted Use**')."

⇒ الاستخدام من منطقة غير مدرجة **ليس «Permitted Use»** ⇒ إخلال بالشروط. وهذا يربط الجزاء (§12 Termination: «We may suspend or terminate your access… if we believe that you have breached these Terms») بالجغرافيا مباشرةً.

- **§3** يحظر أيضًا: استخدامًا «In any manner that violates any applicable law or regulation—including… any laws about **exporting** data or software».
- **§12 Export Controls:**
> "You may not export or provide access to the Services into any **U.S. embargoed countries** or to anyone on (i) the U.S. Treasury Department's list of Specially Designated Nationals… You represent and warrant that you and anyone accessing or using the Services on your behalf… **are not located in any such country**."

⇒ هذا **شرط تعاقدي مستقل** (export/sanctions) عن سياسة المناطق. **بوابتان منفصلتان؛ السقوط في إحداهما كافٍ للمنع.**

**(ب) Commercial Terms of Service** — `https://www.anthropic.com/legal/commercial-terms` — **Effective Jun 17, 2025**:

- **D.2 Policies and Service Terms:**
> "Customer and its Users may only use the Services in compliance with these Terms, including (a) the **Usage Policy**… (b) our policy on the **countries and regions Anthropic currently supports** ('Supported Regions Policy') and (c) our Service Specific Terms, each of which is **incorporated by reference**…"
- **D.1 Compliance:** الامتثال لكل القوانين السارية على الاستخدام.
- **I.3 Suspension:** يجوز لـ Anthropic تعليق الوصول إذا رأت أن الاستخدام يخالف D.1/D.2/D.4 أو أن تقديم الخدمة **محظور قانونًا**.
- **M.8 Export and Sanctions:** «Customer may not export or provide access to the Services to persons or entities or **into countries** … where it is prohibited under U.S. or other applicable international law… and (b) to persons, entities, or countries covered by **U.S. sanctions**.»

**(ج) ما لم أجده (NOT_FOUND — غياب دليل، لا نفي):**
- لم أجد أي **نص صريح** في الوثائق أعلاه يذكر «VPN» أو «circumvention» بالاسم.
- لم أجد أي **إجراء استثناء/allowlist/waiver** رسمي لجهة في منطقة غير مدعومة.
- لم أجد أي **بند يسمح** بالوصول من منطقة غير مدرجة عبر وكيل/سحابة/موزّع.

⇒ **استنتاج (موسوم):** بما أن الشرط مربوط بـ «**physically located**» لا بـ IP وحده، فإن استخدام VPN **لا يخلق أهلية** ولا يُصلح المخالفة؛ بل قد يُضاف إلى §3 (تضليل/تحايل على أنظمة الحماية: «bypassing any of our systems or protective measures») و§12 Export Controls. **هذا استنتاج تفسيري، لا اقتباس.**

---

### 2.5 — جدول المصادر

| # | المصدر | الرابط | الحالة/التاريخ | ما يثبته | تاريخ الوصول |
|---|---|---|---|---|---|
| S1 | **Supported Regions Policy** | `https://www.anthropic.com/supported-countries` | Policy · **Effective Nov 12, 2026** | اليمن غير مدرجة؛ تشمل التطبيقات + API + cloud platforms + resellers؛ تشمل «physically located» | 2026-12-08 |
| S2 | نفس السياسة (URL قانوني) | `https://www.anthropic.com/legal/supported-regions` | نفس المحتوى | تأكيد التطابق | 2026-12-08 |
| S3 | Help Center — «Where can I access Claude?» | `https://support.claude.com/en/articles/8461763-where-can-i-access-claude` | **March 16, 2026** | قائمة ثانية؛ اليمن غائبة | 2026-12-08 |
| S4 | **Consumer Terms** | `https://www.anthropic.com/terms` | **Effective Oct 8, 2025** | §3 Permitted Use + Supported Regions Policy؛ §12 Export Controls؛ §12 Termination | 2026-12-08 |
| S5 | **Commercial Terms** | `https://www.anthropic.com/legal/commercial-terms` | **Effective Jun 17, 2025** | D.2 incorporation؛ I.3 suspension؛ M.8 export/sanctions | 2026-12-08 |
| S6 | Claude Code — Error reference | `https://code.claude.com/docs/en/errors` | Docs (live) | «Claude Code may not be available in your country» | 2026-12-08 |
| S7 | Claude Code — Enterprise deployment overview | `https://code.claude.com/docs/en/third-party-integrations` | Docs (live) | جدول Bedrock/Vertex/Foundry؛ صف Regions يشير إلى regions المزوّد (C-EXT-02) | 2026-12-08 |
| S8 | Claude Code — Overview | `https://code.claude.com/docs/en/overview` | Docs (live) | الـ surfaces (Terminal/IDE/Desktop/Web) | 2026-12-08 |
| S9 | Help Center — Bedrock collection | `https://support.claude.com/en/collections/4078537-amazon-bedrock` | Live | لا ذكر لأهلية دولية خاصة بـ Bedrock | 2026-12-08 |
| S10 | Help Center — «How do I get access to Claude in Amazon Bedrock?» | `https://support.claude.com/en/articles/7996920-how-do-i-get-access-to-claude-in-amazon-bedrock` | «Updated this week» | المسار عمليًا عبر AWS console؛ **لا نص عن الأهلية الجغرافية** | 2026-12-08 |
| S11 | Help Center — «Compare cloud providers» | `https://support.claude.com/en/articles/18466110-compare-cloud-providers` | «Updated over 3 weeks ago» | مواصفات Bedrock/Vertex/Foundry؛ **لا نص عن أهلية الدول** | 2026-12-08 |
| S12 | صفحة الحجب الرسمية «App unavailable» | `https://docs.claude.com/...` و `https://platform.claude.com/...` (أُعيدت عند طلب أي صفحة توثيق) | مُلاحَظة مباشرة | تطبيق حجب جغرافي فعلي على خوادم التوثيق | 2026-12-08 |

---

## 3. Gate-0 — الشروط التي يجب أن تكون TRUE قبل أي تثبيت/تسجيل دخول/تشغيل

**النتيجة الحالية: Gate-0 = FAIL (فشل حاسم عند G0-1 و G0-2).**

| # | الشرط (قابل للفحص) | كيف يُفحص | الحالة لليمن | المصدر |
|---|---|---|---|---|
| **G0-1** | «Yemen» مذكورة بالاسم في Supported Regions Policy **يوم القرار** | فتح S1 والبحث عن "Yemen" (Ctrl+F) — وتوثيق لقطة/تاريخ | **FAIL** (غائبة) | S1, S3 |
| **G0-2** | المستخدم **متواجد فعليًا** في بلد مدرج (وليس فقط IP) | إقرار موثّق بمكان التواجد الفعلي وقت الاستخدام | **FAIL** | S1 («physically located») |
| **G0-3** | إن استُخدم كيان قانوني: **مُسجّل/مقرّه** في بلد مدرج | السجل التجاري / وثيقة التأسيس | **FAIL** إن كان الكيان يمنيًا | S1 |
| **G0-4** | لا مالك/مسيطر (مباشر أو غير مباشر) في بلد غير مدرج | هيكل الملكية | **غير قابل للتحقق الآن** (لا هيكل ملكية معروف في هذا التقرير) | S1 |
| **G0-5** | يوجد **استثناء رسمي مكتوب** من Anthropic لهذه الحالة | البحث عن إجراء waiver/exception رسمي | **NOT_FOUND** ⇒ لا يمكن استيفاؤه بالوثائق | S1–S5 |
| **G0-6** | مسار Bedrock/Vertex/Foundry **لا يُستخدم كبديل** عن G0-1/G0-2 | مراجعة S1 (تشمل cloud platforms) | **FAIL كمخرج** — لا يُغيّر الأهلية | S1, S5 (D.2) |
| **G0-7** | لا VPN / لا proxy تحايل / لا reseller كمسار | مراجعة الاستخدام الفعلي | **ممنوع كمسار امتثال** (reseller مشمول صراحةً؛ التحايل يخالف §3) | S1, S4 §3 |
| **G0-8** | مراجعة قانونية مستقلة لـ **export controls / sanctions** (OFAC/BIS) لهذه الحالة | رأي مستشار امتثال | **UNVERIFIED** في هذا التقرير (لم أفحص OFAC) | S4 §12, S5 M.8 |
| **G0-9** | قرار **مالك موثّق** (DEC) يسمح بالمضيّ بعد G0-1..G0-8 | سجل القرارات | **غير موجود** | سياسة المشروع |
| **G0-10** | لا حجب تقني فعلي عند التشغيل | اختبار اتصال فعلي — **مؤجَّل** (التكليف يمنع install/login) | **غير مُختبر** (والأدلة تُشير إلى حجب) | S6, S12 |

**قاعدة البوابة:** G0-1 و G0-2 شروط **لازمة** لا تُعوّض. فشلهما ينهي التقييم؛ البنود 3–10 لا تُفحص إلا إذا نجحا.

---

## 4. ما لم أتأكد منه (استنتاج / فرضية / غير متحقق)

| # | البند | التصنيف |
|---|---|---|
| U1 | أن اليمن **أُزيلت** من القائمة في تاريخ معيّن (متى؟ ولماذا؟) | **UNVERIFIED** — صفحة «Version history» للسياسة لم تُفتح (`/supported-countries/version-history` أعاد 404)، و`/regional-compliance` أعاد 404 |
| U2 | الوضع القانوني لليمن تحت **OFAC / BIS** (هل هي «U.S. embargoed country»؟) | **UNVERIFIED** — لم أفحص treasury.gov / bis.gov |
| U3 | هل تمنع AWS / Google / Microsoft إنشاء حساب لمقيم في اليمن؟ | **UNVERIFIED** — يلزم فحص سياسات المزوّدين |
| U4 | هل يوجد **إجراء رسمي** لطلب استثناء (support ticket / sales) يؤدي إلى أهلية؟ | **NOT_FOUND** — لم أجد أي مسار موثّق |
| U5 | تفسير جدول «Regions» في S7 | **استنتاج** (الجدول عن infrastructure، لا عن legal eligibility) — **C-EXT-02** |
| U6 | أن VPN لا يخلق أهلية | **استنتاج تفسيري** من «physically located» (لا يوجد بند صريح بكلمة VPN) |
| U7 | هل الحجب يقع على **تنزيل** الـ CLI/Desktop أم على تسجيل الدخول فقط؟ | **UNVERIFIED** — يحتاج اختبارًا فعليًا (ممنوع في هذا التكليف) |
| U8 | تعارض القائمتين (C-EXT-01) — أيّهما المرجع الملزم؟ | **UNVERIFIED** — الأرجح سياسة S1 (أحدث + مُدرجة بالإحالة في الشروط)، لكن لا نص يحسم |

---

## 5. خلاصة عملية (5 نقاط)

1. **اليمن غير مدعومة رسميًا** وفق Supported Regions Policy (Effective **Nov 12, 2026**) — غيابها مؤكد من مصدرين رسميين، وسياق القائمة يدل على أنه غياب مقصود لا سهو.
2. **السياسة شاملة لا مجزّأة:** تغطي Claude.ai، Claude Desktop، Cowork، Claude Code، API/Platform، **ونماذج Claude عبر cloud platforms وauthorized resellers** — فلا «واجهة آمنة» داخل المنظومة.
3. **السحابة ليست مخرجًا:** لا يوجد أي نص رسمي يُجيز لمستخدم في منطقة غير مدعومة استخدام Claude عبر Bedrock/Vertex/Foundry؛ والسياسة تُدرجها صراحةً ثم تُدرج الشروط بالإحالة (Commercial D.2).
4. **المخالفة تعاقدية وقابلة للجزاء:** الاستخدام من منطقة غير مدرجة يخرج عن «Permitted Use» (Consumer §3) ⇒ تعليق/إنهاء محتمل (§12)؛ مع بوابة **export/sanctions** مستقلة (§12 / M.8).
5. **الحجب مُطبَّق فعليًا** (صفحة «App unavailable in region» + إرشاد Claude Code الرسمي) — أي أن السؤال عملي وليس نظريًا فقط، والنتيجة **FAIL قبل أي تثبيت**.

---

## 6. توصية بخطوة تالية (لا قرار نهائي — القرار للمالك)

- **اعتبار Gate-0 = FAIL** وتوثيق ذلك كقيد مشروع (blocking constraint) لا كعقبة تقنية قابلة للالتفاف.
- **إعادة فحص G0-1 دوريًا** (شهريًا) على S1 فقط، لأن السياسة قابلة للتغيير (آخر تعديل موثّق: Nov 12, 2026) — وتوثيق تاريخ كل فحص.
- **إحالة U2 (OFAC/BIS) إلى مراجعة امتثال/قانونية بشرية** إن أراد المالك مسارًا رسميًا؛ لا أستنتجها أنا.
- **عدم اعتماد أي مسار بديل** (VPN / proxy / reseller / حساب أجنبي) — ممنوع صراحةً في هذا التكليف، ومخالف لروح §3 و§12.
- **بدائل تشغيلية للمشروع** (خارج نطاق هذا التقرير، تُطرح للمالك لا تُعتمد): نموذج/مزوّد آخر متاح قانونيًا في اليمن، أو تشغيل من كيان/فريق في بلد مدرج بموافقة موثّقة — **كلاهما يحتاج تحققًا مستقلًا**.

---

## 7. Self-check

**Produced:** تقرير Markdown واحد فقط. **لم أنشئ/أعدّل أي ملف** (لا كتابة، لا `write`/`edit`، لا تعديل على CURRENT-TASK / DECISIONS / TASK-LOG / V001). لا تثبيت، لا تسجيل دخول، لا تنفيذ أوامر Claude.

**Verified against (official primary sources, access date 2026-12-08):**
1. `https://www.anthropic.com/supported-countries` — Supported Regions Policy, Effective Nov 12, 2026
2. `https://www.anthropic.com/legal/supported-regions` — same policy (legal URL)
3. `https://support.claude.com/en/articles/8461763-where-can-i-access-claude` — Mar 16, 2026
4. `https://www.anthropic.com/terms` — Consumer Terms, Effective Oct 8, 2025 (§3, §12)
5. `https://www.anthropic.com/legal/commercial-terms` — Commercial Terms, Effective Jun 17, 2025 (D.2, I.3, M.8)
6. `https://code.claude.com/docs/en/errors` — «available in your country»
7. `https://code.claude.com/docs/en/third-party-integrations` — deployments table
8. `https://code.claude.com/docs/en/overview` — surfaces
9. `https://support.claude.com/en/collections/4078537-amazon-bedrock` + `/articles/7996920-...`
10. `https://support.claude.com/en/articles/18466110-compare-cloud-providers`
11. `https://docs.claude.com/…` / `https://platform.claude.com/…` — «App unavailable in region» page (observed)

**Not verified (explicit):**
- سياسة **Version history** للمناطق (`/supported-countries/version-history` → 404) — متى/لماذا تغيّرت القائمة.
- `https://www.anthropic.com/regional-compliance` → 404 (من رابط الفوتر).
- الوضع القانوني **OFAC/BIS** لليمن (**UNVERIFIED**).
- أهلية حسابات **AWS / GCP / Azure** لمقيم في اليمن (**UNVERIFIED**).
- وجود **إجراء استثناء رسمي** (**NOT_FOUND**، لا نفي قاطع).
- وجود **بند VPN صريح** (**NOT_FOUND**).
- سلوك الحجب على **التنزيل** مقابل **تسجيل الدخول** (**UNVERIFIED**، لم يُختبر).
- C-EXT-01 (تعارض القائمتين) وC-EXT-02 (صف Regions) — مُسجَّلان كتعارضين توثيقيين، غير محسومين رسميًا.
