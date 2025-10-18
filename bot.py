import asyncio
import logging
import re
from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart, Command
from aiogram.fsm.context import FSMContext
from aiogram.types import Message
from states import Registor   

TOKEN = "8432038785:AAFskSWC3NOJBuN5OAlTjCCMU8KzTQXRyvA"

# Bot va Dispatcher
bot = Bot(token=TOKEN)
dp = Dispatcher()

# START
@dp.message(CommandStart())
async def command_start_handler(message: Message):
    full_name = message.from_user.full_name
    text = f"Salom {full_name}, registiratsiya botga xush kelibsiz"
    await message.answer(text)

#  REG 
@dp.message(Command("reg"))
async def register(message: Message, state: FSMContext):
    await message.answer("Ro'yxatdan o'tish uchun ma'lumotlarni kiriting!\nIsmingizni kiriting:")
    await state.set_state(Registor.ism)

# ISM 
@dp.message(Registor.ism, F.text)
async def registor_ism(message: Message, state: FSMContext):
    ism = message.text.strip()
    if any(ch.isdigit() for ch in ism):
        await message.answer("Ismda raqam bo‘lmasligi kerak. Qayta kiriting:")
        return
    await state.update_data(ism=ism)
    await state.set_state(Registor.familiya)
    await message.answer("Familiyangizni kiriting:")

#FAMILIYA 
@dp.message(Registor.familiya, F.text)
async def registor_familiya(message: Message, state: FSMContext):
    familiya = message.text.strip()
    if any(ch.isdigit() for ch in familiya):
        await message.answer("Familiyada raqam bo‘lmasligi kerak. Qayta kiriting:")
        return
    await state.update_data(familiya=familiya)
    await state.set_state(Registor.yosh)
    await message.answer("Yoshingizni kiriting (faqat son):")

# YOSH 
@dp.message(Registor.yosh, F.text)
async def registore_yosh(message: Message, state: FSMContext):
    yosh = message.text.strip()
    if not yosh.isdigit():
        await message.answer("Yosh faqat son bo‘lishi kerak. Qayta kiriting:")
        return
    await state.update_data(yosh=int(yosh))
    await state.set_state(Registor.kurs)
    await message.answer("Kurs nomini kiriting:")

# KURS 
@dp.message(Registor.kurs, F.text)
async def registore_kurs(message: Message, state: FSMContext):
    kurs = message.text.strip()
    await state.update_data(kurs=kurs)
    await state.set_state(Registor.telefon)
    await message.answer("Telefon raqamingizni kiriting (+998901234567):")

#TELEFON
@dp.message(Registor.telefon, F.text)
async def registore_telefon(message: Message, state: FSMContext):
    telefon = message.text.strip()
    if not re.match(r'^\+998\d{9}$', telefon):
        await message.answer("Telefon raqami noto‘g‘ri formatda. Masalan: +998901234567")
        return
    await state.update_data(telefon=telefon)
    await state.set_state(Registor.pasport)
    await message.answer("Pasport seriya va raqamini kiriting (AA1234567):")

#PASPORT 
@dp.message(Registor.pasport, F.text)
async def registore_pasport(message: Message, state: FSMContext):
    pasport = message.text.strip()
    if not re.match(r'^[A-Z]{2}\d{7}$', pasport):
        await message.answer("Pasport noto‘g‘ri formatda. Masalan: AB1234567")
        return
    await state.update_data(pasport=pasport)
    await state.set_state(Registor.email)
    await message.answer("Emailingizni kiriting:")

# EMAIL
@dp.message(Registor.email, F.text)
async def registore_email(message: Message, state: FSMContext):
    email = message.text.strip()
    if "@" not in email or "." not in email:
        await message.answer("Email noto‘g‘ri. Masalan: test@gmail.com")
        return
    await state.update_data(email=email)
    await state.set_state(Registor.user_id)
    await message.answer("User ID kiriting (faqat son):")


#  USER_ID 
@dp.message(Registor.user_id, F.text)
async def registore_user_id(message: Message, state: FSMContext):
    user_id = message.text.strip()
    if not user_id.isdigit():
        await message.answer("User ID faqat son bo‘lishi kerak. Qayta kiriting:")
        return
    await state.update_data(user_id=int(user_id))
    await state.set_state(Registor.kasb)
    await message.answer("Kasbingizni kiriting:")

#  KASB 
@dp.message(Registor.kasb, F.text)
async def registore_kasb(message: Message, state: FSMContext):
    kasb = message.text.strip()
    if any(ch.isdigit() for ch in kasb):
        await message.answer("Kasbda raqam bo‘lmasligi kerak. Qayta kiriting:")
        return
    await state.update_data(kasb=kasb)
    await state.set_state(Registor.tajriba)
    await message.answer("Tajribangizni kiriting (yillar bilan):")

#TAJRIBA 
@dp.message(Registor.tajriba, F.text)
async def registore_tajriba(message: Message, state: FSMContext):
    tajriba = message.text.strip()
    if not tajriba.isdigit():
        await message.answer("Tajriba faqat son bo‘lishi kerak. Qayta kiriting:")
        return
    await state.update_data(tajriba=int(tajriba))
    await state.set_state(Registor.hobi)
    await message.answer("Hobingizni kiriting:")

#  HOBI 
@dp.message(Registor.hobi, F.text)
async def registore_hobi(message: Message, state: FSMContext):
    hobi = message.text.strip()
    if any(ch.isdigit() for ch in hobi):
        await message.answer("Hobida raqam bo‘lmasligi kerak. Qayta kiriting:")
        return
    await state.update_data(hobi=hobi)
    await state.set_state(Registor.tugilgan_joy)
    await message.answer("Tug‘ilgan joyingizni kiriting:")

# TUG‘ILGAN JOY
@dp.message(Registor.tugilgan_joy, F.text)
async def registore_tugilgan_joy(message: Message, state: FSMContext):
    tugilgan_joy = message.text.strip()
    if any(ch.isdigit() for ch in tugilgan_joy):
        await message.answer("Tug‘ilgan joyda raqam bo‘lmasligi kerak. Qayta kiriting:")
        return
    await state.update_data(tugilgan_joy=tugilgan_joy)
    await state.set_state(Registor.til)
    await message.answer("Qaysi tillarni bilasiz?")

async def main():
    logging.basicConfig(level=logging.INFO)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
