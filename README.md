# LUXE TAXI Telegram bot

LUXE TAXI uchun LORDTAXI kodidan alohida tayyorlangan oddiy bot.
Manba: `RaximjonovAbdulvoris/LORDTAXI`, commit `f2cab739f9c6708fa809c962b8566614c69212e5`.
Manba repoga hech qanday o‘zgartirish yuborilmaydi.

- Haydovchi: ism-familiya, telefon, hujjatlar, selfie, litsenziya,
  mashinaning to‘rt tomonidan rasm va davlat raqami.
- Arizalar `DRIVER_GROUP_1`–`DRIVER_GROUP_4` ichida sozlangan guruhlarga navbatma-navbat tushadi.
  Bitta guruh bo‘lsa, faqat birinchisini kiriting.
- Brend: ma’lumotlar oddiy matnda `BRAND_GROUP`ga tushadi. Google Sheets ulanmagan.
- Operator: Tayyor, Jarayonda, Izoh berish va foydalanuvchi javobini guruhga qaytarish.
- AI/OCR va tashqi hujjat o‘qish xizmatlari yo‘q. Ismni haydovchi o‘zi yozadi.
- Bitta persistent ariza holati va alohida `runtime/` papkasi qayta ishga tushganda saqlanadi.
- Telefon, admin, ijtimoiy tarmoqlar, ofis va pul yechish boti `.env` orqali sozlanadi.
  LUXE ma’lumotlari hali berilmagan bo‘lsa eski park ma’lumotlari ko‘rsatilmaydi.

## Serverga o‘rnatish

```bash
cd /root
git clone https://github.com/RaximjonovAbdulvoris/LUXEULAN.git
cd LUXEULAN
cp .env.example .env
chmod 600 .env
python3 scripts/set_token.py
nano .env
bash deploy.sh
```

Tokenni chatga yoki GitHubga yubormang. `scripts/set_token.py` uni yashirin kiritadi.
`.env`da kamida `DRIVER_GROUP_1`, `BRAND_GROUP`, `ARCHIVE_GROUP`ni sozlang,
botni shu guruhlarda administrator qiling. Guruh ID: `-100...` yoki oddiy manfiy raqam.

Aloqalar: `SUPPORT_PHONE`, `TELEGRAM_ADMIN`, `CHANNEL_URL`, `INSTAGRAM_URL`.
Ofis: `OFFICE_ADDRESS`, `OFFICE_LANDMARK`, `OFFICE_MAP_URL`.
Ofis rasmi: `bot/templates/office.jpg`. Fayl berilmasa manzil matnda chiqadi.
`PAYOUT_BOT` to‘ldirilsa pul yechish bo‘limi ko‘rinadi; aks holda menyuda yo‘q.

Servis: `luxeulan.service`. Jarayon: `venv/bin/python -m bot.main`.
Log: `journalctl -u luxeulan.service -n 50 --no-pager`.

## Yangilash

```bash
cd /root/LUXEULAN
git pull --ff-only origin main
venv/bin/python -m compileall -q bot
systemctl restart luxeulan.service
systemctl is-active luxeulan.service
```

`.env`, `runtime/` va eski arizalarni o‘chirmang. Boshqa botning pickle yoki
Telegram file_id keshini bu botga ko‘chirmang. Reponing ichida ishchi baza/token yo‘q.

## Tekshirish

```bash
venv/bin/python -m unittest discover -s tests -v
```

Testlar Telegramga xabar yubormaydi. Jonli tekshiruvda test haydovchi arizasi,
Brend guruhiga yuborish, operator izohi va arxivlashni alohida sinang.

## LUXE uchun berilgan sozlamalar

Bot: @luxeulan_bot. Park telefoni: +998 33 366-50-50. Admin: @WBLUXE_TAXI.
Xarita: https://yandex.uz/maps/-/CXHMYDmp

| Guruh | ID |
|---|---|
| Ariza 01 | -5552750998 |
| Ariza 02 | -5365573568 |
| Ariza 03 | -5303697319 |
| Ariza 04 | -5395211376 |
| Brend | -5434942610 |
| Arxiv | -5590320321 |
| Boshqa park | -5285159224 |

Bu qiymatlar `.env.example`ga kiritilgan. `OTHER_PARK_GROUP` saqlanadi,
LORD manbasidagi operator oqimida alohida boshqa parkka o‘tkazish tugmasi yo‘q.
Ofis rasmi va yozma manzil hali berilmagan. Kanal/Instagram/pul yechish boti
berilmaganligi sababli eski park havolalari ko‘rsatilmaydi.
