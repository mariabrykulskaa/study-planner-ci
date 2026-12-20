# Study Planner

Небольшой HTTP API делит время на занятия поровну между темами. Если минуты не делятся нацело, первые темы получают по одной дополнительной минуте.

```sh
python3 -m app.server
curl 'http://127.0.0.1:8000/plan?minutes=25&topics=3'
# {"minutes_per_topic": [9, 8, 8]}
```

`GET /health` проверяет готовность сервера. Для `/plan` укажи от 1 до 100 тем, от одной минуты на тему и до 1440 минут всего.

Для локальной проверки установи зависимости из `requirements-dev.txt` и выполни команды из пайплайна.

```sh
python -m pip install -r requirements-dev.txt
python -m ruff check app tests
python -m ruff format --check app tests
python -m pytest --cov=app
```

GitHub Actions запускает линтер и тесты на pull request и при отправке коммита в `main`. После тестов workflow собирает Docker-образ с тегом коммита, запускает его в отдельном контейнере и ждёт успешного ответа от `/health`. После проверки образ публикуется в GitHub Container Registry при запуске из ветки того же репозитория. Тег образа указан в отчёте запуска на вкладке **Actions**. Сам образ находится в **Packages**.

Чтобы GitHub разрешал слияние в `main` только после успешного запуска, добавь обязательные проверки **Lint and tests** и **Build and verify container** в правила защиты ветки. Для сдачи нужны ссылки на репозиторий, успешный запуск pull request и опубликованный образ.
