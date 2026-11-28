# Дипломный проект по курсу "Инженер по тестированию"

Автоматизация тестирования комплексного веб-сервиса покупки тура **"Путешествие дня"**, взаимодействующего с СУБД **MySQL 8.0** и симулятором банковских сервисов.

## Документация проекта
* [План автоматизации тестирования (`Plan.md`)](Plan.md)
* [Отчет по итогам тестирования (`Report.md`)](Report.md)
* [Отчет по итогам автоматизации (`Summary.md`)](Summary.md)
* [Баг-репорты по найденным дефектам (`Issues`)](https://github.com/Moncherperi/qa-python-diplom/issues)

## Инструкция по запуску проекта и автотестов

### Предварительные требования
* Установленный **Docker Desktop**
* **Python 3.10+**
* Браузер **Google Chrome**
* Утилита **Allure** (для просмотра HTML-отчета)

### Шаги запуска
1. **Клонировать репозиторий и перейти в папку проекта:**
   ```bash
   git clone https://github.com
   cd qa-python-diplom

2. **Создать виртуальное окружение и установить зависимости:**
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. **Запустить контейнеры с приложением, эмулятором банка и БД MySQL:**
   ```bash
   docker-compose up -d
   ```
   *(Дождаться полного запуска приложения на `http://localhost:8080`, при необходимости выполнить `docker-compose restart`).*

4. **Запустить автотесты с формированием результатов Allure:**
   ```bash
   pytest --alluredir=allure-results --clean-alluredir
   ```

5. **Открыть отчет Allure в браузере:**
   ```bash
   allure serve allure-results
   ```

### Запуск автотестов на PostgreSQL (опционально)
По умолчанию приложение и тесты используют **MySQL 8.0**. Для переключения на **PostgreSQL 15**:
* **Windows (PowerShell):**
  ```powershell
  \$env:DB_URL="jdbc:postgresql://postgres:5432/app"; docker-compose up -d aqa-shop
  \$env:DB_TYPE="postgres"; pytest --alluredir=allure-results --clean-alluredir
  ```