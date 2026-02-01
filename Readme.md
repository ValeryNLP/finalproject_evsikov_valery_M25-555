# ValutaTrade

ValutaTrade - это консольное приложение для торговли валютами и криптовалютами.

## Установка

```bash
poetry install
make install
```
## Запуск
```bash
poetry run project
make project
```

## Структура проекта

```
finalproject_evsikov_valery_M25-555/
├── data/                       # Данные: JSON-файлы с пользователями, портфелями, курсами
│   ├── users.json                  # Пользователи
│   ├── portfolios.json             # Портфели
│   ├── rates.json                  # Кэш курсов
|   ├── actions.log                 # Логирование для операций buy/selll
|   ├── parser.log                  # Логирование для операций update-rates
│   └── exchange_rates.json         # История курсов
├── valutatrade_hub/            # Основная логика
│   ├── core/                   # Бизнес-логика:
│   │   ├── models.py               # Модели (User, Wallet, Portfolio...)
│   │   ├── usecases.py             # Функции (buy, sell, get_rate...)
│   │   └── utils.py                # Утилиты (is_fresh, fetch_rate)
│   ├── infra/                  # Инфраструктура:
│   │   ├── database.py             # DatabaseManager
│   │   └── settings.py             # SettingsLoader
│   ├── parser_service/         # Парсер курсов
│   │   ├── config.py               # Конфиг API
│   │   ├── api_clients.py          # Клиенты (CoinGecko, ExchangeRate)
│   │   ├── updater.py              # Обновление курсов
│   │   ├── storage.py              # Хранение
│   │   └── scheduler.py            # Планировщик
│   ├── cli/                    # CLI-интерфейс
│   │   └── interface.py            # process_command, run_cli
│   ├── decorators.py           # @log_action
│   └── logging_config.py       # Настройка логов
├── Makefile                    # Команды (install, project, lint)
├── pyproject.toml              # Зависимости и конфиг Poetry
├── README.md                   # Документация
└── .env.example                # Пример .env с API-ключами
```

## Общие команды

- `register --username NAME --password PASS` — регистрация пользователя.
- `login --username NAME --password PASS` - вход в систему.
- `show-portfolio` - просмотр портфеля.
- `buy --currency CODE --amount AMOUNT` - покупка валюты (CODE: BTC, USD и т.д.).
- `sell --currency CODE --amount AMOUNT` - продажа валюты.
- `get-rate --from CODE1 --to CODE2` - курс валюты (например, BTC→USD). Тут также происходит проверка на актульность курса валют за счёт TTL 
- `update-rates` - обновление курсов (или update-rates --source coingecko). Обновление идёт в кэш, а именно в rates.json.
- `show-rates` - список курсов (или show-rates --currency RUB --top 5).
- `help` - вывод справочной информации.
- `exit` или `quit` - выход из программы.

## Демонстрация
[Демо](https://asciinema.org/a/BthsxkxUwhiY39Fo)
