<div dir="rtl">

# iconreem-collage ✂️

مهارة Claude Code تسوي **ريل كولاج ورق متحرك** (9:16) من فكرة وكلام بالعربي.
صور برخصة CC0 تنقص وتتحرك بالكود مع مؤثرات صوت، **بدون أي موديل فيديو أو أداة مدفوعة لتوليد الصور**.

من [@iconReem](https://github.com/reemalfadly)

<p align="center"><img src="preview.gif" width="300" alt="معاينة المقطع"></p>

المقطع كامل بالصوت: [demo.mp4](demo.mp4)

**صفحة الدليل (المقطع والتحميل والخطوات):** https://reemalfadly.github.io/iconreem-collage/

## التثبيت

**١. الأسهل**
1. حمّل [iconreem-collage.zip](https://github.com/reemalfadly/iconreem-collage/raw/main/iconreem-collage.zip).
2. ارفقه بالمحادثة في Claude Code.
3. اكتب: «ثبّت المهارة واشتغل».

**٢. من الإعدادات**

Settings › Capabilities وشغّل Code execution، ثم Customize › Skills › + › Create skill › Upload a skill.

**٣. من الترمنال**

PowerShell:
```powershell
git clone https://github.com/reemalfadly/iconreem-collage
New-Item -ItemType Directory -Force "$env:USERPROFILE\.claude\skills"
Copy-Item -Recurse -Force iconreem-collage\skills\iconreem-collage "$env:USERPROFILE\.claude\skills"
```
Mac:
```bash
git clone https://github.com/reemalfadly/iconreem-collage
mkdir -p ~/.claude/skills
cp -r iconreem-collage/skills/iconreem-collage ~/.claude/skills/
```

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
