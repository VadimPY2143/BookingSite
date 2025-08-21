from Accounts.tasks import send_mail_task
from aiogram import Dispatcher, Bot, F
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.storage.memory import MemoryStorage
from asgiref.sync import sync_to_async
from random import randint
from Accounts.models import CreateUser
from dotenv import load_dotenv
import os

load_dotenv()
token = os.getenv('TG_BOT_TOKEN')
dp = Dispatcher(state=MemoryStorage())
bot = Bot(token=token,)

class Form(StatesGroup):
    username = State()
    code = State()

@dp.message(F.text == '/start')
async def begin(message, state: FSMContext):
    await message.answer("Hello! Let's start registration!\n\nPlease enter your BookingSite username: ")
    await state.set_state(Form.username)


@dp.message(Form.username)
async def process_username_send_code(message, state: FSMContext):

    await state.update_data(username=message.text)
    user_exists = await sync_to_async(CreateUser.objects.filter(username=message.text).exists)()
    user = await sync_to_async(CreateUser.objects.filter(username=message.text).first)()

    if not user_exists:
        await message.answer("User not found. Please enter a valid username.")

    if user.telegram_registered:
        await message.answer("You are already registered.")

    else:
        await message.answer("Please enter the 4-digit code sent to your email address.")

        rand_code = ''.join(str(randint(0, 9)) for _ in range(4))
        await state.update_data(user=user)
        send_mail_task.delay(
            'Code Confirmation',
            f'Your code: {rand_code}',
            'vadimpapusha2310@gmail.com',
            [user.email],
        )
        await state.update_data(code=rand_code)

        await state.set_state(Form.code)


@dp.message(Form.code)
async def process_code(message, state: FSMContext):
    data = await state.get_data()
    if data['code'] == message.text:
        user = data['user']
        user.telegram_registered = True
        user.chat_id = message.chat.id
        await sync_to_async(user.save)()
        await message.answer("Registration successful!")

        await state.clear()
    else:
        await message.answer("Incorrect code. Please try again.")

async def main():
    await dp.start_polling(bot)
