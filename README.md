# Telegram AI Assistant Bot

Telegram boti OpenRouter API yordamida savollarga javob beradi.

## 🚀 O'rnatish

### Talablar

- Python 3.8+ (3.9+ tavsiya etiladi)
- Telegram Bot Token
- OpenRouter API Key (bepul ham mavjud!)

### Bosqichlar

1. **Kutubxonalarni o'rnatish**

```bash
pip install -r requirements.txt
```

2. **Telegram Bot Token olish**

- Telegram'da [@BotFather](https://t.me/BotFather) ga yuboring
- `/newbot` buyrugini kiriting
- Bot nomini va username'ni kiriting
- Sizga token beriladi (shunga o'xshash: `1234567890:ABCdefGHIjklMNOpqrsTUVwxyz`)

3. **OpenRouter API Key olish**

- [OpenRouter.ai](https://openrouter.ai/) ga kirish
- "Sign in" yoki "Get Started" tugmasini bosing
- Google yoki GitHub orqali ro'yxatdan o'ting
- Dashboard'da "Keys" bo'limiga o'ting
- "Create Key" tugmasini bosing
- API keyni qo'lda yozib qoldiring
- ⭐ **Diqqat:** OpenRouter'da bepul model ham mavjud!

4. **Konfiguratsiya faylini yaratish**

`.env` faylini yarating va quyidagilarni kiriting:

```env
TELEGRAM_BOT_TOKEN=your_telegram_bot_token_here
OPENROUTER_API_KEY=your_openrouter_api_key_here
```

5. **Botni ishga tushirish**

```bash
python bot.py
```

## 📖 Ishlatish

1. Telegram'da botingizni toping
2. `/start` buyrugini yuboring
3. Savolingizni yuboring
4. Bot sizga Toshkentdagi Turin Politexnika Universiteti assistenti sifatida javob beradi

**Eslatma:** Bot default holatda Toshkentdagi Turin Politexnika Universiteti assistenti roliga ega.

## 🔧 Buyruqlar

- `/start` - Botni ishga tushirish
- `/help` - Yordam
- `/role` - AI rolini o'rnatish (masalan: Toshkentdagi Turin Politexnika Universiteti assistenti)
- `/clear` - Suhbat tarixini tozalash

## 💡 Xususiyatlar

- ✅ OpenRouter API integratsiyasi (yuzlab modellarga kirish!)
- ✅ OpenAI GPT-3.5-turbo va boshqa modellar qo'llab-quvvatlanadi
- ✅ Suhbat tarixini saqlash
- ✅ AI rolini o'rnatish (system message)
- ✅ Ko'p tilli qo'llab-quvvatlash
- ✅ Fikr qilingan javoblar
- ✅ Xatoliklarni tuzatish
- ✅ Bepul modellar ham mavjud!

## 📝 Eslatma

- **Python versiyasi:** 3.8, 3.9, 3.10, 3.11, 3.12 qo'llab-quvvatlanadi (3.9+ tavsiya etiladi)
- OpenRouter API orqali turli modellarga kirishingiz mumkin (ba'zi bepul)
- Bot har bir foydalanuvchi uchun suhbat tarixini alohida saqlaydi
- Tarix oxirgi 10 suhbat uchun saqlanadi
- OpenRouter bepul kreditlar bilan boshlash imkonini beradi
- AI rolini `/role` buyrug'i orqali o'rnatishingiz mumkin (Fine-tuning SIZ, System message kifoya!)

## 🎭 AI Rolini O'rnatish

**⚠️ Diqqat:** Bot **default holatda** Turin Politexnika Universiteti assistenti rolida ishlaydi. Bot barcha bakalavr yonalishlari haqida ma'lumot beradi.

### 📋 Turin Politexnika Universiteti bakalavr yonalishlari:

**🔧 Texnik yo'nalishlar ("Italian track"):**
- Computer Engineering (Information Technologies and Programming in Industry)
- Mechanical Engineering
- Industrial Manufacturing Technologies
- Industrial and Civil Engineering and Architecture
- Automotive Engineering
- Aerospace Engineering

**📊 Texnologiya va biznes yo'nalishlar ("Uzbek track"):**
- Software Engineering
- Architecture & Design
- Business Management
- Economics

**Veb-saytlar:** new.polito.uz, turin.uz

Agar boshqa rolga o'zgartirmoqchi bo'lsangiz:

```
/role Men progger assistenti man. Faqat dasturlash haqida javob berishim kerak.
```

Bot faqat o'rnatilgan rolni bajaradi. Rolni o'chirish uchun:

```
/role clear
```

Default rolga qaytish uchun:

```
/start
```

## 🛠 Yaxshilashlar

Agar muammo yoki taklif bo'lsa, GitHub'ga issue yuboring yoki pull request oching.

## 📄 Litsenziya

MIT License

