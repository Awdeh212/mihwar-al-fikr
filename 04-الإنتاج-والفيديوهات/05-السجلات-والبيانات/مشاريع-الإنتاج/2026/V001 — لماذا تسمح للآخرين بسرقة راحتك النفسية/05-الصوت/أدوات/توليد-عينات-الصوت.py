# -*- coding: utf-8 -*-
"""توليد عينات أصوات عربية بـ Edge TTS — V001

الغرض: مقارنة 4 أصوات على النص نفسه قبل اعتماد صوت القناة.
التشغيل من مجلد المشروع:

    pip install edge-tts mutagen
    python "04-الإنتاج-والأصول/05-السجلات-والبيانات/مشاريع-الإنتاج/2026/V001 — لماذا تسمح للآخرين بسرقة راحتك النفسية/05-الصوت/أدوات/توليد-عينات-الصوت.py"

المخرجات:
    ../عينات الاختيار/V001_06_عينة-<الرمز>_<الصوت>_v1.0_DRAFT.mp3
    ../عينات الاختيار/نتائج-القياس.csv

ملاحظات:
- لا يعدّل هذا السكربت أي ملف معتمد.
- الصوت الافتراضي لـ Edge TTS ليس هو سرعة 145 كلمة/دقيقة بالضرورة؛
  السكربت يقيس السرعة الفعلية ويطبعها، ثم تُضبط بـ RATE.
"""

from __future__ import annotations

import asyncio
import csv
import os
import sys

import edge_tts
from mutagen.mp3 import MP3

# ---------- الإعدادات ----------
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "عينات الاختيار")

# معدل القراءة نسبةً إلى سرعة الصوت الافتراضية.
# +0% = الافتراضي. جرّب -5% أو -8% إن كانت القراءة أسرع من 145 كلمة/دقيقة.
RATE = "+0%"

TEXT = (
    "آخر مرة قال لك أحدهم كلمة… وعلقت في صدرك؟\n"
    "ساعة؟ يومًا؟ أسبوعًا؟\n"
    "المشكلة ليست الكلمة. المشكلة أنك أعطيتها مفتاح هدوئك.\n"
    "الفرق في جملة واحدة: التجاهل قرار، والكبت إنكار."
)
WORDS = 33  # عدد كلمات النص أعلاه

CANDIDATES = [
    ("A", "ar-SA-HamedNeural"),
    ("B", "ar-EG-ShakirNeural"),
    ("C", "ar-SY-LaithNeural"),
    ("D", "ar-JO-TaimNeural"),
]


def wpm(seconds: float) -> float:
    return WORDS / (seconds / 60.0) if seconds else 0.0


async def main() -> int:
    os.makedirs(OUT, exist_ok=True)

    voices = await edge_tts.list_voices()
    arabic = [v for v in voices if v["Locale"].startswith("ar-")]
    print(f"الأصوات العربية المتاحة: {len(arabic)}")
    for v in arabic:
        print(f"  {v['ShortName']:<26} {v['Gender']:<7} {v['Locale']}")

    rows = []
    for code, voice in CANDIDATES:
        path = os.path.join(OUT, f"V001_06_عينة-{code}_{voice}_v1.0_DRAFT.mp3")
        try:
            com = edge_tts.Communicate(TEXT, voice, rate=RATE)
            await com.save(path)
            seconds = MP3(path).info.length
            speed = wpm(seconds)
            print(f"{code} {voice}: {seconds:.2f}s -> {speed:.1f} كلمة/دقيقة")
            rows.append([code, voice, f"{seconds:.2f}", f"{speed:.1f}"])
        except Exception as exc:  # noqa: BLE001
            print(f"{code} {voice}: فشل — {exc}", file=sys.stderr)
            rows.append([code, voice, "فشل", str(exc)])

    csv_path = os.path.join(OUT, "نتائج-القياس.csv")
    with open(csv_path, "w", encoding="utf-8-sig", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["الرمز", "الصوت", "المدة (ث)", "السرعة (كلمة/دقيقة)"])
        writer.writerows(rows)

    print(f"\nالمجلد: {OUT}")
    print("استمع لكل ملف، ثم املأ جدول المقارنة في README المجلد.")
    return 0


if __name__ == "__main__":
    raise SystemExit(asyncio.run(main()))
