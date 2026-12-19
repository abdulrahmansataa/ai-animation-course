<div dir="rtl">

# وكلاء الذكاء الاصطناعي للفيديو والأنيميشن

درس عملي: نطلب من الوكيل أن يقص فيديو، ويرسم أنيميشن ثنائي الأبعاد، ويؤلف موسيقى في LMMS، ويحرّك مشهداً ثلاثي الأبعاد في Blender، وأخيراً يصنع فيلم قصة قصيراً بشخصيات Roblox. الوكيل يكتب الأوامر وينفّذها، والطالب يقرّر ويتحقق.

**المستوى:** الإعدادية · **اللغة:** شرح عربي، أوامر بالإنكليزية · [نسخة PDF](lesson.pdf)

## المحتويات
1. كتابة الطلب بـ ChatGPT
2. تعديل الفيديو
3. أنيميشن ثنائي الأبعاد
4. صنع الموسيقى في LMMS
5. أنيميشن ثلاثي الأبعاد
6. فيلم قصة بشخصيات Roblox

## المهارات المطلوبة قبل الدرس
- **ملفات:** فتح مجلد، نسخ ملف، معرفة امتداده (mp4، png، srt).
- **الطرفية:** فتح Terminal داخل مجلد وكتابة أمر واحد ثم Enter.
- **إنكليزية بسيطة:** قراءة الطلب وفهم ما يقوله الوكيل.
- **مفاهيم الفيديو:** الدقة (1080×1920)، الإطارات في الثانية (fps)، المدة.
- **Roblox Studio:** نافذة Explorer وProperties، وتشغيل Play.
- **Blender:** تدوير المشهد وتشغيل الأنيميشن بالمسافة (Space).

## مهارات الوكيل (Agent Skills)
المهارة ملف `SKILL.md` داخل مجلد، يعلّم Claude Code طريقة ثابتة لعمل شيء ما، فلا نعيد كتابة القواعد في كل طلب. ضعها في `.claude/skills/` داخل مجلد المشروع، أو في `~/.claude/skills/` لكل المشاريع. Roblox Studio MCP يعطي الوكيل مهاراته الخاصة به (منها مهارة generate_animation).

مثال: `.claude/skills/school-reel/SKILL.md`

```markdown
---
name: school-reel
description: Make a vertical school reel with ffmpeg. Use when the user asks for a reel, short or vertical video.
---
1. Never overwrite the original file; write every output to out/.
2. Output 1080x1920, 30 fps, H.264 video, AAC audio.
3. Show the ffmpeg command before running it.
4. After rendering, report the final length and show 3 frames from it.
```

### مهارة تجهيز الجهاز: animation-course-setup
مهارة جاهزة تفحص الجهاز وتثبّت كل أدوات الدرس المجانية عبر `winget`: FFmpeg، Python مع Pillow وMIDIUtil وedge-tts، Node.js، Git، Blender مع blender-mcp، LMMS، وClaude Code، ثم تربط الوكيل بـ Blender وRoblox Studio. الفحص لا يغيّر شيئاً، والتثبيت لا يبدأ إلا بعد موافقتك.

المهارة موجودة في هذا المستودع: [`skills/animation-course-setup`](../skills/animation-course-setup). انسخ المجلد إلى `%USERPROFILE%\.claude\skills\`.

اكتب للوكيل:

```text
Set up this PC for the AI animation course. Run the check first and show me what is missing.
```

أو شغّلها يدوياً في PowerShell:

```powershell
# 1) check only, changes nothing
powershell -ExecutionPolicy Bypass -File "$HOME\.claude\skills\animation-course-setup\install.ps1" -CheckOnly
# 2) install what is missing
powershell -ExecutionPolicy Bypass -File "$HOME\.claude\skills\animation-course-setup\install.ps1"
```

**خطوات يدوية بعد التثبيت:** افتح نافذة طرفية جديدة. ثبّت Roblox Studio من create.roblox.com (غير موجود في winget). في Studio: Assistant ثم ⋯ ثم Manage MCP Servers ثم Enable Studio as MCP server. في Blender: Edit ثم Preferences ثم Add-ons ثم Install from Disk واختر addon.py. سجّل دخولك في Claude Code بحسابك.

## الأدوات والروابط

| الأداة | لماذا نحتاجها | الرابط |
|---|---|---|
| Claude Code | الوكيل الذي ينفّذ | https://code.claude.com/docs/en/overview |
| ChatGPT | كتابة الطلب وتحسينه | https://chatgpt.com |
| Agent Skills | كيف تُكتب ملفات SKILL.md | https://code.claude.com/docs/en/skills |
| أمثلة مهارات | مهارات جاهزة من Anthropic | https://github.com/anthropics/skills |
| MCP في Claude Code | ربط الوكيل بـ Blender وRoblox | https://code.claude.com/docs/en/mcp |
| FFmpeg | تعديل الفيديو | https://ffmpeg.org/download.html |
| Python | تشغيل كود الرسم | https://www.python.org/downloads/ |
| Pillow | رسم إطارات 2D | https://pillow.readthedocs.io/ |
| HyperFrames (اختياري) | أنيميشن HTML إلى MP4 مع مهاراته | https://github.com/heygen-com/hyperframes |
| LMMS (مجاني) | برنامج الموسيقى: يفتح مشروع الوكيل ويصدّر الصوت | https://lmms.io/download |
| FL Studio (اختياري) | للطلاب الذين يملكونه: يستورد ملفات MIDI | https://www.image-line.com/fl-studio-download/ |
| Blender | الأنيميشن ثلاثي الأبعاد | https://www.blender.org/download/ |
| blender-mcp | يسمح للوكيل بالتحكم في Blender | https://github.com/ahujasid/blender-mcp |
| Roblox Studio | صنع ألعاب Roblox | https://create.roblox.com/docs/studio/setup |
| Roblox Studio MCP | ربط الوكيل بـ Studio: Assistant ثم ⋯ ثم Manage MCP Servers | https://create.roblox.com/docs/studio/mcp |
| blocky-3d-story-video | مهارة فيلم القصة: تحميل المهارة (Roblox Animation.zip) | https://drive.google.com/file/d/1bcdeCoJg6jEf2WQVgZQWqNUSmL-8uYmR/view |
| edge-tts | صوت راوٍ مجاني بالإنكليزية والعربية | https://github.com/rany2/edge-tts |

## قواعد العمل مع الوكيل
- **انسخ قبل أن تعدّل:** احتفظ بالملف الأصلي دائماً، واطلب من الوكيل أن يكتب الناتج في ملف جديد.
- **اقرأ الأمر قبل التنفيذ:** اطلب منه أن يعرض الأمر أولاً. إذا لم تفهمه، اسأله ماذا يفعل.
- **تحقق بعينك:** شاهد الفيديو وافتح الإطارات. الوكيل قد يقول «تم» والنتيجة خاطئة.
- **لا كلمات مرور:** لا تعطِ الوكيل كلمة مرور حسابك في Roblox أو غيره.
- **طلب واحد واضح:** اذكر المدة والحجم والعدد واسم الملف. الطلب الغامض يعطي نتيجة غامضة.

---

## 1. كتابة الطلب بـ ChatGPT
*Write the prompt in ChatGPT, send it to Claude*

### الفكرة
**ChatGPT** يساعدنا في التفكير وصياغة الطلب، و**Claude Code** هو الذي ينفّذ على الحاسوب. ChatGPT لا يرى ملفاتك، لذلك أخبره بأسماء الملفات بنفسك. لا تضع فيه أسماء أو صوراً شخصية لا تريد مشاركتها.

الطلب الجيد فيه **أرقام** لا أوصاف: «٣٠ ثانية، ‎1080×1920، اسم الناتج reel.mp4» أفضل من «فيديو قصير مناسب للريلز».

### سير الجزء
- أجزاء الطلب الجيد: الهدف، الملفات، الناتج بالأرقام (المدة، الحجم، fps، اسم الملف)، الخطوات، وطريقة التحقق.
- عرض حي: نكتب فكرة بالعربية في ChatGPT، فيسأل أسئلة قصيرة ثم يكتب طلباً كاملاً بالإنكليزية، ننسخه ونرسله إلى Claude Code.
- كل طالب يحوّل فكرة الريل الخاصة به إلى طلب ويحفظه في ملف prompt.md.

### التجهيز
- حساب مجاني في [chatgpt.com](https://chatgpt.com).
- Claude Code مفتوح في مجلد الدرس: افتح الطرفية هناك واكتب `claude`.

### الطلب الذي تلصقه في ChatGPT

<div dir="ltr">

```text
You help me write prompts for Claude Code, an AI agent that runs commands on my computer (ffmpeg, Python, Blender, Roblox Studio). My idea: a 15-second vertical reel of our school trip with a title at the start and music. First ask me up to 5 short questions about anything missing: input file names, output file name, length, size, fps, style and colours. Then write ONE final prompt in English for Claude Code with these parts: Goal, Input files, Output (exact name, size, length, fps), Steps, How to check the result, Rules (show me each command before running it; never overwrite or delete my original files). Keep it under 150 words.
```

</div>

### إرسال الطلب إلى Claude Code

<div dir="ltr">

```bash
# Way 1: start Claude Code, then paste the prompt and press Enter
claude

# Way 2: save the prompt from ChatGPT as prompt.md in the lesson folder
claude "Read prompt.md and do exactly what it says. Ask me before deleting or overwriting anything."
```

</div>

### تحقّق
قبل الإرسال: هل في الطلب أرقام واضحة واسم لملف الناتج؟ هل يطلب عرض الأمر قبل تنفيذه؟ إذا لا، اطلب من ChatGPT إضافتها.

### تمرين إضافي
غيّر «My idea» في الطلب أعلاه إلى فكرتك أنت. ثم اطلب من ChatGPT: Rate my prompt out of 10 and tell me what is missing.

---

## 2. تعديل الفيديو
*Video editing with FFmpeg*

**المثال الجاهز:** [reel.mp4](media/reel.mp4) · المثال الجاهز: ريل عمودي ١٢ ثانية صنعه الوكيل بـ ffmpeg وحده: بطاقة عنوان، ثم الكرة، ثم المكعب بانتقال جانبي، وموسيقى Last Bell تحتها مع تلاشٍ.

### الفكرة
الفيديو سلسلة صور (إطارات) مع صوت. القص يحدد البداية والنهاية، والفلاتر (-vf) تغيّر الصورة، و(-af) تغيّر الصوت. لا نحتاج أن نحفظ الأوامر، لكن يجب أن نفهم ما كتبه الوكيل.

### سير الجزء
- الفكرة: FFmpeg برنامج بلا واجهة يعدّل الفيديو بالأوامر، والوكيل يكتب هذه الأوامر بدلاً منا: قص، تلاشي، ترجمة، تحويل إلى عمودي، تسريع.
- عرض حي: قص مقطع ٣٠ ثانية، تلاشٍ في البداية والنهاية، ترجمة محروقة، نسخة عمودية للريلز.
- تمرين: كل طالب يصنع ريل من فيديو الصف (قص + عنوان أو ترجمة + تسريع جزء).
- مراجعة: طالبان يعرضان الناتج والأمر الذي نفّذه الوكيل.

### التجهيز
- ثبّت FFmpeg: `winget install Gyan.FFmpeg`
- ملف الترجمة يجب أن يبدأ توقيته من بداية المقطع المقصوص.

### طلب العرض الحي

<div dir="ltr">

```text
In this folder take match.mp4. Cut from 0:12 to 0:42, add a 1-second fade in and fade out to picture and sound, burn in the subtitles from subs.srt, and export a 1080x1920 vertical version called reel.mp4. Show me the ffmpeg command before you run it, and never overwrite the original.
```

</div>

### طلب التمرين

<div dir="ltr">

```text
Make reel2.mp4 from class.mp4: keep 0:05 to 0:25, play the part from 0:15 to 0:20 at double speed, and put the title 'Our class' in white at the top for the first 3 seconds. Then tell me the final length.
```

</div>

### ما ينفّذه الوكيل تقريباً

<div dir="ltr">

```bash
ffmpeg -ss 00:00:12 -to 00:00:42 -i match.mp4 \
  -vf "crop=ih*9/16:ih,scale=1080:1920,subtitles=subs.srt,fade=t=in:d=1,fade=t=out:st=29:d=1" \
  -af "afade=t=in:d=1,afade=t=out:st=29:d=1" \
  -c:v libx264 -crf 20 reel.mp4
```

</div>

### تحقّق
شاهد الناتج كاملاً: هل يبدأ عند الثانية ١٢؟ هل الترجمة في وقتها؟ هل الوجه داخل الإطار العمودي أم مقصوص؟ اطلب تصحيح ما تراه خطأ.

### تمرين إضافي
اطلب من الوكيل أن يشرح كل جزء من الأمر بالعربية، ثم غيّر رقماً واحداً بنفسك (مثلاً مدة التلاشي) وأعد التنفيذ.

---

## 3. أنيميشن ثنائي الأبعاد
*2D animation from code*

**المثال الجاهز:** [ball.mp4](media/ball.mp4) · المثال الجاهز: ١٥٠ إطاراً رسمها Python. لاحظ انضغاط الكرة عند الأرض وصِغَر الظل كلما ارتفعت.

### الفكرة
نستخدم مبادئ الرسوم المتحركة: **الانضغاط والتمدد** (الكرة تتسطح عند الارتطام)، و**التسارع والتباطؤ** (الحركة لا تكون بسرعة ثابتة). الوكيل يكتب برنامج Python يرسم الإطارات بمكتبة Pillow، ثم يجمعها ffmpeg في فيديو. طريقة أخرى: صفحة HTML/CSS متحركة تُحوَّل إلى فيديو بأداة HyperFrames.

### سير الجزء
- الفكرة: الأنيميشن = صور متتالية. ٣٠ إطاراً في الثانية × ٥ ثوانٍ = ١٥٠ صورة. الوكيل يرسم كل صورة بالكود ثم يجمعها في فيديو.
- عرض حي: كرة حمراء تسقط، تنضغط عند الأرض، وتقفز مرتين.
- تمرين: عنوان متحرك باسم الطالب أو شعار المدرسة (يظهر، يكبر، يختفي).
- عرض أفضل ثلاثة أعمال.

### التجهيز
- `pip install pillow`
- مجلد فارغ اسمه `frames`.

### طلب العرض الحي

<div dir="ltr">

```text
Make a 5-second 2D animation, 1080x1080 at 30 fps: a red ball falls onto a grey floor, squashes when it hits, and bounces twice before it stops. Draw every frame with Python and Pillow into frames/, then join them into ball.mp4 with ffmpeg. Show me frames 1, 40 and 150 so I can check them.
```

</div>

### طلب التمرين

<div dir="ltr">

```text
Make a 4-second title animation, 1920x1080 at 30 fps, on a dark blue background: my name appears letter by letter, grows a little, holds for one second, then fades out. Save it as title.mp4 and show me three frames from it.
```

</div>

### آخر خطوة: جمع الإطارات

<div dir="ltr">

```bash
ffmpeg -framerate 30 -i frames/frame_%04d.png -c:v libx264 -pix_fmt yuv420p ball.mp4
```

</div>

### تحقّق
افتح الإطارات الثلاثة: هل الكرة على الأرض فعلاً في إطار الارتطام؟ هل تنضغط أفقياً؟ هل الفيديو ٥ ثوانٍ؟

### تمرين إضافي
اجعل الكرة تترك ظلاً على الأرض يصغر كلما ارتفعت. اكتب الطلب بنفسك.

---

## 4. صنع الموسيقى في LMMS
*Music: the agent writes an LMMS project*

**المثال الجاهز:** [last_bell.mp3](media/last_bell.mp3) · المثال الجاهز: «Last Bell»، أغنية أصلية دقيقتان: بيانو وحيد، ثم كمان وتشيلو، وكورال مقطّع، وطبول. كتب الوكيل مشروع LMMS كاملاً (١٦ مساراً) ثم صدّره صوتاً.

### الفكرة
**LMMS** برنامج موسيقى مجاني يشبه FL Studio: مسارات، Piano Roll، آلات وطبول جاهزة. وميزته لنا أن ملف مشروعه (‎.mmp) **نص XML عادي**، فيستطيع الوكيل أن يكتب المشروع كاملاً: الآلات، والطبول، والنوتات، والسرعة. أما مشروع FL Studio (‎.flp) فصيغة مغلقة لا يكتبها الوكيل.

يستطيع الوكيل أيضاً أن يطلب من LMMS تحويل المشروع إلى صوت من سطر الأوامر، فيسمع الطالب النتيجة ويعدّلها في البرنامج. والموسيقى التي نصنعها هكذا ملكنا، فلا مشكلة حقوق كما في أغاني الآخرين.

### سير الجزء
- الفكرة: كل نغمة رقم (48 = دو الوسطى في LMMS)، والسرعة تقاس بـ BPM، والأغنية طبقات: لحن + باص + طبول. الوكيل يكتبها كقوائم أرقام.
- عرض حي: الوكيل يكتب make_lmms.py فيصنع مشروع song.mmp فيه ٥ مسارات، نفتحه في LMMS ونسمعه ونعدّل نغمة في Piano Roll، ثم نصدّر song.wav.
- تمرين: كل طالب يطلب مزاجاً مختلفاً (حزين، سريع، هادئ)، يفتح مشروعه في LMMS ويغيّر آلة أو نغمة بيده.
- نستمع لثلاثة أعمال.

### التجهيز
- ثبّت LMMS (مجاني، Windows وMac وLinux): `winget install LMMS.LMMS`
- لا يحتاج الكود أي مكتبة: Python وحده يكفي.
- في LMMS: Project ← Open ثم اختر `song.mmp`. انقر مرتين على مقطع المسار لفتح Piano Roll وتعديل النوتات، ثم Project ← Export لحفظ WAV أو MP3.

### طلب العرض الحي

<div dir="ltr">

```text
Write a Python script make_lmms.py, using only the standard library, that writes song.mmp: an LMMS 1.2 project at 100 BPM, 8 bars in 4/4. Tracks: Melody (TripleOscillator, square wave) with a happy 2-bar tune in C major that repeats; Bass (TripleOscillator, triangle wave) with long notes; Kick, Snare and Hi-hat using AudioFileProcessor with LMMS's own samples drums/kick01.ogg, drums/snare01.ogg and drums/hihat_closed01.ogg. Kick on every beat, snare on beats 2 and 4, hi-hat on every off-beat. Keep the notes in lists at the top so I can edit them. Then render it with LMMS from the command line (lmms -r song.mmp -o song.wav -f wav) and tell me the length.
```

</div>

### طلب التمرين

<div dir="ltr">

```text
Change make_lmms.py to a sad mood: A minor, 75 BPM, a slower melody with longer notes, a sine wave instead of square, and no hi-hat. Save it as sad.mmp and render sad.wav.
```

</div>

### طلب الدمج تحت الريل

<div dir="ltr">

```text
Mix song.wav under reel.mp4: loop the music if it is shorter than the video, set it to 30% volume, fade it out over the last 2 seconds, keep the original sound, and save reel_music.mp4. Show me the ffmpeg command first.
```

</div>

### أعلى make_lmms.py: الجزء الذي يعدّله الطالب (مجرَّب)

<div dir="ltr">

```bash
BPM = 100
BARS = 8                  # 4/4 time, so 8 bars = 32 beats
# (note, start beat, length in beats) - LMMS: 48 = middle C, 57 = A 440 Hz
MELODY = [(60,0,1),(64,1,1),(67,2,1),(64,3,1),(65,4,1),(69,5,1),(67,6,2)]
BASS   = [(36,0,2),(41,4,2),(43,6,2)]
KICK   = [(57,b,0.5) for b in range(8)]        # every beat
HIHAT  = [(57,b+0.5,0.25) for b in range(8)]   # every off-beat
SNARE  = [(57,b,0.5) for b in (1,3,5,7)]       # beats 2 and 4

# render without opening the window:
# lmms -r song.mmp -o song.wav -f wav
```

</div>

### تحقّق
افتح song.mmp في LMMS: هل ظهرت خمسة مسارات (Melody وBass وKick وSnare وHi-hat)؟ اضغط Play: هل الطبول على الإيقاع؟ هل المدة نحو ١٩ ثانية (٣٢ نبضة بسرعة ١٠٠) مع ذيل صوت قصير؟

### تمرين إضافي
في LMMS نفسه: غيّر آلة Melody إلى آلة أخرى من قائمة Instrument plugins، أو اسحب صوتاً من قائمة My samples إلى مسار جديد، ثم صدّر النسخة الجديدة.

---

## 5. أنيميشن ثلاثي الأبعاد
*3D animation in Blender*

**المثال الجاهز:** [cube.mp4](media/cube.mp4) · المثال الجاهز: Blender صيّره وحده بأمر blender -b: المكعب ينحني، يقفز ويدور، ثم ينضغط عند الهبوط.

### الفكرة
Blender برنامج مجاني للمجسمات والأنيميشن. إضافة blender-mcp تفتح «باباً» يستطيع الوكيل من خلاله تشغيل كود Python (bpy) داخل Blender: يضيف أجساماً، يضع المفاتيح، ويأخذ لقطة ليرى النتيجة بنفسه.

### سير الجزء
- الفكرة: في 3D لا نرسم كل إطار، بل نضع «مفاتيح» (Keyframes): الموقع في الإطار ١ والموقع في الإطار ٢٤، والبرنامج يملأ ما بينهما.
- عرض حي على جهاز المدرّس: الوكيل يتحكم بـ Blender عبر blender-mcp، يضيف مكعباً وكاميرا وضوءاً، ويجعله يقفز ويدور.
- تمرين جماعي: الطلاب يقترحون تعديلاً (لون، ارتفاع، دوران)، يكتبونه كطلب، والمدرّس ينفّذه أمامهم.

### التجهيز
- Blender مثبت، وإضافة blender-mcp مفعّلة ومتصلة (المنفذ 9876).
- في Claude Code يظهر خادم `blender` ضمن أوامر `/mcp`.
- جهاز واحد يكفي: هذا الجزء عرض جماعي.

### طلب العرض الحي

<div dir="ltr">

```text
In Blender, clear the scene, add a cube resting on a floor plane, a camera looking at it, and a sun light. Animate the cube: it jumps 2 m up and turns 360 degrees between frame 1 and frame 24, then lands at frame 48. Use 24 fps and frames 1 to 72. Then show me a look at frame 24.
```

</div>

### طلب الطلاب (مثال)

<div dir="ltr">

```text
Make the cube orange, make the jump 3 m high, and add a squash on landing at frame 48. Show me frames 24 and 48.
```

</div>

### ما يكتبه الوكيل داخل Blender (جزء)

<div dir="ltr">

```bash
import bpy, math
cube = bpy.data.objects["Cube"]
cube.location.z = 1
cube.keyframe_insert("location", frame=1)
cube.keyframe_insert("rotation_euler", frame=1)
cube.location.z = 3
cube.rotation_euler.z = math.radians(360)
cube.keyframe_insert("location", frame=24)
cube.keyframe_insert("rotation_euler", frame=24)
cube.location.z = 1
cube.keyframe_insert("location", frame=48)
```

</div>

### تحقّق
اضغط تشغيل في Blender: هل يهبط المكعب على الأرض لا داخلها؟ هل الكاميرا تراه طوال الحركة؟ للتصدير: `blender -b scene.blend -a`.

### تمرين إضافي
في البيت: اطلب من الوكيل أن يجعل الكاميرا تدور حول المكعب دورة كاملة خلال الأنيميشن.

---

## 6. فيلم قصة بشخصيات Roblox
*A Roblox-style story video with a Claude skill*

**المثال الجاهز:** [shadows.mp4](media/shadows.mp4) · المثال الجاهز: «Shadows Leave At Sunset»، فيلم قصير دقيقتان و١٦ ثانية بشخصيات Roblox مكعّبة: ٨٠ لقطة، راوٍ بصوت مجاني، ترجمة كلمة بكلمة، ومؤثرات صوتية. الراوي نسخة من أفاتار Roblox الحقيقي klady2019. صنعه الوكيل بمهارة blocky-3d-story-video.

### الفكرة
الفيلم لا يُصنع داخل Roblox Studio. المهارة تبني «استوديو» صغيراً على الجهاز: محرك Three.js يرسم شخصيات وأماكن بأسلوب Roblox، وRemotion يحوّلها إلى فيديو. الوكيل يكتب ملف القصة (من يقف أين، الكاميرا، تعابير الوجه، المؤثرات) ثم يصيّره ويفحص الإطارات بنفسه.

**المراحل:** ١) خمسة عناوين تختار منها ✋ ٢) نص نحو ٤٣٠ كلمة بجمل قصيرة ✋ ٣) صوت الراوي (edge-tts مجاناً، أو ElevenLabs بمفتاح) ✋ ٤) الشخصيات: ورقة ألوان ووجوه، ويمكن نسخ أفاتارك من Roblox ✋ ٥) لوحة القصة: صورة لكل لقطة مع درجة تشابه بالأسلوب ✋ ٦) المؤثرات الصوتية ٧) الإخراج ثم فحص التوقيت والترجمة.

### سير الجزء
- الفكرة: مهارة blocky-3d-story-video خط إنتاج بمراحل: عنوان، نص، صوت، شخصيات، لوحة قصة، صوتيات، إخراج، فحص. عند كل علامة ✋ يتوقف الوكيل وينتظر موافقتك.
- عرض حي: نشاهد الفيلم الجاهز، ثم نمرّ على مراحله: العناوين الخمسة، النص، صوت edge-tts، ورقة الشخصيات مع أفاتار klady2019، ولوحة القصة.
- تمرين: كل مجموعة تكتب فكرة قصة، وتطلب ٥ عناوين ثم النص ثم ورقة الشخصيات بأفاتار أحد أفرادها. الإخراج الكامل في البيت لأنه يأخذ ربع ساعة.
- حدود الطريقة: الأفاتار الحقيقي لا يُصدَّر، الوجوه بسيطة، وحقوق الملابس المشهورة.

### التجهيز
- المهارة مجانية: حمّلها من Google Drive: [Roblox Animation.zip](https://drive.google.com/file/d/1bcdeCoJg6jEf2WQVgZQWqNUSmL-8uYmR/view). فكّها داخل `.claude/skills/`.
- Node.js وPython وFFmpeg مثبّتة (مهارة التجهيز تثبّتها). الوكيل ينشئ مجلد الاستوديو ويثبّت مكتباته (npm وvenv) في أول مرة.
- اسم مستخدم Roblox إذا أردت أن يكون أفاتارك هو الراوي.
- الإخراج الكامل ١٠–٢٠ دقيقة حسب الجهاز، ومساحة نحو ٢ GB.

### طلب البداية

<div dir="ltr">

```text
Use the blocky-3d-story-video skill. I want a 2-minute first-person story video about a world where your shadow leaves at sunset, and the narrator's shadow is the only one too scared to go. Give me 5 title ideas and stop.
```

</div>

### طلب الصوت والشخصيات

<div dir="ltr">

```text
Write the script for title 1 and stop for my approval. Then use the free edge-tts voice instead of ElevenLabs. For the cast, make my Roblox avatar the narrator: my username is ____. Copy its skin colour, hat, jacket and pants into the cast and show me the cast sheet.
```

</div>

### طلب لوحة القصة والإخراج

<div dir="ltr">

```text
Build the storyboard, show me the sheet and the style scores, and fix any shot where the camera is blocked or a character is hard to see. After I approve, mix the sound effects, render the final video and check that the cuts and captions are on time.
```

</div>

### ما ينفّذه الوكيل تقريباً (مختصر)

<div dir="ltr">

```bash
# the studio folder the skill builds (Node.js + Python)
cd blocky-studio

# 1) script check: length, sentence rhythm, the turn
.venv/Scripts/python scripts/script_check.py projects/shadows/script.txt

# 2) free voice with edge-tts, then word timings for captions
python -m edge_tts --voice en-US-BrianMultilingualNeural --rate=+12% -f projects/shadows/script.txt --write-media projects/shadows/audio/narration.mp3
.venv/Scripts/python scripts/align.py projects/shadows/audio/narration.wav

# 3) shots + storyboard sheet (one still per shot)
npx tsx scripts/build-video.ts projects/shadows
npx tsx scripts/storyboard.ts projects/shadows

# 4) sound effects mix, then the final render (about 15 min)
.venv/Scripts/python scripts/mix_audio.py ...
npx remotion render src/index.ts Final out/shadows.mp4 --props=projects/shadows/final.json
```

</div>

### تحقّق
شاهد الفيلم كاملاً: هل الترجمة تطابق الصوت؟ هل تتحرك الأفواه وترمش العيون؟ هل الكاميرا محجوبة في أي لقطة؟ افتح لوحة القصة واطلب إصلاح لقطة بعينها بذكر رقمها، بدل إعادة الفيلم كله.

### تمرين إضافي
**حدود الطريقة:** ملف أفاتار Roblox الحقيقي لا يُصدَّر، لأن Studio يمنع تصدير ملابس وقبعات المتجر (Marketplace)، ووجهه صورة ثابتة لا تتكلم. لذلك ينسخ الوكيل ألوانه وشكله إلى شخصية مكعّبة. الملابس المأخوذة من شخصيات مشهورة قد تسبب مشكلة حقوق إذا نُشر الفيديو. لا حركات معقدة مثل الشقلبة.

---

## الواجب
اجمع ما صنعته اليوم في فيديو واحد عمودي 1080×1920: عنوان 2D متحرك (٣ ثوانٍ)، ثم مقطع مقصوص من فيديو (٥ ثوانٍ)، ثم لقطة من Blender (٤ ثوانٍ)، ثم ٣ ثوانٍ من فيلم قصتك بشخصيات Roblox (أو من لوحة القصة إذا لم يكتمل الإخراج)، وتحتها كلها موسيقى من تأليفك صدّرتها من LMMS. اطلب من الوكيل دمجها بأمر ffmpeg، واكتب في ورقة الأوامر التي استخدمتها وخطأً واحداً صحّحته بنفسك.

</div>
