# SYSTEM STRUCTURE REPORT — محور الفكر (Mihwar Al Fikr)

> **Type:** structural inspection report (read-only task)
> **Date:** 2026-12-06
> **Prepared for:** ChatGPT review · **Owner:** محمد / زكريا
> **Scope:** the whole workspace `C:\Users\ALlahabi\OneDrive\Desktop\mihwar-al-fikr`
> **Side effect:** this file is the only file created. Nothing else was created, moved, renamed, edited or deleted.

**Confidence labels used:** `VERIFIED` (seen on disk) · `PARTIALLY VERIFIED` (inferred from file names/sizes, or from a document not fully parsed) · `UNKNOWN` (cannot be verified with available tools).
**This report does not approve anything.** DRAFT documents are reported as DRAFT.

---

## A. Executive Summary

1. **The project already implements the concept described in the task.** Each long-form video is an independent project folder, and its three Shorts live *inside* that project in `09-الشورتات/`, not in a global shorts library. This is documented and approved (`DEC-020`), not merely proposed. `VERIFIED`
2. **There is exactly one real video project on disk: V001** — «لماذا تسمح للآخرين بسرقة راحتك النفسية؟» — at stage **06 (voice generation)**, blocked on voice approval. `VERIFIED`
3. **`فيديو-002` is declared in two READMEs but does not exist as a folder.** This is the most misleading structural fact for anyone reading the docs. `VERIFIED`
4. **Project folder names are IDs (`فيديو-001`), not Arabic titles.** The approved title lives only inside `بطاقة-الفيديو.md`. Title-based project names are therefore a *change*, not a description of current state. `VERIFIED`
5. **There is no playlist layer in the filesystem at all.** Playlists exist only as prose rules; the only named playlist is «بودكاست محور الفكر», still to be created in YouTube Studio. `VERIFIED`
6. **There is no `AGENT.md`, no `AGENTS.md`, and no `CURRENT_VIDEO.md`.** The equivalents are `.opencode/agents/*.md` (14 agents) and `00-إدارة القناة/CURRENT-TASK.md`. `VERIFIED`
7. **There is no DaVinci Resolve anywhere.** Editing is CapCut by decision (`D-008`, `K-014`). The only DaVinci string in the repo is an incidental line inside the raw source transcript. `VERIFIED`
8. **The asset layer is empty.** 0 images, 0 audio files, 0 editing projects, 0 produced thumbnails; 82 `.gitkeep` placeholders system-wide. `VERIFIED`
9. **Template and real project have diverged** (V001 has `10-حزمة-AI/`, which the template lacks; short sub-folder names differ by hyphen vs space). `VERIFIED`
10. **Two large competitor source files (7.85 MB + 1.91 MB) appear twice** — at the workspace root and inside the knowledge base — with identical sizes but different display names. `PARTIALLY VERIFIED` (bytes not hashed).

**One-line verdict:** the *project model* is already correct and scalable; what is missing is an **index layer** (projects, playlists, assets are registered nowhere machine-readable), plus **truth alignment** between the READMEs and the disk.

---

## B. Actual Folder Tree

Real names and real paths. `.git` internals excluded.

```text
C:\Users\ALlahabi\OneDrive\Desktop\mihwar-al-fikr\
├── .git/
├── .gitignore                                   (484 B)
├── opencode.json                                (235 B — $schema + filesystem MCP only)
├── README.md                                    (1.86 KB — workspace entry point)
├── تحديث جديد  على المحتوى.md                    (78.50 KB — raw research dump, unclassified)
├── هذا الملف يحتوي على  6 من الفديوهات الراجه لقناة خطوة نجاح.docx   (7.85 MB)
├── هذا الملف يحتوي على  6 من الفديوهات الراجه لقناة خطوة نجاح.pdf    (1.91 MB)
├── .opencode/
│   └── agents/                                   (14 files · 591.55 KB)
├── 00-إدارة القناة/                              (15 files · 203.46 KB)
│   ├── CURRENT-TASK.md            (53.28 KB)
│   ├── DECISIONS.md               (18.52 KB)
│   ├── TASK-LOG.md                (9.14 KB)
│   ├── TEAM-WORKFLOW.md           (22.71 KB)
│   ├── خريطة-الربط-التشغيلي.md    (13.20 KB)
│   ├── سجل-التعارضات.md           (1.98 KB)
│   ├── README.md · MIHWAR-KNOWLEDGE-SYNC_v0.1_DESIGN.md
│   ├── TASK-017 / 023 / 025 / 027 / 028 / 029 reports
│   └── دفع-التغييرات.bat
└── محور الفكر — نظام الإنتاج/
    ├── README.md                                 (6.59 KB)
    ├── .gitignore                                (242 B)
    ├── 00-إدارة النظام/
    │   ├── README.md · خطة-العمل.md (12.53 KB)
    │   ├── خارطة الطريق/خارطة-الطريق.md (6.05 KB)
    │   ├── دليل النظام الرئيسي/ { دليل النظام الرئيسي.md (21.84 KB) · نظام تسمية الملفات.md (4.83 KB) }
    │   ├── سجل الإصدارات/سجل الإصدارات.md (4.96 KB)
    │   ├── سجل القرارات/سجل القرارات.md (14.82 KB — D-001…D-031)
    │   └── مصدر النظام الأصلي/ (8 files · ~534 KB + 3.85 MB PDF)
    ├── 01-المكتبة التشغيلية/
    │   └── README.md                             (3.53 KB — tombstone + migration map; library emptied 2026-12-06)
    ├── 02-قاعدة معرفة القناة/
    │   ├── README.md (4.70 KB)
    │   ├── هوية القناة والجمهور/هوية القناة والجمهور.md (8.77 KB)
    │   ├── الهوية البصرية/دليل الهوية البصرية.md (6.73 KB)
    │   ├── الهوية الصوتية/دليل الهوية الصوتية.md (5.71 KB)
    │   ├── القرارات المعتمدة/القرارات المعتمدة.md (7.77 KB — K-001…K-012)
    │   ├── الفيديوهات المنشورة/سجل الفيديوهات المنشورة.md (1.77 KB — 0 published)
    │   ├── سجل الأداء والتعلم/سجل الأداء والتعلم.md (4.64 KB)
    │   ├── 03-استراتيجية المحتوى/
    │   │   ├── README.md (5.00 KB) · جدول-مطابقة-مراحل-الإنتاج.md (3.51 KB)
    │   │   ├── 02-تصنيفات-الفيديوهات/  (7 files: 01-الطويل-القصصي … 07-المقاطع-الخارجية)
    │   │   ├── 03-مواصفات الإنتاج/README.md (2.15 KB — outline only, no body)
    │   │   └── نظام توزيع الفيديوهات الطويلة والشورتات/ (5 files: 01…05-استراتيجية)
    │   └── نماذج المنافسين الناجحة/
    │       ├── schema.md (23.63 KB) · نماذج المنافسين.md · طريقة-توثيق-دراسات-المنافسين.md
    │       ├── تحليل-قناة-خطوة-نجاح.md (11.17 KB)
    │       ├── خطوة-نجاح/ { C-001-V01/ (5 files) · COMP-STEP-001/ (md+docx+pdf) · README.md }
    │       └── محتوى من قناة  خطوة نجاح.docx (7.85 MB) + .pdf (1.91 MB)
    ├── 03-الإنتاج/
    │   ├── README.md (5.04 KB — stage table + 10 dead library links)
    │   ├── 2026/
    │   │   ├── README.md (1.79 KB — project table; lists فيديو-002)
    │   │   ├── 00-قالب-فيديو-جديد/            (54 files · 33 .gitkeep · template)
    │   │   ├── فيديو-001/                     (121 files · 106 real · THE ONLY REAL PROJECT)
    │   │   │   ├── 00-بيانات المشروع/ (3)      01-تحليل المنافسين/ (11, incl. 6 jpg)
    │   │   │   ├── 02-الفكرة والتغليف/ (7)     03-السكريبت/ (7)
    │   │   │   ├── 04-التخطيط البصري/ (6)      05-الصوت/ (21)
    │   │   │   ├── 06-المونتاج/ (5)            07-النشر/ (7)
    │   │   │   ├── 08-التحليل بعد النشر/ (5)   09-الشورتات/ (32)
    │   │   │   ├── 10-حزمة-AI/ (16)            ← not present in the template
    │   │   │   └── README.md (23.38 KB — richest status document in the system)
    │   │   └── _أرشيف-هيكلي-2026-12-03/        (39 files: V001-نسخ-مستبدلة/ 10 · V001-مشتقات/ · القالب-مشتقات/)
    │   └── 2027/ (.gitkeep only)
    ├── 04-الأصول المشتركة/                     (all empty except README + تراخيص.md)
    │   ├── الخطوط/ · الموسيقى والمؤثرات المرخصة/ (تراخيص.md 952 B, blank log) · شعارات القناة/
    │   ├── صور الاستوديو/ · قوالب CapCut/ · مراجع التصميم/
    └── 05-الأرشيف/
        ├── _تنظيف-2026-12-02/ (4) · _دمج-المكتبة-2026-12-06/ (59 files, 10 stage folders + قواعد-تحريرية/)
        ├── المشاريع المكتملة/ (.gitkeep — empty) · المواد غير المستخدمة/ (.gitkeep)
        └── النسخ القديمة/2026-12-01-الإصدار-1.0/ (9 files)
```

**Counts (verified, excluding `.git` internals):** 246 `.md` · 25 `.docx` · 19 `.txt` · 4 `.pdf` · 2 `.xlsx` · 6 `.jpg` · 1 `.py` · 1 `.srt` · 1 `.svg` · 1 `.json` · 82 `.gitkeep`.

---

## C. Long-Form Video Projects Inventory

| # | Folder | Path | Title (approved) | Stage | Files | Shorts inside? | Status |
|---:|---|---|---|---|---:|---|---|
| 1 | `فيديو-001` | `محور الفكر — نظام الإنتاج\03-الإنتاج\2026\فيديو-001` | «لماذا تسمح للآخرين بسرقة راحتك النفسية؟» (approved 2026-12-01) | 06 — التوليد الصوتي | 121 (106 real) | ✅ 3 + 3 empty platform copies | **ACTIVE** |
| 2 | `00-قالب-فيديو-جديد` | `…\2026\00-قالب-فيديو-جديد` | — (template) | — | 54 (21 real) | ✅ 3 placeholders | TEMPLATE |
| 3 | `فيديو-002` | **does not exist** | — | — | 0 | — | **DECLARED IN DOCS ONLY** |
| 4 | `_أرشيف-هيكلي-2026-12-03` | `…\2026\_أرشيف-هيكلي-2026-12-03` | — | — | 39 | ✅ (old derivative tree) | ARCHIVE |

**V001 production stages and actual files**

| Stage | Folder | Key artifacts present | State |
|---|---|---|---|
| 00 | `00-بيانات المشروع` | `بطاقة-الفيديو.md`, `بطاقة الفيديو.docx`, `سجل القرارات.docx` | ✅ |
| 01 | `01-تحليل المنافسين` | `V001_01_تقرير-تحليل-المنافسين_v1.0_APPROVED.md` (30.7 KB), `روابط المنافسين.txt`, 6 competitor thumbnails, `ملاحظات-الصور-المصغرة.md` | ✅ |
| 02 | `02-الفكرة والتغليف` | `تقييم-الفكرة…APPROVED`, `عنوان-وعبارة-وتصور…APPROVED`, `بطاقة-التسليم-للأمر-03…APPROVED`, `المفهوم البصري\تصور-الصورة-المصغرة…APPROVED` | ✅ |
| 03 | `03-السكريبت` | `V001_04_السكريبت_v1.2_APPROVED.md`, تقرير-المراجعة (DRAFT), سجل-المصادر (DRAFT), تقرير-تحديث-المحتوى (DRAFT) | ✅ / 🟡 |
| 04 | `04-التخطيط البصري` | `خريطة-المشاهد_v1.0_APPROVED`, `الأسلوب-البصري…v1.1_APPROVED`, `بطاقة-التسليم-للأمر-06…APPROVED`, `خريطة المشاهد.xlsx` | ✅ (12 shots) |
| 05 | `05-الصوت` | 12 VO text files, `خريطة-المقاطع-الصوتية…DRAFT`, `بطاقة-اختيار-الصوت…DRAFT`, `دليل-اختيار-الصوت…DRAFT`, `توليد-عينات-الصوت.py`, `عينات الاختيار\README` (empty) | 🟡 **BLOCKED** |
| 06 | `06-المونتاج` | `خطة-المونتاج…DRAFT`, `الترجمة-التقديرية…DRAFT.srt` (12.35 KB), `مشروع CapCut` = .gitkeep only | 🟡 no project |
| 07 | `07-النشر` | `حزمة-النشر…DRAFT`, `الكلمات المفتاحية.txt`, thumbnail design doc + image prompts (DRAFT) + 1 SVG mock | 🟡 DRAFT |
| 08 | `08-التحليل بعد النشر` | `خطة-التحليل…DRAFT` + 3 empty stats folders | 🟡 |
| 09 | `09-الشورتات` | 3 shorts × 9 files + `خريطة-المجموعة…DRAFT` + `الخارجي` (3 empty dirs) | 🟡 paper-complete |
| 10 | `10-حزمة-AI` | `00-ابدأ-هنا`, `MASTER-ملف-واحد`, `V001-من-A-إلى-Z`, `برومبت-التنفيذ-خطوة-بخطوة`, `01-الصور`, `02-الصوت`, `03-التجميع`, `برومبتات/` (4), `لكل-فيديو/` (4) | DRAFT pack |

**Missing / incomplete in V001:**
- `05-الصوت\الملفات الصوتية\` — **empty** (no audio generated).
- `04-التخطيط البصري\الصور المعتمدة\` — **empty** (0 images).
- `06-المونتاج\مشروع CapCut\` — **empty**.
- `07-النشر\الصورة المصغرة\` — **no PNG**, only an SVG mock.
- No exported file of any kind (`FINAL.mp4` absent).
- No music/SFX asset and no licence record.

---

## D. Three-Shorts Relationship for Each Video

**The relationship is already implemented and approved** in `03-الإنتاج\2026\فيديو-001\09-الشورتات\README.md` (v1.0, ✅ approved `DEC-020`, 2026-12-03). Verbatim principle:

> «كل فيديو طويل **مشروع رئيسي مستقل**، وكل شورت تابع له **مشروع فرعي داخله**، له ملفاته وبياناته ونتائج أدائه.»

> «`09-الشورتات/` = حاوية المشتقات … المجلد `09` **ليس مرحلة إنتاج**» — the library stage 09 corresponds to project folder 08.

| Short | ID | Function | Path | Files | Script | Status |
|---|---|---|---|---:|---|---|
| 1 | `S-L001-01` | جذب / Attraction | `فيديو-001\09-الشورتات\S-L001-01-جذب\` | 9 | 102 words · 42 s | DRAFT |
| 2 | `S-L001-02` | إجابة / Explanation | `…\S-L001-02-إجابة\` | 9 | 136 words · 56 s | DRAFT |
| 3 | `S-L001-03` | تحويل / Conversion | `…\S-L001-03-تحويل\` | 9 | 110 words · 46 s | DRAFT |
| Ext | `EXT-L001-FB-01` | Facebook copy | `…\الخارجي\EXT-L001-FB-01\` | 0 (.gitkeep) | — | EMPTY |
| Ext | `EXT-L001-IG-01` | Instagram copy | `…\الخارجي\EXT-L001-IG-01\` | 0 | — | EMPTY |
| Ext | `EXT-L001-TT-01` | TikTok copy | `…\الخارجي\EXT-L001-TT-01\` | 0 | — | EMPTY |

Each Short folder carries the same 7-folder skeleton:
`00-بيانات-الشورت` · `01-السكريبت` · `02-المشاهد-والأصول` · `03-الصوت` · `04-المونتاج` · `05-النشر` · `06-التحليل-بعد-النشر`.

**Inheritance rule (documented, prevents duplication):** a Short must **not** contain competitor analysis, packaging engineering, or strategy — those are inherited by reference from the parent long-form project. No copies exist. `VERIFIED`

**Cross-links that make the relationship auditable:**
`بطاقة-الفيديو.md` → field «معرفات الشورتات: S-L001-01 · S-L001-02 · S-L001-03» → each `بيانات-الشورت.md` points back to `V001`. `VERIFIED`

**Gap:** the three functions are named in the README table and in `03-استراتيجية-الشورتات-الثلاثة.md`, but there is **no single operational checklist** stating, per short type, what the hook / retention beat / CTA must contain. Function names exist; acceptance criteria do not.

---

## E. YouTube Playlist Structure

| Question | Finding | Evidence | Status |
|---|---|---|---|
| Is there a playlist folder on disk? | **No.** No `قوائم التشغيل/`, no `البرامج والقوائم/` anywhere. | full tree scan | VERIFIED |
| Is there a playlist registry file? | **No.** Nothing maps playlist ↔ video IDs. | full tree scan | VERIFIED |
| Only named playlist | **«بودكاست محور الفكر»** — to be created in YouTube Studio; not a folder, not a file. | `سجل القرارات.md` **D-025** (approved) · `.opencode\agents\titles-hooks-agent.md` §playlists · `V001_05_الأسلوب-البصري…v1.1_APPROVED.md:118` | VERIFIED |
| Series field per project | `بطاقة-الفيديو.md`: «السلسلة = «بودكاست محور الفكر» — الحلقة 1 🟡 (يُعتمد بعد النشر)» | `فيديو-001\00-بيانات المشروع\بطاقة-الفيديو.md` | VERIFIED |
| Actual playlists on YouTube | **0** — no video published (`سجل الفيديوهات المنشورة.md`: «لا توجد فيديوهات منشورة بعد») | same | VERIFIED |
| Playlist ownership (who names it) | `titles-hooks-agent` owns playlist naming; `publishing-agent` owns description/keywords | `.opencode\agents\orchestrator.md` registry rows 7 and 13 | VERIFIED |

**Conclusion:** the channel has a *playlist concept* but no *playlist layer*. Playlists are an output of the title-packaging step, with no persistent record and no link to project folders. Any future series-level reporting is impossible today.

---

## F. Existing Management and Agent Files

| Requested file | Actual state | Equivalent on disk |
|---|---|---|
| `AGENT.md` | **ABSENT** | `.opencode\agents\orchestrator.md` (primary agent, 18.5 KB) + 13 subagent files |
| `AGENTS.md` | **ABSENT** (0 hits repo-wide) | `.opencode\agents\*.md` frontmatter permissions |
| `CURRENT_VIDEO.md` | **ABSENT** | `03-الإنتاج\2026\فيديو-001\README.md` (23.4 KB) + `00-بيانات المشروع\بطاقة-الفيديو.md` |
| `README.md` | present at 6 levels | workspace root · نظام الإنتاج · 03-الإنتاج · 2026 · each project · 01-المكتبة (tombstone) · 05-الأرشيف |
| Workflow / production instructions | present | `00-إدارة القناة\TEAM-WORKFLOW.md` (22.7 KB) · `00-إدارة النظام\دليل النظام الرئيسي\دليل النظام الرئيسي.md` (21.8 KB) · `.opencode\agents\*` (operational prompts, since 2026-12-06) |
| Publishing records | present but empty | `02-قاعدة معرفة القناة\الفيديوهات المنشورة\سجل الفيديوهات المنشورة.md` |
| Marketing / growth records | **partial** | `03-استراتيجية المحتوى\نظام توزيع…\04-استراتيجية-المنصات-الخارجية.md` · `05-استراتيجية-جذب-الجمهور-إلى-يوتيوب.md` (rules only, no records) |
| Task / decision registries | present | `CURRENT-TASK.md` (task 031) · `TASK-LOG.md` (31 rows) · `DECISIONS.md` (DEC-001…022) · `سجل-التعارضات.md` (7 conflicts) · `سجل القرارات.md` (D-001…D-031) |

**Agent inventory (14 files, 591.55 KB, 0 `model:` lines):**

| Agent | Size | Write scope |
|---|---:|---|
| `titles-hooks-agent` | 87.01 KB | `03-الإنتاج/**` |
| `script-agent` | 70.26 KB | `03-الإنتاج/**` |
| `strategy-agent` | 60.44 KB | `02-…\03-استراتيجية المحتوى/**` |
| `shorts-agent` | 58.44 KB | `03-الإنتاج/**` |
| `long-form-agent` | 57.85 KB | `03-الإنتاج/**` |
| `visual-agent` | 55.98 KB | `03-الإنتاج/**` |
| `publishing-agent` | 52.79 KB | `03-الإنتاج/**` |
| `qa-agent` | 40.47 KB | read-only |
| `research-agent` | 38.05 KB | `02-…\نماذج المنافسين الناجحة/**` |
| `analytics-agent` | 36.71 KB | `02-…\سجل الأداء والتعلم/**` |
| `orchestrator` | 18.50 KB | `00-إدارة القناة/**` |
| `content-agent` | 5.58 KB | `03-الإنتاج/**` (transitional, explicit approval required) |
| `sys-maintenance-agent` | 4.94 KB | `00-إدارة القناة` · `00-إدارة النظام` · `01-المكتبة` |
| `sys-version-agent` | 4.52 KB | read-only |

There are **no** `.opencode/commands/`, `.opencode/skills/`, `.opencode/plugins/`, or `.opencode/prompts/` directories. `VERIFIED`

Note: the workspace root `README.md` still describes «الوكلاء الثلاثة: مدير العمل، الباحث، كاتب المحتوى» — stale relative to the 14 agents on disk.

---

## G. Naming Convention Analysis

**Documented standard:** `00-إدارة النظام\دليل النظام الرئيسي\نظام تسمية الملفات.md` (v1.0, approved, ref `D-003`):

```text
رقم الفيديو_المرحلة_اسم الملف_الإصدار_الحالة        →  V001_SCRIPT_v1.2_APPROVED.docx
```

Stage codes: `PROFILE / RESEARCH / CONCEPT / TITLE / SCRIPT / REVIEW / SCENES / PROMPTS / VOICE / SUBS / VIDEO / THUMBNAIL / PUBLISH / ANALYSIS`. States: `DRAFT / REVIEW / APPROVED / FINAL / ARCHIVED`. Rule §5.3: **English letters in file names, Arabic in folder names**.

| Asset class | Documented convention | Actual usage on disk | Verdict |
|---|---|---|---|
| **Long-form project folder** | `فيديو-` + 3 digits — §6 | `فيديو-001` ✔ ; the approved Arabic title exists only inside the card | follows doc, **lacks title** |
| **Stage folder** | number + hyphen + Arabic name | `03-السكريبت` … ✔ consistent in V001 | conforms |
| **Short project** | `S-L___-0N` (`DEC-015`), suffix `-جذب/إجابة/تحويل` navigational only | `S-L001-01-جذب` ✔ | conforms |
| **Short sub-folders** | — | V001 `02-المشاهد-والأصول` vs template `02-المشاهد والأصول` (space) | **inconsistent** |
| **Long-form output file** | `V001_SCRIPT_v1.2_APPROVED` (Latin stage code) | `V001_04_السكريبت_v1.2_APPROVED.md` (ordinal + Arabic) | **deviates** |
| **Image asset** | `V001_SCENE-014_v1.0_APPROVED.png` | no image exists; prompts only | unverifiable |
| **Thumbnail** | `V001_THUMBNAIL_FINAL.png` | `صورة-مصغرة-نموذج_v1.0_DRAFT.svg` + design `.md` | **deviates** |
| **Voice recording** | `V001_VOICE_FINAL.wav` | 12 × `V001_06_VO01_التحية_v1.0_DRAFT.txt` (text only); 3 competing audio schemes documented (`VO01.mp3` / `VO01_Intro.wav` / `V001_06_VO0N…`) | **deviates + ambiguous** |
| **Editing project** | not defined | `06-المونتاج\مشروع CapCut\` (empty) | **UNDEFINED** |
| **DaVinci Resolve project** | — | **does not exist**; editing decision is CapCut (`D-008`, `K-014`) | **NOT APPLICABLE** |
| **Publishing assets** | `V001_PUBLISH_v1.0_APPROVED` | `V001_08_حزمة-النشر_v1.0_DRAFT.md` · `الكلمات المفتاحية.txt` (no version, no status) | **partial** |
| **Playlist** | none | none | **UNDEFINED** |

**Net finding:** two naming systems coexist — the *approved* Latin/stage-code system and the *de facto* Arabic/ordinal system. Every real artifact follows the second one, so the approved naming document cannot be used to locate a file.

---

## H. Missing Files and Structural Problems

### H.1 Structural / registry problems

| # | Problem | Evidence | Impact | Priority | Confidence |
|---|---|---|---|---|---|
| 1 | `فيديو-002` declared but absent | `03-الإنتاج\README.md` table + `2026\README.md` table | reader duplicates or invents a project; ID accounting breaks | **HIGH** | VERIFIED |
| 2 | `03-الإنتاج\README.md` says V001 «لم يبدأ» while `2026\README.md` says stage 06 | both files | the active project looks inactive to a new session | **HIGH** | VERIFIED |
| 3 | No project registry (ID → title → path → stage → shorts → playlist) | full scan | every consumer re-derives state by reading 23 KB READMEs | **HIGH** | VERIFIED |
| 4 | No playlist layer / registry | full scan | series reporting impossible; playlist naming has no home | MEDIUM | VERIFIED |
| 5 | `سجل الفيديوهات المنشورة.md` lists V001 at stage 00 | line 15 | three different values for one stage across three files | HIGH | VERIFIED |
| 6 | 10 dead links in `03-الإنتاج\README.md` to the emptied `01-المكتبة التشغيلية` | README table rows 00–09 | broken documentation navigation | HIGH | VERIFIED |
| 7 | `2026\README.md` links the emptied library and repeats the unresolved speech-rate conflict | lines 13, 20 | stale blocker text | MEDIUM | VERIFIED |
| 8 | Template ≠ real project | template lacks `10-حزمة-AI/`; 11 `.docx` placeholders; 33 `.gitkeep` | a new project starts structurally different from the only real one | MEDIUM | VERIFIED |
| 9 | 21 documents still cite the emptied library (e.g. `خارطة-الطريق.md:10-19`) | repo scan | the single-source claim is not yet true | HIGH | VERIFIED |
| 10 | Root README still says "3 agents" | `README.md` root table | misleads onboarding | LOW | VERIFIED |

### H.2 Duplicated / misplaced files

| # | File(s) | Paths | Assessment | Confidence |
|---|---|---|---|---|
| 1 | `تحليل-قناة-خطوة-نجاح.md` | `00-إدارة النظام\مصدر النظام الأصلي\` (8.32 KB) vs `02-…\نماذج المنافسين الناجحة\` (11.17 KB) | **same name, different documents** (raw source vs curated analysis) — a naming collision, not a duplicate | VERIFIED |
| 2 | Competitor source pack | root `هذا الملف يحتوي على 6 من الفديوهات…` (docx 7.85 MB + pdf 1.91 MB) **and** `02-…\نماذج المنافسين الناجحة\محتوى من قناة خطوة نجاح\` (identical sizes) | **probable byte duplicates at two levels**; not hashed | PARTIALLY VERIFIED |
| 3 | Two archive trees of the same library | `05-الأرشيف\_دمج-المكتبة-2026-12-06` vs `_أرشيف-هيكلي-2026-12-03\V001-نسخ-مستبدلة` | different generations — acceptable, relationship undocumented | PARTIALLY VERIFIED |
| 4 | `.docx` + `.md` twins | 11 docx in the template, 11 in V001, each paired with a `.md` | dual-source risk: only `.md` is agent-readable, only `.docx` is human-editable | VERIFIED |
| 5 | `_perm-test.md` (17 B) | `05-الأرشيف\_تنظيف-2026-12-02\` | leftover test artifact | VERIFIED |
| 6 | Raw research dump at root | `تحديث جديد  على المحتوى.md` (78.5 KB) | unclassified source material, partially duplicated inside agent prompts | VERIFIED |
| 7 | Competitor thumbnails inside a project | `فيديو-001\01-تحليل المنافسين\صور البحث\` (6 jpg) | fine as evidence, but not reusable by future videos → belongs to a shared research store | VERIFIED |
| 8 | `.gitkeep` noise | 82 files (33 in the template alone) | hides "empty on purpose" vs "empty and forgotten" | LOW | VERIFIED |

### H.3 Missing production components

| Missing | Blocks | Priority |
|---|---|---|
| Voice files + approved voice/tool | stage 06 → 07 → 08 → 09 | **CRITICAL** |
| Any generated image (0 PNG) | storyboard → edit → thumbnail → publish | **CRITICAL** |
| Music/SFX + filled `تراخيص.md` | final cut legality | HIGH |
| CapCut project file | stage 07 | HIGH |
| Produced thumbnail (PNG) | CTR, publishing | HIGH |
| Export (`FINAL.mp4`) | publishing | HIGH |
| Platform spec matrix (dimensions / duration / captions per platform) | cross-platform distribution | HIGH |
| Project index | navigation, automation | HIGH |
| Playlist registry | series growth | MEDIUM |
| Analytics capture schema + formulas | measurement | HIGH |

---

## I. Recommended Target Structure

Constraints honoured: keep every existing folder, keep the `03-الإنتاج` numbering, keep the Shorts-inside-project model (already correct), add registries only — no migration inside project folders.

```text
mihwar-al-fikr/
├── 00-إدارة القناة/                     (control plane — unchanged)
│   ├── CURRENT-TASK.md · TASK-LOG.md · DECISIONS.md · TEAM-WORKFLOW.md
│   └── + فهرس-المشاريع.md               ← NEW: one row per video project   (alt: 03-الإنتاج\_فهرس-المشاريع.md)
└── محور الفكر — نظام الإنتاج/
    ├── 00-إدارة النظام/                 (constitution, decisions, versions)
    ├── 01-المكتبة التشغيلية/            (tombstone only — keep)
    ├── 02-قاعدة معرفة القناة/
    │   ├── …existing…
    │   └── قوائم التشغيل/
    │       └── سجل-قوائم-التشغيل.md    ← NEW: playlist ↔ series ↔ video IDs
    ├── 03-الإنتاج/
    │   ├── _فهرس-المشاريع.md            ← NEW canonical project index
    │   └── 2026/
    │       ├── 00-قالب-فيديو-جديد/      (align with V001: add 10-حزمة-AI, unify sub-folder names)
    │       ├── فيديو-001/               (unchanged: 00…08 + 09-الشورتات + 10-حزمة-AI)
    │       └── …
    ├── 04-الأصول المشتركة/              (+ fill سجل-تراخيص-الموسيقى body)
    └── 05-الأرشيف/
```

**Per-project target shape (unchanged — confirmed correct):**

```text
فيديو-001/
├── 00-بيانات المشروع/      بطاقة-الفيديو.md = single source of truth
├── 01-تحليل المنافسين/ … 08-التحليل بعد النشر/     (long-form stages)
├── 09-الشورتات/            S-L001-01-جذب · S-L001-02-إجابة · S-L001-03-تحويل · الخارجي/
└── 10-حزمة-AI/             execution pack (present in V001 only — should be templated)
```

**Design rules to encode in the index:**
1. A project row exists **before** the folder is created (declared ≠ created; `فيديو-002` is the proof).
2. The index is the only place where a video **title** is joined to its **ID** and **path**.
3. Playlists reference video IDs, never paths.
4. Folders are never renamed after a video is published.

---

## J. Proposed Naming Convention

Principle: **the ID stays permanent, the title becomes visible.** Do not replace the ID with a title — titles change after packaging; IDs must not.

| Object | Proposed pattern | Example | Rationale |
|---|---|---|---|
| Long-form project folder | `فيديو-00N — <العنوان المعتمد>` (em dash) | `فيديو-001 — لماذا تسمح للآخرين بسرقة راحتك النفسية؟` | sortable ID + readable title in Explorer/OneDrive |
| Long-form project folder (fallback if path length breaks) | `فيديو-00N` only | `فيديو-002` | Windows MAX_PATH safety |
| Stage folder | `NN-<اسم عربي>` | `06-المونتاج` | already correct |
| Long-form file | `V001_<STAGE>_v#.#_<STATE>.md` | `V001_SCENE_v1.0_APPROVED.md` | matches approved `D-003` |
| Short project | `S-L00N-0K-<وظيفة>` | `S-L001-01-جذب` | already correct (`DEC-015`) |
| Short file | `S-L001-01_<TYPE>_v#.#_<STATE>.md` | `S-L001-01_SCRIPT_v1.0_DRAFT.md` | consistency with long-form |
| Platform copy | `EXT-L00N-<PLATFORM>-0K` | `EXT-L001-IG-01` | already correct |
| Image | `V001_SCENE-014_v1.0_APPROVED.png` | — | approved doc — must be followed once assets exist |
| Thumbnail | `V001_THUMBNAIL_A_v1.0_DRAFT.png` (variant letter) | — | enables 3-concept A/B |
| Voice | `V001_VOICE_VO07_v1.0_APPROVED.wav` | — | resolves the 3 competing schemes |
| Editing project | `V001_CAPCUT_v1.0` | — | currently undefined |
| Playlist | `PL-<topic-slug>` in the registry only; YouTube keeps the Arabic name | `PL-focus` ↔ «بودكاست محور الفكر» | registry keys must be language-stable |

**Naming red lines (already in `D-003`, keep them):** no «جديد / نهائي 2 / آخر نسخة»; no version-less published assets; no Arabic inside file names (folder names only); no renames after approval.

---

## K. Suggested Next Steps

Ordered so that **nothing is renamed or migrated** until the owner decides. Each step is a separate, approval-gated task.

| # | Step | Why now | Owner decision? | Effort |
|---:|---|---|---|---|
| 1 | Approve the facts in this report; correct `فيديو-002` (mark as "not created") and the three conflicting stage values (00 / 06 / «لم يبدأ») | the READMEs currently contradict each other about the only real project | **yes** | S |
| 2 | Decide the project-folder naming policy (§J): title-suffixed vs ID-only | blocks folder creation and the index format | **yes** | S |
| 3 | Create the project index (`03-الإنتاج\_فهرس-المشاريع.md` or `00-إدارة القناة\فهرس-المشاريع.md`) | fixes navigation without touching project folders | no (after #2) | S |
| 4 | Create `02-قاعدة معرفة القناة\قوائم التشغيل\سجل-قوائم-التشغيل.md` with «بودكاست محور الفكر» as row 1 | gives playlists a home; enables series reporting | no | S |
| 5 | Align the template with the real project (add `10-حزمة-AI/`, unify short sub-folder names, decide the fate of the `.docx` placeholders) | otherwise every new video repeats V001's divergence | no | M |
| 6 | Consolidate the duplicated 7.85 MB / 1.91 MB competitor pack into one location (move, never delete) | root clutter + 9.7 MB duplication | **yes** (move) | S |
| 7 | Make `.docx` ↔ `.md` authority explicit (mark docx as derived presentation copies) | prevents silent divergence | **yes** | S |
| 8 | Only after 1–7: decide whether to rename `فيديو-001` to the title-suffixed form | renaming is the riskiest action — do it last, once | **yes** | S |

**Explicitly NOT recommended yet:** moving `03-الإنتاج` to `01-الإنتاج`, merging the three decision stores (K- / DEC- / D-), or building an OpenCode command layer. All three are safe only after the index exists.

---

## Appendix — Verified / Unverified

**Verified by direct file reads:** all paths in §B, §C, §F, §G; the Shorts relationship text in §D; absence of any playlist folder in §E; all counts in §B.

**Partially verified:** byte-identity of the duplicated competitor pack (equal sizes, no hashing tool available); `.docx` / `.xlsx` contents (binary, unreadable to agents — existence and size only).

**Unknown:** whether any CapCut/DaVinci project exists outside this workspace; whether YouTube Test & Compare is enabled on the channel; which voice provider will be approved; the effective runtime model/provider (not declared in `opencode.json`).

---

*End of report. No file other than this one was created; no existing file was modified, moved, renamed or deleted.*
