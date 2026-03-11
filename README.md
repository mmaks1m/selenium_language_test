# Selenium Language Tests

Проект для демонстрации запуска автотестов с поддержкой разных языков интерфейса. Тест проверяет наличие кнопки добавления в корзину на странице товара, язык интерфейса задаётся через параметр командной строки `--language`.

## Структура репозитория

- `conftest.py` – фикстура `browser`, которая считывает параметр `--language` и запускает Chrome с нужной локалью.
- `test_items.py` – тест, проверяющий наличие кнопки добавления в корзину на странице `http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/`.
- `requirements.txt` – список зависимостей проекта.

## Требования

- Python 3.7+
- ChromeDriver (должен быть в PATH или указан отдельно)

## Установка и запуск

1. **Клонируйте репозиторий**: `git clone https://github.com/mmaks1m/selenium_language_test.git` и перейдите в папку `cd selenium_language_test`.

2. **Создайте виртуальное окружение**: `python -m venv venv`

3. **Активируйте виртуальное окружение**:
   - Windows: `venv\Scripts\activate`
   - Linux/macOS: `source venv/bin/activate`

4. **Установите зависимости**: `pip install -r requirements.txt`

5. **Запустите тест**: `pytest --language=en test_items.py`
