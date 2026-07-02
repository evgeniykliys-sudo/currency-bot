# currency-bot

Telegram-бот с курсом валют ЦБ РФ.

## Запуск
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
```
Вписать токен от @BotFather в `.env`, затем:
```bash
python bot.py
```

## Команды бота
- `/start` — приветствие
- `/rate USD` — курс конкретной валюты
- `/rates` — курсы USD, EUR, CNY, GBP