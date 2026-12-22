<div dir="rtl">

# iconreem-collage ✂️

مهارة Claude Code تسوي **ريل كولاج ورق متحرك** (9:16) من فكرة وكلام بالعربي.
صور برخصة CC0 تنقص وتتحرك بالكود مع مؤثرات صوت، **بدون أي موديل فيديو أو أداة مدفوعة لتوليد الصور**.

من [@iconReem](https://github.com/reemalfadly)

<p align="center"><img src="preview.gif" width="300" alt="معاينة المقطع"></p>

المقطع كامل بالصوت: [demo.mp4](demo.mp4)

**صفحة الدليل (المقطع والتحميل والخطوات):** https://reemalfadly.github.io/iconreem-collage/

## طريقة التشغيل (بدون برمجة)

نزّل تطبيق Claude من claude.com/download (اشتراك مدفوع) وافتح تبويب **Code**.

### الطريقة ١: الأسهل
1. حمّل [iconreem-collage.zip](https://github.com/reemalfadly/iconreem-collage/raw/main/iconreem-collage.zip) ولا تفك الضغط.
2. في تبويب Code اضغط **+** جنب مربع الكتابة وارفق الملف.
3. أرسل: «اقرأ ملفات المهارة وتأكد إنها آمنة، ثم ثبّتها عندك في مهارات Claude Code.»
4. افتح جلسة جديدة.

### الطريقة ٢: من الإعدادات
1. حمّل ملف الـzip.
2. **Settings** ثم **Capabilities**، وشغّل تنفيذ الكود.
3. **Customize** ثم **Skills** ثم **+** ثم **Create skill** ثم **Upload a skill**. (أو **Plugins** ثم **Add** ثم **Upload plugin**.)
4. اختر الملف، وافتح جلسة جديدة في Code. ما طلعت المهارة؟ استخدم الطريقة ١.

### الطريقة ٣: للمبرمجين (الطرفية)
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

## بعد التثبيت
أول مرة أرسل: «شوف شنو تحتاج مهارة iconreem-collage من أدوات، وقول لي الناقص، وثبّته بعد موافقتي.»

ثم:
> استخدم مهارة iconreem-collage وسوّ لي ريل كولاج عن [الموضوع]، طولي 9:16، مدته 20 ثانية. هذا الكلام: [اكتب جملك]. اعرض علي جدول اللقطات أول، ثم طلّع صور ثابتة قبل الفيديو.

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
