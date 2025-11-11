# ✨ AI Text Processor

<div align="center">

![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-green.svg)
![OpenRouter](https://img.shields.io/badge/API-OpenRouter-orange.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

Потужний Python-додаток з сучасним графічним інтерфейсом для обробки тексту за допомогою штучного інтелекту.

[Особливості](#-особливості) •
[Встановлення](#-встановлення) •
[Використання](#-використання) •
[Налаштування](#-налаштування)

</div>

---

## 📸 Скріншот

![AI Text Processor Interface](https://via.placeholder.com/800x600?text=AI+Text+Processor)
*Сучасний та зручний інтерфейс для роботи з текстом*

## ✨ Особливості

- 📝 **Summarize** — Створення стислого переказу тексту
- 🌐 **Translate** — Переклад тексту українською мовою
- ✍️ **Rephrase** — Переформулювання тексту у природнішій формі
- 📂 **Відкриття файлів** — Підтримка .txt, .md, .py та інших форматів
- 🎨 **Сучасний дизайн** — Приємний flat-дизайн з hover-ефектами
- ⌨️ **Гарячі клавіші** — Ctrl+V для вставки, Ctrl+O для відкриття файлів
- 🖱️ **Контекстне меню** — Правий клік для швидких дій
- 🔐 **Безпека** — API ключ зберігається в .env файлі

## 🚀 Встановлення

### 1. Клонування репозиторію

```bash
git clone https://github.com/yourusername/ai-text-processor.git
cd ai-text-processor
```

### 2. Встановлення залежностей

```bash
pip install -r requirements.txt
```

### 3. Налаштування API ключа

Створіть файл `.env` в кореневій директорії проекту:

```env
OPENROUTER_API_KEY=your_api_key_here
```

> 💡 **Де отримати API ключ?**
> 1. Зареєструйтеся на [OpenRouter](https://openrouter.ai/)
> 2. Перейдіть на https://openrouter.ai/keys
> 3. Створіть новий API ключ
> 4. Скопіюйте його в `.env` файл

## 💻 Використання

### Запуск додатку

```bash
python app.py
```

### Основні функції

1. **Введення тексту**
   - Введіть або вставте текст у верхнє поле (Ctrl+V)
   - Або відкрийте файл через кнопку "📂 Відкрити файл" (Ctrl+O)

2. **Обробка тексту**
   - `📝 Summarize` — для стислого переказу
   - `🌐 Translate` — для перекладу українською
   - `✍️ Rephrase` — для переформулювання

3. **Результат**
   - Перегляньте результат у нижньому полі
   - Скопіюйте через контекстне меню (правий клік)

### Гарячі клавіші

| Клавіші | Дія |
|---------|-----|
| `Ctrl + V` | Вставити текст |
| `Ctrl + O` | Відкрити файл |
| `Ctrl + C` | Копіювати виділений текст |
| `Правий клік` | Контекстне меню |

## 📁 Структура проекту

```
ai-text-processor/
│
├── app.py                 # Основний код додатку
├── requirements.txt       # Залежності Python
├── .env                   # Конфігурація (не додається в git)
├── .env.example          # Приклад конфігурації
├── .gitignore            # Ігноровані файли
└── README.md             # Документація
```

## ⚙️ Налаштування

### Зміна моделі AI

Відредагуйте файл `app.py` (рядок 23):

```python
self.model = "gpt-4o-mini"  # Змініть на іншу модель
```

Доступні моделі на [OpenRouter](https://openrouter.ai/models).

### Налаштування кольорів

Змініть кольорову схему в методі `_setup_colors()` (рядок 32-40):

```python
self.bg_main = "#f5f5f5"          # Основний фон
self.accent_blue = "#3498db"       # Синій акцент
self.accent_green = "#27ae60"      # Зелений акцент
self.accent_orange = "#e67e22"     # Помаранчевий акцент
```

## 🛠️ Технології

- **Python 3.7+** — Мова програмування
- **Tkinter** — Графічний інтерфейс
- **Requests** — HTTP запити
- **python-dotenv** — Робота з .env файлами
- **OpenRouter API** — Доступ до LLM моделей

## 📋 Вимоги

- Python 3.7 або новіше
- Інтернет-з'єднання
- OpenRouter API ключ
- Windows/Linux/macOS

## 🐛 Відомі проблеми

- При першому запуску можливе повільне завантаження UI
- Великі файли (>1MB) можуть завантажуватись повільно
- Таймаут API запитів встановлено на 30 секунд

## 🤝 Внесок

Будь-які внески вітаються! Якщо ви хочете покращити проект:

1. Зробіть Fork репозиторію
2. Створіть нову гілку (`git checkout -b feature/AmazingFeature`)
3. Зробіть коміт змін (`git commit -m 'Add some AmazingFeature'`)
4. Відправте в гілку (`git push origin feature/AmazingFeature`)
5. Відкрийте Pull Request

## 📝 Ліцензія

Цей проект розповсюджується під ліцензією MIT. Дивіться файл `LICENSE` для деталей.

## 👨‍💻 Автор

**Your Name**

- GitHub: [@yourusername](https://github.com/yourusername)
- Email: your.email@example.com

## 🙏 Подяки

- [OpenRouter](https://openrouter.ai/) за надання доступу до LLM моделей
- [Python Tkinter](https://docs.python.org/3/library/tkinter.html) за GUI фреймворк
- Всім контриб'юторам проекту

---

<div align="center">

**Зробив з ❤️ для спільноти**

⭐ Поставте зірку, якщо проект виявився корисним!

</div>

