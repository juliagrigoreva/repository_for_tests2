# Автоматизация тестирования интернет-магазина (Selenium + Pytest + Page Object)
Финальный проект по автоматизации UI-тестирования веб-приложения на Python с использованием паттерна проектирования **Page Object Model**.

## Стек технологий
Python 3
Selenium WebDriver
Pytest
ChromeDriver

## Структура проекта
```text
── pages/
   ─ base_page.py       # Базовый класс страницы
   ─ basket_page.py     # Методы и проверки страницы корзины
   ─ locators.py        # CSS-селекторы элементов для всех страниц
   ─ login_page.py      # Методы и проверки страницы входа и регистрации
   ─ main_page.py       # Класс главной страницы
   ─ product_page.py    # Методы и проверки карточки товара
── conftest.py          # Фикстуры для запуска браузера и обработки параметров (язык, браузер)
── pytest.ini           # Конфигурация Pytest и регистрация пользовательских меток
── requirements.txt     # Список зависимостей проекта
── test_main_page.py    # Тест-кейсы для главной страницы
── test_product_page.py # Тест-кейсы для страницы товара и корзины
```

## Установка и запуск

1. **Клонируйте репозиторий и перейдите в папку проекта:**
   ```bash
   git clone https://github.com/juliagrigoreva/repository_for_tests2.git
   ```

2. **Создайте и активируйте виртуальное окружение:**
   ```bash
   python -m venv .venv
   # Для Windows:
   .venv\Scripts\activate
      ```

3. **Установите зависимости:**
   ```bash
   pip install -r requirements.txt
   ```

## Запуск тестов

* **Запуск тестов для ревью (маркировка `need_review`):**
  ```bash
  pytest -v --tb=line -m need_review
  ```

* **Запуск всех тестов в проекте:**
  ```bash
  pytest -v -s
  ```

* **Запуск тестов с указанием языка интерфейса (например, английский или русский):**
  ```bash
  pytest -v --tb=line --language=en -m need_review
  ```