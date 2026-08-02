# Vazifa bo'yicha rasm kuzatuvchi Telegram bot

Guruhda vazifa e'lon qilinganda, shu vazifa bo'yicha kim rasm yubordi, kim yubormadi — shuni alohida-alohida kuzatib boradigan bot.

**Qanday ishlaydi:** Siz `/vazifa <matn>` bilan yangi vazifa e'lon qilasiz. Shu paytdan
boshlab kelgan rasmlar shu vazifaga yoziladi. Keyingi safar yangi `/vazifa` yozsangiz,
undan keyingi rasmlar yangi vazifaga yoziladi — eskisi bilan aralashmaydi. Har bir
vazifa bo'yicha alohida hisobot olish mumkin.

## O'rnatish

1. **Bot yarating**: Telegramda [@BotFather](https://t.me/BotFather) ga yozing,
   `/newbot` buyrug'ini yuboring, nom bering — sizga **token** beradi.

2. **Kutubxonani o'rnating**:
   ```
   pip install -r requirements.txt
   ```

3. **Tokenni qo'ying**: `bot.py` faylida
   ```python
   BOT_TOKEN = "SIZNING_BOT_TOKEN_BU_YERGA"
   ```
   qatorini o'zingizning tokeningizga almashtiring.

4. **Botni ishga tushiring**:
   ```
   python bot.py
   ```

5. **Guruhga qo'shing**: Botni Telegram guruhingizga qo'shing va
   **admin** qiling (aks holda ba'zi guruhlarda xabarlarni ko'ra olmasligi mumkin —
   Telegram "privacy mode" tufayli). Admin qilish uchun eng oson yo'l.

   Alternativa: @BotFather → `/mybots` → botingiz → `Bot Settings` →
   `Group Privacy` → `Turn off` — shunda admin qilmasdan ham hamma xabarni ko'radi.

## Foydalanish

- Guruh a'zolari kamida bir marta biror narsa yozishi kerak (bot ularni shunda taniydi)
- `/vazifa <matn>` — yangi vazifa e'lon qilish. Masalan:
  ```
  /vazifa 3-mavzu: HTML asoslari
  ```
  Shu paytdan boshlab yuborilgan rasmlar shu vazifaga yoziladi.
- `/hisobot` — joriy (oxirgi e'lon qilingan) vazifa bo'yicha kim yubordi/yubormadi
- `/hisobot 2` — 2-vazifa bo'yicha hisobot (raqamini `/vazifalar` orqali bilib oling)
- `/vazifalar` — barcha vazifalar ro'yxati
- `/royxat` — bot bilgan barcha faol a'zolar ro'yxati

**Eslatma:** vazifa e'lon qilinmasdan turib yuborilgan rasmlar hech qayerga yozilmaydi —
avval `/vazifa` bilan vazifani e'lon qiling, keyin a'zolar rasm yuborsin.

## Doimiy ishlashi uchun

Kompyuteringiz doim yoniq bo'lishi shart emas — buni bepul serverga joylashtirish mumkin:
- [Railway.app](https://railway.app) — eng oson, bepul limit bor
- [Render.com](https://render.com)
- Yoki VPS (masalan, arzon Uzbek/rus hosting)

Agar shu bosqichda yordam kerak bo'lsa, ayting — deploy qilishda ham yordam beraman.

## Eslatma

- `data.json` fayli avtomatik yaratiladi va barcha ma'lumotlarni saqlaydi
- Bot faqat o'zi qo'shilgandan keyingi xabarlarni ko'radi (eski tarixni emas)
- Kunlik avtomatik `/reset` kerak bo'lsa (masalan har kuni soat 00:00 da),
  ayting — kod ustiga scheduler qo'shib beraman
