import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, MessageHandler, CallbackQueryHandler, ContextTypes, filters

# استخدم Environment Variable للتوكن
TOKEN = os.environ.get("TOKEN")

# بيانات المواد والدروس كما هي تمامًا
materials = {
    "Analyse": {
        "Limites et continuité": "BQACAgQAAxkBAAIBK2m8Ql5Il5QsCRDwBvNvUrBvaq7TAAKAHgAC1fbpUQy-_rBHHHvCOgQ",
        "Continuité et dérivabilité": "BQACAgQAAxkBAAIBLWm8QmtLd1BJxdVT5-P8BesYraxrAAKBHgAC1fbpUd3SEqzQ9PKwOgQ",
        "Dérivabilité": "BQACAgQAAxkBAAIBL2m8QoPi8hbpYuhls0pwCy-2wXOYAAKCHgAC1fbpUe3UbhehoPbtOgQ",
        "Série+micro+examen": {
            "Série 3": "BQACAgQAAxkBAAIBMWm8QorwqV7u9IsUAAHZXNAX1nrD4QACgx4AAtX26VF2FWMo0xHAAAE6BA",
            "Solution 3": "BQACAgQAAxkBAAIBM2m8Qpvl0IeX35KW9yHUkOn_isXRAAKFHgAC1fbpUX4Gq6FUdW1GOgQ",
            "Série 4": "BQACAgQAAxkBAAIBNGm8Qp16qNu6gPq51hvkeJvM0VFeAAKGHgAC1fbpURacJuWziST2OgQ",
            "Solution 4": "BQACAgQAAxkBAAIBN2m8QsNmQcgAAb6TKn1hWviFx-RhTAACiR4AAtX26VGXDevZ1AeR4zoE",
            "Série 5": "BQACAgQAAxkBAAIBOGm8QsT0ZwMmQF_JedsBXkBA6u4QAAKKHgAC1fbpUaQdr5i1OXu4OgQ",
            "Solution 5": "BQACAgQAAxkBAAIBOWm8Qtuv7r9Xu8BKz_6kuNkyZ6nVAAKLHgAC1fbpUbE-5Op8oLCNOgQ",
            "Micro s2": "BQACAgQAAxkBAAIBOmm8Qtuo1UmDs2ySeO45EUEhpYqQAAKMHgAC1fbpUSq3Cdcb43rjOgQ",
            "Corrigé micro s2": "BQACAgQAAxkBAAIBO2m8QtsbPJTh_aVgMKCLy0xmhqAuAAKNHgAC1fbpUau_Q_p_9LM9OgQ",
            "micro": "BQACAgQAAxkBAAIBPGm8Qtvrw8_M77NV6yk6D4tJijMdAAKOHgAC1fbpURER0oK2T6JLOgQ",
            "Examen s2": "BQACAgQAAxkBAAIBPWm8Qtv66MsSk3ol2yfLYq6SJA_CAAKPHgAC1fbpUZFPYkbObKaFOgQ",
            "examen S2": "BQACAgQAAxkBAAIBPmm8QtvN8h4z99_h_VeiyDAVJjryAAKRHgAC1fbpUdhfC6H9sB_vOgQ"
        }
    },
    "Algèbre": {
        "Nombres complexes": "BQACAgQAAxkBAAIBTmm8TSAKTM_BEHOyH2JDASkyKmuQAAKdHgAC1fbpUSjdJUPCM00uOgQ",
        "nombres complexes": "BQACAgQAAxkBAAIBT2m8TSBuqQ8_smXlZW7LAuCs4qWJAAKeHgAC1fbpUVHoofzxMloeOgQ",
        "Polynômes et fractions rationnelles": "BQACAgQAAxkBAAIBUGm8TSD-NfyioPvj6CYh8Z56LwtEAAKfHgAC1fbpUcFypXInDbiqOgQ",
        "Calcul matriciel": "BQACAgQAAxkBAAIBUWm8TSDdONw5DrokRBkk8dxXQ_U9AAKgHgAC1fbpUTlrgAxDnKT9OgQ",
        "Séries+micro+examen": {
            "Solution série 7": "BQACAgQAAxkBAAIBUmm8TSC5mnj8TUTF_N2HTlIxEynoAAKhHgAC1fbpUYfzqyybkxNHOgQ",
            "Solution série 8": "BQACAgQAAxkBAAIBU2m8TSDtjqRuILd-35OgI2CokRP5AAKiHgAC1fbpUTLmC0M86DjUOgQ",
            "Solution série 9": "BQACAgQAAxkBAAIBVGm8TSAvdcEicNPIadSLWzSZ6pWdAAKjHgAC1fbpUSDsvAxurWfIOgQ",
            "Micro interro 2023": "BQACAgQAAxkBAAIBVWm8TSBxZwZZfgdYkcHZ8EvZZONdAAKkHgAC1fbpUe73lwr0zHvuOgQ",
            "Micro interro 2024": "BQACAgQAAxkBAAIBVmm8TSDTtAfCYo1KGnLvzV1_1iELAAKlHgAC1fbpUSWowJi9YsdUOgQ",
            "Examen S2": "BQACAgQAAxkBAAIBV2m8TSDLv8CgIP0f4QRM2AvO6NaHAAKmHgAC1fbpUcu3zbg2pLahOgQ"
        }
    },
    "Comptabilité": {
        "Exercice sur les immobilisations": "BQACAgQAAxkBAAIBf2m9B1U_zdtJMKx2eZ-Fa5jwSKgcAAKfHwACjpvoUY2Qgw5bQWiWOgQ"
    }
}

# أي رسالة في الخاص
async def private_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_chat.type == "private":
        keyboard = [[InlineKeyboardButton(name, callback_data=f"material|{name}")] for name in materials.keys()]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await update.message.reply_text("Choisissez une matière:", reply_markup=reply_markup)

# ارسال الرسالة للادمن
ADMIN_ID = 7469434078  

async def forward_to_admin(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_chat.type == "private":
        user = update.effective_user
        name = user.full_name
        user_id = user.id
        text = update.message.text

        message = f"📩 رسالة جديدة:\n\n👤 الاسم: {name}\n🆔 الايدي: {user_id}\n💬 الرسالة:\n{text}"

        await context.bot.send_message(chat_id=ADMIN_ID, text=message)

# عند الضغط على زر مادة أو درس
async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    data = query.data

    if data.startswith("material|"):
        material_name = data.split("|")[1]
        lessons = materials.get(material_name, {})
        keyboard = [[InlineKeyboardButton(name, callback_data=f"lesson|{material_name}|{name}")] for name in lessons.keys()]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text(f"Choisissez le cours:  {material_name}:", reply_markup=reply_markup)

    elif data.startswith("lesson|"):
        _, material_name, lesson_name = data.split("|")
        lessons = materials[material_name]

        # البحث عن محتوى الدرس أو الدرس الفرعي
        content = lessons.get(lesson_name)
        if content is None:
            for key, value in lessons.items():
                if isinstance(value, dict) and lesson_name in value:
                    content = value[lesson_name]
                    break

        if isinstance(content, dict):
            # درس يحتوي على دروس فرعية → عرض قائمة جديدة
            keyboard = [[InlineKeyboardButton(name, callback_data=f"lesson|{material_name}|{name}")] for name in content.keys()]
            reply_markup = InlineKeyboardMarkup(keyboard)
            await query.edit_message_text(f"Choisissez: {lesson_name}:", reply_markup=reply_markup)
        else:
            # إرسال ملف PDF مباشرة
            await context.bot.send_document(
                chat_id=query.from_user.id,
                document=content,
                caption=f"محتوى {lesson_name}"
            )

print("BOT IS RUNNING...")

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, private_message))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, forward_to_admin))
app.add_handler(CallbackQueryHandler(button_handler))
app.run_polling()