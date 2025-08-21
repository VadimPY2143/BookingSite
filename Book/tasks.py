from aiogram import Bot
from celery import shared_task
from django.core.mail import EmailMultiAlternatives
from Django import settings
import asyncio
import os
from dotenv import load_dotenv

@shared_task
def send_html_mail(plain_message, html_message, email):
    message = EmailMultiAlternatives(
        subject='Booking Confirmation',
        body=plain_message,
        from_email=settings.EMAIL_HOST_USER,
        to=[email],
    )
    message.attach_alternative(html_message, 'text/html')
    message.send()

load_dotenv()
token = os.getenv("TG_BOT_TOKEN")
bot = Bot(token=token)

@shared_task
def send_info_telegram_message(chat_id, message, photo_url):
    async def send():
        bot = Bot(token=token)
        await bot.send_message(chat_id=chat_id, text=message)
        await bot.send_photo(chat_id=chat_id, photo=photo_url)
        await bot.session.close()

    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    loop.run_until_complete(send())