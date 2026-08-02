"""
Telegram guruh bot: vazifalar bo'yicha kim rasm yubordi, kim yubormadi.

QANDAY ISHLAYDI:
- Admin /vazifa <matn> buyrug'i bilan yangi vazifa e'lon qiladi
- Shu paytdan boshlab kelgan barcha rasmlar SHU vazifaga yoziladi
- Yangi /vazifa e'lon qilinsa, undan keyingi rasmlar yangi vazifaga yoziladi
- Har bir vazifa bo'yicha alohida hisobot olish mumkin

O'RNATISH:
1. pip install aiogram
2. BOT_TOKEN ni pastda o'zingiznikiga almashtiring (BotFather'dan oling)
3. python bot.py

ISHLATISH (guruhda):
- /vazifa <matn> — yangi vazifa e'lon qilish (masalan: /vazifa 3-mavzu: HTML asoslari)
- /hisobot — joriy (oxirgi) vazifa bo'yicha kim yubordi/yubormadi
- /hisobot 2 — 2-vazifa bo'yicha hisobot (raqami /vazifalar da ko'rinadi)
- /vazifalar — barcha vazifalar ro'yxati (raqami va nomi)
- /royxat — bot bilgan faol a'zolar ro'yxati
"""

import asyncio
import json
import logging
import os
from datetime import datetime

from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command, CommandObject
from aiogram.types import Message

logging.basicConfig(level=logging.INFO)

BOT_TOKEN = os.environ.get("BOT_TOKEN")
if not BOT_TOKEN:
    raise RuntimeError(
        "BOT_TOKEN topilmadi. Railway'da Variables bo'limiga BOT_TOKEN qo'shing, "
        "yoki mahalliy ishga tushirishda: export BOT_TOKEN=... qiling."
    )

DATA_FILE = "data.json"

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {
        "members": {},       # user_id -> ism
        "tasks": [],         # [{"text": ..., "created": ..., "senders": {user_id: vaqt}}]
        "active_task": None  # hozirgi vazifa indeksi (tasks ro'yxatida)
    }


def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


data = load_data()


def display_name(user) -> str:
    name = user.first_name or ""
    if user.last_name:
        name += f" {user.last_name}"
    if user.username:
        name += f" (@{user.username})"
    return name.strip() or f"ID:{user.id}"


def register_member(user):
    uid = str(user.id)
    if uid not in data["members"]:
        data["members"][uid] = display_name(user)
        save_data(data)


def build_report(task_index: int) -> str:
    if not data["tasks"] or task_index < 0 or task_index >= len(data["tasks"]):
        return "Bunday vazifa topilmadi. /vazifalar bilan ro'yxatni ko'ring."

    task = data["tasks"][task_index]
    sent_ids = set(task["senders"].keys())
    all_ids = set(data["members"].keys())
    not_sent_ids = all_ids - sent_ids

    sent_names = [data["members"][uid] for uid in sent_ids if uid in data["members"]]
    not_sent_names = [data["members"][uid] for uid in not_sent_ids]

    text = f"📋 Vazifa #{task_index + 1}: {task['text']}\n"
    text += f"🕐 E'lon qilindi: {task['created'][:16]}\n\n"
    text += f"✅ Yubordi ({len(sent_names)}):\n"
    text += "\n".join(f"  • {n}" for n in sent_names) if sent_names else "  (hech kim yo'q)"
    text += f"\n\n❌ Yubormadi ({len(not_sent_names)}):\n"
    text += "\n".join(f"  • {n}" for n in not_sent_names) if not_sent_names else "  (hammasi yubordi ✅)"
    return text


@dp.message(Command("start"))
async def cmd_start(message: Message):
    await message.answer(
        "Salom! Men guruhda vazifalar bo'yicha kim rasm yuborganini kuzataman.\n\n"
        "Buyruqlar:\n"
        "/vazifa <matn> — yangi vazifa e'lon qilish\n"
        "/hisobot — joriy vazifa bo'yicha hisobot\n"
        "/hisobot <raqam> — muayyan vazifa bo'yicha hisobot\n"
        "/vazifalar — barcha vazifalar ro'yxati\n"
        "/royxat — faol a'zolar ro'yxati"
    )


@dp.message(Command("vazifa"))
async def cmd_vazifa(message: Message, command: CommandObject):
    task_text = (command.args or "").strip()
    if not task_text:
        await message.answer("Vazifa matnini yozing. Masalan:\n/vazifa 3-mavzu: HTML asoslari")
        return

    data["tasks"].append({
        "text": task_text,
        "created": str(datetime.now()),
        "senders": {}
    })
    data["active_task"] = len(data["tasks"]) - 1
    save_data(data)

    await message.answer(
        f"✅ Yangi vazifa qabul qilindi (#{data['active_task'] + 1}):\n{task_text}\n\n"
        f"Shu paytdan boshlab yuborilgan rasmlar shu vazifaga yoziladi."
    )


@dp.message(Command("vazifalar"))
async def cmd_vazifalar(message: Message):
    if not data["tasks"]:
        await message.answer("Hali hech qanday vazifa e'lon qilinmagan.")
        return
    lines = []
    for i, t in enumerate(data["tasks"]):
        mark = " (joriy)" if i == data["active_task"] else ""
        lines.append(f"#{i + 1}: {t['text']}{mark}")
    await message.answer("Vazifalar ro'yxati:\n" + "\n".join(lines))


@dp.message(Command("royxat"))
async def cmd_royxat(message: Message):
    if not data["members"]:
        await message.answer("Hali hech kim ro'yxatga olinmagan.")
        return
    names = "\n".join(f"• {name}" for name in data["members"].values())
    await message.answer(f"Faol a'zolar ({len(data['members'])} kishi):\n{names}")


@dp.message(Command("hisobot"))
async def cmd_hisobot(message: Message, command: CommandObject):
    if not data["tasks"]:
        await message.answer("Hali hech qanday vazifa e'lon qilinmagan. /vazifa bilan boshlang.")
        return

    args = (command.args or "").strip()
    if args.isdigit():
        task_index = int(args) - 1
    else:
        task_index = data["active_task"]

    await message.answer(build_report(task_index))


@dp.message(F.photo)
async def on_photo(message: Message):
    register_member(message.from_user)

    if data["active_task"] is None:
        # Hech qanday vazifa e'lon qilinmagan bo'lsa, rasmni hech qayerga yozmaydi
        return

    uid = str(message.from_user.id)
    task = data["tasks"][data["active_task"]]
    task["senders"][uid] = str(message.date)
    save_data(data)


@dp.message()
async def on_any_message(message: Message):
    if message.from_user and not message.from_user.is_bot:
        register_member(message.from_user)


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
