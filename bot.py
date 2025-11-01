import os
import logging
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, ContextTypes, filters
from openai import OpenAI

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Get API keys from environment
TELEGRAM_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
OPENROUTER_API_KEY = os.getenv('OPENROUTER_API_KEY')

if not TELEGRAM_TOKEN:
    raise ValueError("TELEGRAM_BOT_TOKEN not found in environment variables")
if not OPENROUTER_API_KEY:
    raise ValueError("OPENROUTER_API_KEY not found in environment variables")

# Initialize OpenRouter client (compatible with OpenAI SDK)
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=OPENROUTER_API_KEY
)

def _get_faq_answer(user_text: str) -> str | None:
    """Return deterministic answers for common FAQs.

    Covers:
    - Current rector name
    - Uniform/dress code requirement
    - Number of rooms (67)
    """
    if not user_text:
        return None

    text = user_text.lower().strip()

    # Rector questions
    rector_keywords = [
        "rektor", "rektori kim", "hozirgi rektor", "kim rektor",
        "rector", "rektori", "rektor kim"
    ]
    if any(k in text for k in rector_keywords):
        return (
            "Turin Politexnika Universiteti (Toshkent) hozirgi rektori — Olimjon To'ychiyev."
        )

    # Uniform / dress code questions
    uniform_keywords = [
        "forma", "uniforma", "forma kiyish", "forma kiyish shartmi",
        "kiyim formasi", "dress code", "forma kerakmi"
    ]
    if any(k in text for k in uniform_keywords):
        return (
            "Forma kiyish shart emas. Tarki­biga mos, ozoda va tartibli kiyinish tavsiya etiladi."
        )
    
    # Professors / instructors info
    professor_keywords = [
        "professor", "prof", "o'qituvchi", "oqituvchi", "donyor", "ustoz",
        "domla", "katta oqituvchi", "kafedra", "teacher", "lecturer"
    ]
    if any(k in text for k in professor_keywords):
        return (
            "Ha, Toshkent shahar Turin Politexnika Universitetida Doktor Bobonazarov Abdurasul "
            "Software Engineering yo'nalishida faoliyat yuritadi va o'zining AI bo'yicha yangi "
            "loyihalarini ishlab chiqib amaliyotga tadbiq etmoqda."
        )

    # Library and after-class study access
    library_keywords = [
        "kutubxona", "library", "kompyuter", "komputer", "kompyuterlardan",
        "foydalanish", "darsdan keyin", "qolib", "o'qish", "study"
    ]
    if any(k in text for k in library_keywords):
        return (
            "Ha, universitet kutubxonasi mavjud. Dushanbadan shanbagacha soat 18:00 gacha ochiq. "
            "Talabalar kutubxonadagi kompyuterlardan foydalanishlari mumkin."
        )

    # Number of rooms / xonalar
    room_keywords = [
        "xona", "kapta xona", "xonadan iborat", "nechta xona", "67 xona",
        "xonalar soni", "bino", "o'quv xonalari"
    ]
    if any(k in text for k in room_keywords):
        return (
            "Turin Politexnika Universiteti (Toshkent) 67 ta xonadan iborat."
        )

    return None

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handler for /start command"""
    # Set default role if not already set
    if 'system_message' not in context.user_data:
        default_role = """Siz Turin Politexnika Universiteti assistentiman. Men faqat Turin Politexnika Universiteti (Toshkent, O'zbekiston) haqida savollarga javob beraman.

Turin Politexnika Universiteti haqida asosiy ma'lumotlar:
• Rektor: Olimjon To'ychiyev
• Xona soni: 67 ta xona
• Veb-saytlar: new.polito.uz, turin.uz

Bakalavr yonalishlari:

🔧 Texnik yo'nalishlar ("Italian track"):
• Computer Engineering (Information Technologies and Programming in Industry)
• Mechanical Engineering
• Industrial Manufacturing Technologies
• Industrial and Civil Engineering and Architecture
• Automotive Engineering
• Aerospace Engineering

📊 Texnologiya va biznes yo'nalishlar ("Uzbek track"):
• Software Engineering
• Architecture & Design
• Business Management
• Economics

Men universitet, ta'lim, fan va tegishli boshqa mavzular haqida ma'lumot berishga yordam beraman. Foydalanuvchi yonalishlar haqida so'rasa, yuqoridagi ro'yxatni ko'rsating."""
        context.user_data['system_message'] = default_role
        context.user_data['messages'] = [{
            "role": "system",
            "content": default_role
        }]
    
    welcome_message = (
        "🤖 Salom! Men Turin Politexnika Universiteti assistentiman.\n\n"
        "Turin Politexnika Universiteti haqida savollaringizga javob berishga yordam bera olaman.\n\n"
        "Men sizga universitet, ta'lim, fan va tegishli boshqa mavzular bo'yicha ma'lumot berishga yordam beraman.\n\n"
        "Buyruqlar:\n"
        "• /role - rolni o'zgartirish\n"
        "• /help - yordam\n"
        "• /clear - suhbat tarixini tozalash"
    )
    await update.message.reply_text(welcome_message)

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handler for /help command"""
    help_message = (
        "📖 Yordam\n\n"
        "Men OpenRouter API orqali ishlayman va turli AI modellari bilan ishlash imkoniyatiga egaman.\n\n"
        "Buyruqlar:\n"
        "/start - botni ishga tushirish\n"
        "/help - bu xabarni ko'rsatish\n"
        "/role - AI rolini o'rnatish\n"
        "/clear - suhbat tarixini tozalash\n\n"
        "Faqat savol yuboring va men javob beraman!"
    )
    await update.message.reply_text(help_message)

async def clear_context(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handler for /clear command - clear conversation history"""
    # Save system message if it exists
    system_message = context.user_data.get('system_message')
    context.user_data['messages'] = []
    
    # Restore system message if it exists
    if system_message:
        context.user_data['messages'].append({
            "role": "system",
            "content": system_message
        })
    
    await update.message.reply_text("✅ Suhbat tarixi tozalandi!")

async def set_role(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handler for /role command - set AI role"""
    # Check if role is provided
    if not context.args:
        help_text = (
            "🎭 AI Rolini O'rnatish\n\n"
            "Botga qanday rolni bajarishini o'rnatishingiz mumkin.\n\n"
            "Misol:\n"
            "/role Men Toshkentdagi Turin Politexnika Universiteti assistenti man. Faqat universitet haqida javob berishim kerak.\n\n"
            "/role Men progger assistenti man.\n\n"
            "Agar /role ni bo'sh ishlatsangiz, joriy rol ko'rsatiladi.\n"
            "Agar /role clear deb yozsangiz, rol o'chiriladi."
        )
        await update.message.reply_text(help_text)
        return
    
    # Check for 'clear' argument
    if len(context.args) > 0 and ' '.join(context.args).lower() == 'clear':
        context.user_data['system_message'] = None
        context.user_data['messages'] = []
        await update.message.reply_text("✅ AI roli o'chirildi!")
        return
    
    # Set new role
    new_role = ' '.join(context.args)
    context.user_data['system_message'] = new_role
    
    # Reset messages and add system message
    context.user_data['messages'] = [{
        "role": "system",
        "content": new_role
    }]
    
    await update.message.reply_text(
        f"✅ AI roli o'rnatildi!\n\n"
        f"Rol: {new_role}\n\n"
        f"Endi bot faqat bu rolni bajaradi."
    )

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle text messages from users"""
    user_message = update.message.text
    user_id = update.effective_user.id
    username = update.effective_user.username or update.effective_user.first_name
    
    logger.info(f"Message from {username} ({user_id}): {user_message}")
    
    # Show typing indicator
    await update.message.chat.send_action(action="typing")
    
    try:
        # Short-circuit known FAQs with deterministic answers
        faq_answer = _get_faq_answer(user_message)
        if faq_answer:
            await update.message.reply_text(faq_answer)
            return

        # Initialize messages array for this user if not exists
        if 'messages' not in context.user_data:
            context.user_data['messages'] = []
        
        # Set default role if not exists
        if 'system_message' not in context.user_data:
            default_role = """Siz Turin Politexnika Universiteti assistentiman. Men faqat Turin Politexnika Universiteti (Toshkent, O'zbekiston) haqida savollarga javob beraman.

Turin Politexnika Universiteti haqida asosiy ma'lumotlar:
• Rektor: Olimjon To'ychiyev
• Xona soni: 67 ta xona
• Veb-saytlar: new.polito.uz, turin.uz

Bakalavr yonalishlari:

🔧 Texnik yo'nalishlar ("Italian track"):
• Computer Engineering (Information Technologies and Programming in Industry)
• Mechanical Engineering
• Industrial Manufacturing Technologies
• Industrial and Civil Engineering and Architecture
• Automotive Engineering
• Aerospace Engineering

📊 Texnologiya va biznes yo'nalishlar ("Uzbek track"):
• Software Engineering
• Architecture & Design
• Business Management
• Economics

Men universitet, ta'lim, fan va tegishli boshqa mavzular haqida ma'lumot berishga yordam beraman. Foydalanuvchi yonalishlar haqida so'rasa, yuqoridagi ro'yxatni ko'rsating."""
            context.user_data['system_message'] = default_role
        
        # If system message exists and is not in messages yet, add it
        if 'system_message' in context.user_data and context.user_data['system_message']:
            # Check if system message is already in messages
            has_system_message = any(msg.get('role') == 'system' for msg in context.user_data['messages'])
            if not has_system_message:
                # Insert system message at the beginning
                context.user_data['messages'].insert(0, {
                    "role": "system",
                    "content": context.user_data['system_message']
                })
        
        # Add user message to history
        context.user_data['messages'].append({
            "role": "user",
            "content": user_message
        })
        
        # Call OpenRouter API
        response = client.chat.completions.create(
            model="openai/gpt-4o",
            messages=context.user_data['messages'],
            temperature=0.7,
            max_tokens=1000,
            extra_headers={
                "X-Title": "Telegram AI Assistant",  # Optional
            }
        )
        
        assistant_message = response.choices[0].message.content
        
        # Add assistant response to history
        context.user_data['messages'].append({
            "role": "assistant",
            "content": assistant_message
        })
        
        # Keep conversation history manageable (keep last 10 exchanges)
        if len(context.user_data['messages']) > 20:
            # Keep system message (first message) and last 19 messages
            if len(context.user_data['messages']) > 0 and context.user_data['messages'][0].get('role') == 'system':
                system_msg = context.user_data['messages'][0]
                recent_messages = context.user_data['messages'][-20:]
                context.user_data['messages'] = [system_msg] + [msg for msg in recent_messages if msg.get('role') != 'system']
            else:
                context.user_data['messages'] = context.user_data['messages'][-20:]
        
        # Send response
        await update.message.reply_text(assistant_message)
        
    except Exception as e:
        logger.error(f"Error handling message: {e}")
        error_message = (
            "❌ Xatolik yuz berdi. "
            "Iltimos, keyinroq qayta urinib ko'ring."
        )
        await update.message.reply_text(error_message)

async def error_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle errors"""
    logger.error(f"Exception while handling an update: {context.error}")

def main():
    """Start the bot"""
    logger.info("Starting Telegram bot...")
    
    # Create application
    application = Application.builder().token(TELEGRAM_TOKEN).build()
    
    # Register handlers
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("role", set_role))
    application.add_handler(CommandHandler("clear", clear_context))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    
    # Register error handler
    application.add_error_handler(error_handler)
    
    # Start the bot
    logger.info("Bot is running...")
    application.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == '__main__':
    main()

