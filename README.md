# Игровое меню (Pygame + GitHub Pages)

Простое меню на Python с [pygame-ce](https://github.com/pygame-community/pygame-ce). Сборка для браузера — через [pygbag](https://github.com/pygame-web/pygbag).

## Локальный запуск

```bash
pip install pygame-ce
python main.py
```

- **Играть** — экран-заглушка игры  
- **Настройки** — переключение звука (клавиша `S`)  
- **Выход** — закрыть окно  
- **ESC** — вернуться в меню  

## Публикация на GitHub Pages

1. Создайте репозиторий на [GitHub](https://github.com/new) (например `game`).
2. Загрузите этот проект:

   ```bash
   git init
   git add .
   git commit -m "Игровое меню на Pygame"
   git branch -M main
   git remote add origin https://github.com/ВАШ_ЛОГИН/game.git
   git push -u origin main
   ```

3. В репозитории: **Settings → Actions → General → Workflow permissions** → включите **Read and write permissions**.
4. Дождитесь завершения workflow **Build and deploy to GitHub Pages** во вкладке **Actions** (запускается при push в `main`).
5. **Settings → Pages** → Source: **Deploy from a branch** → Branch: **gh-pages** → `/ (root)` → Save.

Игра откроется по адресу:

`https://ВАШ_ЛОГИН.github.io/game/`

(замените `game` на имя вашего репозитория)

## Тест в браузере до публикации

```bash
pip install pygbag pygame-ce
python -m pygbag .
```

Откройте в браузере ссылку из вывода команды (обычно `http://localhost:8000`).

## Структура

| Файл | Назначение |
|------|------------|
| `main.py` | Меню и логика игры |
| `requirements.txt` | Зависимости для CI и pygbag |
| `.github/workflows/deploy-gh-pages.yml` | Автосборка и выкладка на Pages |
