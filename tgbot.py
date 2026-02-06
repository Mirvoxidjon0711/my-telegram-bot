import google.generativeai as genai
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, MessageHandler, filters
import google.generativeai as genai
genai.configure(api_key="AIzaSyDOwTltmHUfeu4cEbEJ_2FbhjBnx4KJUEY")

for m in genai.list_models():
  if 'generateContent' in m.supported_generation_methods:
    print(m.name)
    
GEMINI_API_KEY = "AIzaSyDOwTltmHUfeu4cEbEJ_2FbhjBnx4KJUEY"
TELEGRAM_BOT_TOKEN = "8573984869:AAH3yDv1q97jI987G1KSAZvTX-WIrHRn_0s"

available_models = [m.name for m in genai.list_models() if 'generateContent' in m.supported_generation_methods]

if available_models:
    selected_model_name = available_models[0] 
    print(f"Tanlangan model: {selected_model_name}")
    model = genai.GenerativeModel(selected_model_name)
else:
    print("Hech qanday model topilmadi! API kalitini tekshiring.")

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text
    
    try:
        response = model.generate_content(user_text)
        await update.message.reply_text(response.text)
    except Exception as e:
        await update.message.reply_text("Xatolik yuz berdi, qaytadan urinib ko'ring.")
        print(f"Xato: {e}")

if __name__ == '__main__':
    app = ApplicationBuilder().token(TELEGRAM_BOT_TOKEN).build()
   
    app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), handle_message))
    
    print("Bot muvaffaqiyatli ishga tushdi...")
    app.run_polling()

