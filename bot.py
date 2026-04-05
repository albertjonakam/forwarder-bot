import asyncio
from telethon import TelegramClient, events

# НАСТРОЙКИ (ЗАМЕНИТЬ НА СВОИ)
api_id = 12345
api_hash = 'твой_api_hash'
bot_token = 'твой_токен_бота'

# КАНАЛЫ (ЗАМЕНИТЬ)
SOURCE_CHANNEL = -1001234567890
TARGET_CHANNEL = -1009876543210

client = TelegramClient('user', api_id, api_hash)

async def main():
    await client.start()
    print("Бот запущен")

    @client.on(events.NewMessage(chats=[SOURCE_CHANNEL]))
    async def forward(event):
        try:
            await client.send_message(TARGET_CHANNEL, event.message)
            print("Переслано")
        except Exception as e:
            print(f"Ошибка: {e}")

    await client.run_until_disconnected()

asyncio.run(main())