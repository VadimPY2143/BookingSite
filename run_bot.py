import os
import django
import asyncio

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "Django.settings")
django.setup()

from TG_bot.views import main

if __name__ == "__main__":
    asyncio.run(main())
