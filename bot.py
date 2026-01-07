cat <<EOF > bot.py
import telebot
from yt_dlp import YoutubeDL
import os

API_TOKEN = '8570047887:AAFM0-Kl3M1MpI0SgxrEzEziIVpFD7DR_V4'
bot = telebot.TeleBot(API_TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    welcome_msg = (
        "✅ أهلاً بك في بوت التحميل الذكي!\n\n"
        "🚀 أرسل لي رابط فيديو من أي منصة وسأقوم بتحميله لك فوراً.\n\n"
        "ℹ️ لمعرفة المواقع المدعومة، أرسل أمر: /help"
    )
    bot.reply_to(message, welcome_msg)

@bot.message_handler(commands=['help'])
def help_command(message):
    help_text = (
        "🌍 **أبرز المواقع المدعومة:**\n"
        "• يوتيوب (Shorts & مقاطع قصيرة)\n"
        "• إنستغرام (Reels & منشورات)\n"
        "• تيك توك (بدون علامة مائية)\n"
        "• فيسبوك وتويتر (X)\n"
        "• وأكثر من 1000 موقع آخر!\n\n"
        "⚠️ **ملاحظة:** الحد الأقصى لحجم الفيديو هو 50MB بسبب قيود تلغرام."
    )
    bot.reply_to(message, help_text, parse_mode='Markdown')

@bot.message_handler(func=lambda message: True)
def download_video(message):
    url = message.text
    chat_id = message.chat.id
    msg = bot.reply_to(message, "⏳ جاري التحميل... يرجى الانتظار")
    
    ydl_opts = {
        'format': 'best[ext=mp4]/best', 
        'outtmpl': f'video_{chat_id}.mp4',
        'merge_output_format': 'mp4',
    }

    try:
        with YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        
        with open(f'video_{chat_id}.mp4', 'rb') as video:
            bot.send_video(chat_id, video, timeout=120)
        
        os.remove(f'video_{chat_id}.mp4')
        bot.delete_message(chat_id, msg.message_id)
    except Exception as e:
        bot.edit_message_text(f"❌ خطأ: الرابط غير مدعوم أو الحجم أكبر من 50MB.", chat_id, msg.message_id)

print("--- البوت المطور مع قائمة المساعدة يعمل الآن! ---")
bot.polling()
EOF
