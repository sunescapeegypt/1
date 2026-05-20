# 📚 دليل العمل - مشروع المقالات متعددة اللغات

## 🎯 الهدف النهائي
إنشاء 32 صفحة مقالة سياحية بـ 4 لغات (32 × 4 = 128 صفحة إجمالي)

---

## 📁 البنية الحالية

```
/c/Users/moham/OneDrive/Desktop/1-main/
├── index.html                          (الرئيسية)
├── sitemap.xml                         (خريطة الموقع - محدثة)
├── ARTICLES_SUMMARY.md                 (ملخص الإنجازات)
├── GUIDE.md
├── README.md
├── articles/
│   ├── README.md                       (دليل المقالات)
│   ├── ARTICLE_TEMPLATE.md             (نموذج المقالة)
│   ├── articles-ar.html                ✅ قائمة المقالات العربية
│   ├── articles-en.html                ✅ قائمة المقالات الإنجليزية
│   ├── articles-fr.html                ✅ قائمة المقالات الفرنسية
│   ├── articles-de.html                ✅ قائمة المقالات الألمانية
│   │
│   ├── ar/                             (المقالات بالعربية)
│   │   └── alexandria.html             ✅ الإسكندرية
│   │
│   ├── en/                             (المقالات بالإنجليزية)
│   │   └── alexandria.html             ✅ Alexandria
│   │
│   ├── fr/                             (المقالات بالفرنسية)
│   │   └── alexandria.html             ✅ Alexandrie
│   │
│   └── de/                             (المقالات بالألمانية)
│       └── alexandria.html             ✅ Alexandria
│
└── assets/
    └── images/                         (مجلد الصور - مستقبلي)
```

---

## 📝 المقالات المتبقية (28 مقالة)

### مجموعة 1: الغردقة - Hurghada
```
- /articles/ar/hurghada.html          ⏳ ينتظر الإنشاء
- /articles/en/hurghada.html          ⏳ ينتظر الإنشاء
- /articles/fr/hurghada.html          ⏳ ينتظر الإنشاء
- /articles/de/hurghada.html          ⏳ ينتظر الإنشاء
```

### مجموعة 2: العين السخنة - Ain Sokhna
```
- /articles/ar/ain-sokhna.html        ⏳ ينتظر الإنشاء
- /articles/en/ain-sokhna.html        ⏳ ينتظر الإنشاء
- /articles/fr/ain-sokhna.html        ⏳ ينتظر الإنشاء
- /articles/de/ain-sokhna.html        ⏳ ينتظر الإنشاء
```

### مجموعة 3: العريش - Arish
```
- /articles/ar/arish.html             ⏳ ينتظر الإنشاء
- /articles/en/arish.html             ⏳ ينتظر الإنشاء
- /articles/fr/arish.html             ⏳ ينتظر الإنشاء
- /articles/de/arish.html             ⏳ ينتظر الإنشاء
```

### مجموعة 4: سيناء - Sinai
```
- /articles/ar/sinai.html             ⏳ ينتظر الإنشاء
- /articles/en/sinai.html             ⏳ ينتظر الإنشاء
- /articles/fr/sinai.html             ⏳ ينتظر الإنشاء
- /articles/de/sinai.html             ⏳ ينتظر الإنشاء
```

### مجموعة 5: وادي الريان - Wadi Rayan
```
- /articles/ar/wadi-rayan.html        ⏳ ينتظر الإنشاء
- /articles/en/wadi-rayan.html        ⏳ ينتظر الإنشاء
- /articles/fr/wadi-rayan.html        ⏳ ينتظر الإنشاء
- /articles/de/wadi-rayan.html        ⏳ ينتظر الإنشاء
```

### مجموعة 6: الصين - China
```
- /articles/ar/china.html             ⏳ ينتظر الإنشاء
- /articles/en/china.html             ⏳ ينتظر الإنشاء
- /articles/fr/china.html             ⏳ ينتظر الإنشاء
- /articles/de/china.html             ⏳ ينتظر الإنشاء
```

### مجموعة 7: ماليزيا - Malaysia
```
- /articles/ar/malaysia.html          ⏳ ينتظر الإنشاء
- /articles/en/malaysia.html          ⏳ ينتظر الإنشاء
- /articles/fr/malaysia.html          ⏳ ينتظر الإنشاء
- /articles/de/malaysia.html          ⏳ ينتظر الإنشاء
```

---

## 🔧 كيفية إنشاء مقالة جديدة؟

### الخطوة 1: نسخ ملف الإسكندرية
```
اختر أي نسخة من الإسكندرية (AR/EN/FR/DE)
انسخ المحتوى الكامل
```

### الخطوة 2: التعديلات المطلوبة
```
1. غيّر العنوان الرئيسي
2. غيّر Meta Description
3. غيّر الكلمات المفتاحية
4. غيّر رابط الصورة
5. غيّر محتوى المقالة
6. غيّر السعر والعروض
7. غيّر روابط Breadcrumb
8. غيّر JSON-LD structured data
```

### الخطوة 3: حفظ الملف
```
اسم الملف: [article-name-in-english].html
الموقع: /articles/[lang]/[article-name].html

أمثلة:
/articles/ar/hurghada.html
/articles/en/hurghada.html
/articles/fr/hurghada.html
/articles/de/hurghada.html
```

---

## 📋 قائمة التحقق قبل النشر

### SEO Checklist:
- [ ] Title Tag محسّن بـ 50-60 حرف
- [ ] Meta Description مكتوب (150-160 حرف)
- [ ] Keywords محسّنة (5-10 كلمات)
- [ ] JSON-LD صحيح بدون أخطاء
- [ ] Open Graph Tags متكاملة
- [ ] Hreflang مضافة (للنسخ المتعددة)

### Content Checklist:
- [ ] العنوان الرئيسي واضح وجذاب
- [ ] المقدمة شيقة
- [ ] المحتوى منظم بـ H2 و H3
- [ ] النقاط مرقمة وواضحة
- [ ] Highlight boxes مناسبة
- [ ] عرض الخدمة مفصل ومقنع
- [ ] الأسعار والعروض محدثة

### Technical Checklist:
- [ ] جميع الروابط تعمل بشكل صحيح
- [ ] الصور تحمل بسرعة
- [ ] المظهر متجاوب على الهواتف
- [ ] لا توجد أخطاء JavaScript
- [ ] الترجمة دقيقة وسليمة

### Social Media Checklist:
- [ ] أزرار المشاركة تعمل
- [ ] الصورة تظهر في المشاركات
- [ ] الوصف ينسخ صحيحاً
- [ ] WhatsApp Share يعمل

---

## 🌐 روابط مهمة

### الرابط الأساسي للموقع:
```
https://sunescape-egypt.com
```

### روابط قوائم المقالات:
```
العربية:   https://sunescape-egypt.com/articles/articles-ar.html
English:   https://sunescape-egypt.com/articles/articles-en.html
Français:  https://sunescape-egypt.com/articles/articles-fr.html
Deutsch:   https://sunescape-egypt.com/articles/articles-de.html
```

### رابط مقالة نموذج (الإسكندرية):
```
Arabic:    https://sunescape-egypt.com/articles/ar/alexandria.html
English:   https://sunescape-egypt.com/articles/en/alexandria.html
Français:  https://sunescape-egypt.com/articles/fr/alexandria.html
Deutsch:   https://sunescape-egypt.com/articles/de/alexandria.html
```

---

## 🎨 معايير التصميم

### الألوان:
```
Primary Gold:   #D4AF37
Dark Background: #0f172a
White Text:     #ffffff
WhatsApp Green: #25D366
```

### الخطوط:
```
عربي:           Cairo (Google Fonts)
إنجليزي:        Poppins (Google Fonts)
```

### Spacing:
```
Header Padding:    15px 0
Container Padding: 0 20px
Section Padding:   40px 0
Card Gap:          30px
```

---

## 📸 صور Unsplash للمقالات

### الروابط المستخدمة:

#### الإسكندرية (مكتملة ✅):
```
https://images.unsplash.com/photo-1569084758237-b43f6ab2e1d5?q=80&w=1200&h=400&fit=crop
```

#### الغردقة (قريباً):
```
https://images.unsplash.com/photo-1544551763-46a013bb70d5?q=80&w=1200&h=400&fit=crop
```

#### العين السخنة (قريباً):
```
https://images.unsplash.com/photo-1540541338287-41700207dee6?q=80&w=1200&h=400&fit=crop
```

#### العريش (قريباً):
```
https://images.unsplash.com/photo-1507525428034-b723cf961d3e?q=80&w=1200&h=400&fit=crop
```

#### سيناء (قريباً):
```
https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?q=80&w=1200&h=400&fit=crop
```

#### وادي الريان (قريباً):
```
https://images.unsplash.com/photo-1506905925346-21bda4d32df4?q=80&w=1200&h=400&fit=crop
```

#### الصين (قريباً):
```
https://images.unsplash.com/photo-1508804185872-d7badad00f7d?q=80&w=1200&h=400&fit=crop
```

#### ماليزيا (قريباً):
```
https://images.unsplash.com/photo-1525625293386-3f8f99389edd?q=80&w=1200&h=400&fit=crop
```

---

## ✍️ أمثلة المحتوى

### عنوان Meta Title مثالي:
```
"الغردقة: جنة الغوص على ساحل البحر الأحمر | أفضل رحلة 2026 | Sun Escape Egypt"
الطول: 85 حرف (مثالي)
```

### Meta Description مثالي:
```
"استكشف جمال الغردقة مع Sun Escape Egypt: شعاب مرجانية، غوص، سفاري. باقة 3 أيام من 2200 جنيه. احجز الآن!"
الطول: 155 حرف (مثالي)
```

### مثال كلمات مفتاحية:
```
رحلة الغردقة, الغوص في الغردقة, جزيرة الجفتون, سفاري الغردقة, منتجعات الغردقة
```

---

## 🚀 أولويات الإنجاز

### Phase 1: الأساسيات (الأسبوع الأول)
- [ ] إنشاء 4 مقالات الغردقة
- [ ] إنشاء 4 مقالات العين السخنة
- [ ] مراجعة وتصحيح

### Phase 2: المتابعة (الأسبوع الثاني)
- [ ] إنشاء 4 مقالات العريش
- [ ] إنشاء 4 مقالات سيناء
- [ ] مراجعة وتحسين

### Phase 3: التكملة (الأسبوع الثالث)
- [ ] إنشاء 4 مقالات وادي الريان
- [ ] إنشاء 4 مقالات الصين
- [ ] إنشاء 4 مقالات ماليزيا
- [ ] مراجعة شاملة

### Phase 4: التحسينات (الأسبوع الرابع)
- [ ] إضافة صور عالية الجودة
- [ ] روابط داخلية متقدمة
- [ ] نموذج حجز متكامل
- [ ] تحليلات وتتبع

---

## 💡 نصائح عملية

### للترجمة الأفضل:
1. ترجم من العربية الأصلية
2. حسّن الصياغة لتناسب كل لغة
3. راعِ الاختلافات الثقافية
4. تحقق من الأسعار والعملات

### لتحسين SEO:
1. استخدم الكلمات المفتاحية بطبيعية
2. أضف روابط داخلية مناسبة
3. اكتب Meta Tags جذابة
4. احرص على محتوى فريد

### للجودة العالية:
1. تحقق من جميع الروابط
2. اختبر على أجهزة مختلفة
3. اطلب مراجعة من متخصص
4. استمع لتعليقات المستخدمين

---

## 📞 المراجع

- [SEO Guide](https://developers.google.com/search/docs)
- [Open Graph Protocol](https://ogp.me/)
- [JSON-LD Documentation](https://json-ld.org/)
- [Unsplash API](https://unsplash.com/api)

---

**آخر تحديث:** 18 مايو 2026
**الحالة:** جاهز للعمل المستمر