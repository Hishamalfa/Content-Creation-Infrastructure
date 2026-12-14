# Visuals: الصور والجرافيك

المجلد ده لتوليد الصور، شيل الخلفية، معالجة الصور، وكتابة نص عربي عليها.

## الأدوات

| الأداة | بتعمل إيه | الرخصة | محلي ولا API | الرابط |
|---|---|---|---|---|
| ComfyUI | واجهة عقدية لتوليد الصور محلياً (Stable Diffusion وغيرها) | GPL-3.0 | محلي | https://github.com/comfyanonymous/ComfyUI |
| InvokeAI | واجهة توليد صور محلية أسهل في الاستخدام | Apache-2.0 | محلي | https://github.com/invoke-ai/InvokeAI |
| diffusers | مكتبة بايثون لتوليد الصور برمجياً (القوالب بتستخدمها) | Apache-2.0 | محلي | https://github.com/huggingface/diffusers |
| rembg | شيل خلفية الصور (بيستخدمه القالب) | MIT | محلي | https://github.com/danielgatis/rembg |
| Pillow | تعديل الصور والكتابة عليها من بايثون | HPND (رخصة متساهلة) | محلي | https://github.com/python-pillow/Pillow |
| python-arabic-reshaper | بيظبط وصل الحروف العربية قبل الرسم على الصورة | MIT | محلي | https://github.com/mpcabd/python-arabic-reshaper |
| python-bidi | بيظبط اتجاه النص العربي من اليمين للشمال | LGPL-3.0 | محلي | https://github.com/MeirKriheli/python-bidi |
| OpenCV | معالجة صور وفيديو: قص، فلاتر، تحليل | Apache-2.0 | محلي | https://github.com/opencv/opencv |
| CairoSVG | تحويل ملفات SVG لصور نقطية | LGPL-3.0 | محلي | https://github.com/Kozea/CairoSVG |
| Matplotlib | رسم الجرافات والشرائح البيانية | PSF | محلي | https://github.com/matplotlib/matplotlib |
| Upscayl | تكبير الصور بجودة عالية (برنامج بواجهة) | AGPL-3.0 | محلي | https://github.com/upscayl/upscayl |
| Tesseract | استخراج نص من الصور (OCR) ويدعم العربي | Apache-2.0 | محلي | https://github.com/tesseract-ocr/tesseract |

## القوالب

- `01_generate_image.py`: توليد صورة من وصف نصي بمكتبة diffusers.
- `02_remove_background.py`: شيل الخلفية من صورة أو مجلد صور.
- `03_arabic_text_on_image.py`: كتابة نص عربي على صورة بشكل صحيح.
- `04_resize_for_platforms.py`: تجهيز الصورة بثلاث مقاسات (ريلز، مربع، يوتيوب).

## التشغيل

```bash
pip install rembg pillow arabic-reshaper python-bidi

# شيل الخلفية
python3 Visuals/02_remove_background.py "Visuals/output/product.jpg"

# نص عربي على صورة
python3 Visuals/03_arabic_text_on_image.py "Visuals/output/product_nobg.png" \
  --text "صمام ضغط 12 بار" --out Visuals/output/thumb.png --font "Cairo-Bold.ttf"

# مقاسات المنصات
python3 Visuals/04_resize_for_platforms.py "Visuals/output/thumb.png"
```

## ملاحظة مهمة عن العربي في الصور (اتأكدنا منها بالتجربة)

لو رسمت نص عربي بـ Pillow على طول، الحروف بتطلع مقطّعة ومقلوبة. القالب
`03_arabic_text_on_image.py` بيحل المشكلة بطريقتين حسب نسخة Pillow عندك:

- **لو Pillow عندك فيه Raqm** (ده الطبيعي في نسخ pip الحديثة): النص بيتشكّل من الخط نفسه،
  وأي خط عربي حديث بيشتغل. السكريبت بيطبع لك إنه استخدم الطريقة دي.
- **لو مفيش Raqm**: بيستخدم `arabic-reshaper` و `python-bidi`، ودول بيشتغلوا صح مع الخطوط
  اللي فيها أشكال الحروف الموصولة (زي Amiri). مع خط مودرن مفيهوش الأشكال دي، الحروف
  بتطلع مقطّعة، ولازم تجرب خط تاني.

اللي اتجرب فعلاً وطلع صح: `Tajawal-Bold.ttf` (بـ Raqm) و `Amiri-Regular.ttf` (بالطريقتين).
ملف `Cairo` المتغيّر (variable font) طلع مقطّع في Pillow، فلو هتستخدم Cairo نزّل نسخة ثابتة.
الخطوط دي كلها مجانية برخصة OFL من Google Fonts. **ابص على الصورة بعد الرسم دايماً**،
لأن المشكلة دي بتتوقف على الخط نفسه.
