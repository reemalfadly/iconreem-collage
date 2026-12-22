<div dir="rtl">

# iconreem-collage ✂️

مهارة Claude Code تسوي **ريل كولاج ورق متحرك** (9:16) من فكرة وكلام بالعربي.
صور برخصة CC0 تنقص وتتحرك بالكود مع مؤثرات صوت، **بدون أي موديل فيديو أو أداة مدفوعة لتوليد الصور**.

من [@iconReem](https://github.com/reemalfadly)

<p align="center"><img src="preview.gif" width="300" alt="معاينة المقطع"></p>

المقطع كامل بالصوت: [demo.mp4](demo.mp4)

**صفحة الدليل (المقطع والتحميل والخطوات):** https://reemalfadly.github.io/iconreem-collage/

## تحتاج
- Claude Code (يحتاج اشتراك Claude مدفوع).
- Python مع `opencv-python` و`numpy` و`pillow`.
- Node، وكروم أو إيدج، و`ffmpeg`.

## التثبيت
انسخ المجلد `skills/iconreem-collage` إلى `~/.claude/skills/` (على ويندوز: `C:\Users\YOUR-NAME\.claude\skills\`) ثم افتح جلسة جديدة.

## الاستخدام
اكتب في Claude Code:

> سوّ لي ريل كولاج عن [الموضوع]، مدته 20 ثانية. هذا الكلام: [جملك].

## شنو داخلها
| الملف | شغله |
|---|---|
| `SKILL.md` | خطوات العمل |
| `scripts/find_images.py` | بحث صور CC0 وملكية عامة في Openverse |
| `scripts/cutout.py` | قص الخلفية وإضافة طرف ورق |
| `scripts/sfx.py` | مؤثرات ورق ومقص بالكود |
| `scripts/render.mjs` | تصوير الكانفس إلى MP4 |
| `example/` | المقطع اللي فوق كامل |

## الصور
صور المثال من Openverse برخصة CC0 أو ملكية عامة، وروابطها في `example/picks.json`.

</div>
