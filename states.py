from aiogram.fsm.state import StatesGroup, State

class Registor(StatesGroup):
    ism = State()
    familiya = State()
    yosh = State()
    kurs = State()
    telefon = State()
    pasport = State()
    email = State()
    user_id = State()
    kasb = State()
    tajriba = State()
    hobi = State()
    tugilgan_joy = State()
    til = State()
   
