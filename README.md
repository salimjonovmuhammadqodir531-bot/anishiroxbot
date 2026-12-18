# 🎬 AniShiroXBot

Bu — Telegram uchun tayyor anime-bot. Dasturlash bilimisiz ham, quyidagi
qadamlarni ketma-ket bajarib, botni internetda 24/7 ishlaydigan qilib
qo'yishingiz mumkin.

Bot interfeysi mashhur @AniMoviyBot uslubida qurilgan — inline tugmali
asosiy menyu, ID/nom/janr bo'yicha qidiruv, anime kartasi (poster + ma'lumot +
qism raqamlari to'ri), baholash tizimi va majburiy kanal obunasi.

Bot imkoniyatlari:
- 📂 Anime katalogi (raqamli ID: 1, 2, 3...), deep-link (`t.me/BOT?start=ID`)
- 🔍 ID, nom, janr bo'yicha qidiruv; so'ngi yuklanganlar, reytingi baland, ko'p ko'rilgan ro'yxatlari
- 🎬 Anime kartasi 2 bosqichli: avval "📥 Yuklab olish", keyin qism raqamlari to'ri chiqadi (@AniMoviyBot uslubida)
- ⭐ Sevimlilar ro'yxati va 1-5 yulduzli baholash tizimi
- 👀 Har bir qism uchun ko'rishlar sanog'i
- 📢 Yangi anime qo'shilganda uni **o'zingizning Telegram kanalingizga avtomatik post qiladi** ("✨ Tomosha qilish ✨" tugmasi bilan, bot orqali ochiladi)
- 📢 Majburiy kanal obunasi — endi **botning o'zidan**, `/admin` panel orqali kanal(lar) qo'shish/o'chirish mumkin (kod yoki `.env`ga tegmasdan)
- 💎 Promo-kod orqali VIP maqom va AI Maslahatchi (VIP uchun tavsiyalar)
- 🌐 3 til: o'zbek, rus, ingliz
- 🛠 Admin panel (`/admin` buyrug'i) orqali anime/qism qo'shish va o'chirish, statistika, promo-kod yaratish, kanallarni boshqarish — kod yozmasdan

---

## 0-qadam. Kerakli narsalar ro'yxati

Boshlashdan oldin quyidagilarni tayyorlab oling (barchasi **bepul**):

1. Telegram akkaunt
2. [GitHub](https://github.com) akkaunt
3. [Render](https://render.com) akkaunt (GitHub orqali ro'yxatdan o'tish mumkin)
4. [Upstash](https://upstash.com) akkaunt — bepul Redis xizmati uchun

---

## 1-qadam. Telegram bot yaratish (BOT_TOKEN olish)

1. Telegramda **@BotFather** botini toping va `/start` bosing.
2. `/newbot` buyrug'ini yuboring.
3. Botingizga nom bering (masalan: `AniShiroX Bot`).
4. Botga username bering — u `bot` so'zi bilan tugashi kerak (masalan: `anishirox_bot`).
5. BotFather sizga uzun bir qator — **token** beradi. U shunga o'xshaydi:
   `123456789:AAExampleTokenHere`
6. Bu tokenni nusxalab, xavfsiz joyga saqlab qo'ying — keyinroq kerak bo'ladi.

---

## 2-qadam. Loyihani GitHub'ga yuklash

1. [github.com/new](https://github.com/new) sahifasiga o'ting.
2. Repository nomini kiriting, masalan: `anishiroxbot`.
3. **Private** qilib qo'yish tavsiya etiladi (chunki ichida sozlamalar bo'ladi).
4. "Create repository" tugmasini bosing.
5. Yangi ochilgan sahifada **"uploading an existing file"** havolasini bosing.
6. Sizga yuborilgan ZIP fayldagi **barcha fayl va papkalarni** (ZIP'ni avval kompyuteringizda oching/extract qiling) shu yerga sudrab tashlang (drag-and-drop).
7. Pastda "Commit changes" tugmasini bosing.

> ⚠️ Eslatma: `.env` faylini hech qachon GitHub'ga yuklamang — unda maxfiy tokenlar bo'ladi. Biz sizga faqat `.env.example` namunasini berganmiz, bu xavfsiz.

---

## 3-qadam. Bepul Redis olish (Upstash)

1. [upstash.com](https://upstash.com) saytiga kiring va ro'yxatdan o'ting.
2. **"Create Database"** tugmasini bosing.
3. Nomini kiriting (masalan: `anishiroxbot-redis`), eng yaqin regionni tanlang.
4. Baza yaratilgach, **"Redis URL"** yoki **"Connection"** bo'limidan `rediss://...` bilan boshlanadigan to'liq manzilni toping va nusxalab oling.
5. Buni ham saqlab qo'ying — bu sizning `REDIS_URL` qiymatingiz.

---

## 4-qadam. Render'da ma'lumotlar bazasi (PostgreSQL) yaratish

1. [render.com](https://render.com) saytiga GitHub orqali kiring.
2. Dashboard'da **"New +"** → **"PostgreSQL"** ni tanlang.
3. Nomini kiriting: `anishiroxbot-db`, **Free** tarifni tanlang.
4. **"Create Database"** tugmasini bosing va bazaning tayyor bo'lishini kuting (1-2 daqiqa).

---

## 5-qadam. Botni Render'da ishga tushirish (Background Worker)

1. Render Dashboard'da **"New +"** → **"Background Worker"** ni tanlang.
2. GitHub repositoryingizni tanlang (`anishiroxbot`).
3. Quyidagi sozlamalarni kiriting:
   - **Environment**: `Docker`
   - **Plan**: `Free`
4. **"Environment Variables"** bo'limiga o'ting va quyidagilarni qo'shing:

   | Nomi | Qiymati |
   |---|---|
   | `BOT_TOKEN` | 1-qadomda olgan tokeningiz |
   | `ADMIN_IDS` | sizning Telegram ID raqamingiz (pastga qarang) |
   | `DATABASE_URL` | 4-qadomdagi bazaning "Internal Connection String" qiymati |
   | `REDIS_URL` | 3-qadamda olgan Upstash Redis URL |
   | `REQUIRED_CHANNELS` | *(ixtiyoriy, zaxira)* Majburiy obuna kanali(lari). Buni bo'sh qoldiring — kanallarni endi botning o'zidan, `/admin` → "📢 Kanallar sozlamalari" orqali qo'sha olasiz (7 va 8-qadamga qarang) |
   | `SUPPORT_CONTACT` | *(ixtiyoriy)* "🔊 Reklama" bo'limida ko'rsatiladigan kontakt, masalan `@siz` |

5. **"Create Background Worker"** tugmasini bosing.

### Telegram ID raqamingizni qanday bilish mumkin?

Telegramda **@userinfobot** botini toping, `/start` bosing — u sizga sizning raqamli ID'ingizni yuboradi. Shu raqamni `ADMIN_IDS` ga kiriting — shu orqali siz botning admin paneliga kira olasiz.

> 📝 Agar bir nechta admin bo'lsa, ID raqamlarini vergul bilan ajrating: `111111,222222`

---

## 6-qadam. Tekshirish

1. Render'dagi worker loglarini oching ("Logs" bo'limi) — "AniShiroXBot ishga tushmoqda..." degan yozuvni ko'rishingiz kerak.
2. Telegramda botingizni toping va `/start` bosing.
3. Agar bot javob bersa — tabriklaymiz, bot ishlamoqda! 🎉

---

## 7-qadam. O'zingizning Telegram kanalingizni yaratish (agar hali yo'q bo'lsa)

Botingiz yangi animelarni avtomatik joylashi va foydalanuvchilarni majburiy obunaga
yo'naltirishi uchun kamida bitta o'z Telegram kanalingiz bo'lishi tavsiya etiladi.
Agar sizda allaqachon kanal bo'lsa, bu qadamni o'tkazib yuborishingiz mumkin.

1. Telegram ilovasida (telefon yoki kompyuter) yuqori burchakdagi ✏️ (qalam) yoki
   "☰" menyusini oching va **"Yangi kanal" / "New Channel"** ni tanlang.
2. Kanalga nom bering (masalan: `AniShiroX Anime`) va xohlasangiz rasm/tavsif qo'shing.
3. **"Ommaviy kanal" / "Public"** turini tanlang va unga username bering
   (masalan: `@anishirox_channel`) — bu username'i kerak bo'ladi.
4. Kanal yaratilgach, kanal nomini bosib **"Administratorlar" / "Administrators"**
   bo'limiga o'ting va **"Administrator qo'shish"** ni bosing.
5. Qidiruv qatoriga botingizning username'ini yozing (masalan: `@anishirox_bot`) va
   uni tanlab, barcha huquqlar bilan **admin** qilib qo'shing (kamida "Postlarni
   joylashtirish" va "Xabarlarni ko'rish" huquqlari yoqilgan bo'lsin).
6. *(Tavsiya)* Reaksiya (❤️, 👍 va h.k.) tugmalari va ko'rishlar sonini ko'rsatish
   uchun kanal sozlamalarida **"Reaksiyalar" / "Reactions"** bo'limini yoqing —
   bu Telegram'ning o'z xususiyati, bot buni o'zgartira olmaydi, lekin kanal
   egasi sifatida siz yoqib/o'chira olasiz. Ko'rishlar soni esa har doim avtomatik
   ko'rsatiladi.

---

## 8-qadam. Birinchi animeni qo'shish va kanallarni ulash

1. Botga `/admin` buyrug'ini yuboring (agar sizning ID'ingiz `ADMIN_IDS`da bo'lsa, admin panel ochiladi).
2. Avval **"📢 Kanallar sozlamalari"** ni bosib, kanal(lar)ingizni ulang:
   - **"➕ Majburiy obuna kanali qo'shish"** — foydalanuvchilar anime olishdan oldin
     obuna bo'lishi shart bo'lgan kanal (7-qadamda yaratgan kanalingiz bo'lishi mumkin).
   - **"➕ Nashr (post) kanali qo'shish"** — yangi anime qo'shilganda avtomatik
     post qilinadigan kanal.
   - Har ikkala holatda ham kanal username'ini yuboring (masalan `@anishirox_channel`).
     Agar bot o'sha kanalda admin bo'lmasa, bot xato haqida xabar beradi — avval
     7-qadamdagi 4-5-bandlarni bajaring, so'ng qayta urinib ko'ring.
3. Endi **"➕ Anime qo'shish"** ni bosing. Bot sizdan ketma-ket so'raydi: nomi
   (uz/ru/en), tavsif, janr, yil, video sifati, kanal, ovoz studiyasi, poster
   rasm. Har bir qadamda kerak bo'lmasa `/skip` yozishingiz mumkin.
4. Anime qo'shilgach, bot sizga uning **ID raqamini** beradi (masalan: ID: 1) va,
   agar "Nashr kanali" ulangan bo'lsa, shu anime haqida post avtomatik kanalga
   joylanadi.
5. Endi qism qo'shish uchun **"🎬 Qism qo'shish"** ni bosing, anime ID'sini, qism raqamini kiriting va videoni yuboring.
6. Istasangiz, **"🎟 Promo-kod yaratish"** tugmasi orqali VIP uchun promo-kodlar yarata olasiz.
7. Xato qo'shilgan animeni o'chirish uchun **"🗑 Anime o'chirish"** ni bosib ID
   raqamini kiriting.

Hammasi shu! Foydalanuvchilar endi `/start` → **"🔍 Anime izlash"** orqali animeni
topib, "📥 Yuklab olish" tugmasini bosib, qism raqamini tanlab tomosha
qilishlari mumkin. Kanaldagi post orqali kirganlar esa "✨ Tomosha qilish ✨"
tugmasini bosib, to'g'ridan-to'g'ri shu anime kartasiga yo'naltiriladi.

> 📢 Agar majburiy obuna kanali qo'shgan bo'lsangiz, bot shu kanalga obuna bo'lmagan foydalanuvchilarga animeni bermaydi — avval obuna bo'lish va "✅ Tekshirdim" tugmasini bosish so'raladi. Bot bu tekshiruvni amalga oshirishi uchun o'sha kanalda **admin** bo'lishi shart.

---

## ℹ️ Tugma ranglari haqida

Telegram bot API orqali tugmalarning fon rangini (ko'k, yashil kabi) sozlab
bo'lmaydi — bu faqat ba'zi Telegram ilovalarining o'zi qanday chizishiga
bog'liq va botdan boshqarilmaydi. Shuning uchun bot tugmalari sodda,
oq/shаffof ko'rinishda chiqadi; farqni emoji va joylashuv orqali berdik.

---

## Muammo yuzaga kelsa

- **Bot javob bermayapti** → Render'dagi "Logs" bo'limini tekshiring, xatolik matnini o'qing.
- **"BOT_TOKEN topilmadi" xatosi** → Environment Variables bo'limida `BOT_TOKEN` to'g'ri kiritilganini tekshiring.
- **Ma'lumotlar bazasiga ulanmayapti** → `DATABASE_URL` qiymati Render Postgres'ning "Internal Connection String"idan nusxalanganiga ishonch hosil qiling.
- **Jadval topilmadi xatosi** → bu normal, chunki birinchi marta ishga tushganda Alembic migratsiyalari avtomatik ishlaydi (`Dockerfile` ichida sozlangan).

Agar biror joyda qiynalsangiz, Render'dagi "Logs" bo'limidan xatolik matnini nusxalab, menga yuboring — birga tuzatamiz.
