import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

# ==========================================================
# 🛑🛑 الخطوة 1: الصق التوكن الخاص بك هنا بين علامتي التنصيص
# ==========================================================
TOKEN = "8553678268:AAF9Zd9W6vgKQJOJwuL4Z5Q-rocQ6FbMHcY" 
# ==========================================================

# تهيئة تسجيل الأخطاء (لتسهيل عملية التصحيح)
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# دالة الاستجابة لأمر /start
async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """ترسل رسالة ترحيب عندما يقوم المستخدم بإرسال الأمر /start."""
    user = update.effective_user
    # الرد برسالة HTML (للسماح بالتنسيق مثل الخط الغامق)
    await update.message.reply_html(
        f"أهلاً بك يا <b>{user.mention_html()}</b>! 👋\n"
        "أنا بوت مساعدتك للدراسة. الآن أنا جاهز لتنفيذ أمر <b>/start</b> فقط.\n"
        "لنبدأ في إضافة وظائف مفيدة للدراسة قريبًا!"
    )

def main() -> None:
    """تجهيز وتشغيل البوت."""
    
    # التحقق من أن التوكن تم وضعه بشكل صحيح
    if TOKEN == "الصق_توكن_البوت_الخاص_بك_هنا_في_هذا_المكان" or not TOKEN:
        logger.error("خطأ: لم يتم وضع التوكن. يرجى استبدال النص بـ التوكن الحقيقي.")
        return

    # إنشاء التطبيق وتمرير التوكن
    application = Application.builder().token(TOKEN).build()

    # ربط دالة start_command بأمر /start
    application.add_handler(CommandHandler("start", start_command))

    # تشغيل البوت والبدء في تلقي الرسائل
    logger.info("تم بدء تشغيل البوت بنجاح. البوت جاهز للاستخدام.")
    application.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == '__main__':
    main()

