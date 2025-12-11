# استخدم صورة أساسية من بايثون
FROM python:3.10-slim

# قم بتعيين دليل العمل داخل الحاوية
WORKDIR /app

# نسخ ملف متطلبات المكتبات وتثبيتها
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# نسخ باقي ملفات المشروع إلى دليل العمل
COPY . .

# أمر التشغيل: استخدم متغير البيئة PORT الذي يوفره HF
CMD python bot.python