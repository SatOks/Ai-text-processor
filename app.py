import tkinter as tk
from tkinter import scrolledtext, messagebox, filedialog
import requests
import os
from typing import Optional
from dotenv import load_dotenv

# Завантаження змінних середовища з .env файлу
load_dotenv()


class TextProcessorApp:
    """Головний клас додатку для обробки тексту через AI."""
    
    def __init__(self, root):
        self.root = root
        self.root.title("Text Processor — AI Assistant")
        self.root.geometry("900x700")
        self.root.resizable(True, True)
        
        # Завантаження API ключа з .env файлу
        self.api_key = os.getenv("OPENROUTER_API_KEY", "")
        self.api_url = "https://openrouter.ai/api/v1/chat/completions"
        self.model = "gpt-4o-mini"
        
        # Перевірка завантаження API ключа
        if not self.api_key:
            print("⚠️ УВАГА: API ключ не завантажено з .env файлу!")
        else:
            print(f"✓ API ключ завантажено: {self.api_key[:20]}...")
        
        self._setup_colors()
        self._create_widgets()
        self._bind_shortcuts()
    
    def _setup_colors(self):
        """Налаштування кольорової палітри додатку."""
        self.bg_main = "#f5f5f5"
        self.bg_input = "#ffffff"
        self.bg_output = "#fafafa"
        self.bg_button = "#2c3e50"
        self.bg_button_hover = "#34495e"
        self.fg_text = "#2c3e50"
        self.accent_blue = "#3498db"
        self.accent_green = "#27ae60"
        self.accent_orange = "#e67e22"
        
        self.root.configure(bg=self.bg_main)
    
    def _create_widgets(self):
        """Створення всіх елементів інтерфейсу."""
        # Головний контейнер
        main_frame = tk.Frame(self.root, bg=self.bg_main)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Заголовок з кнопкою відкриття файлу
        header_frame = tk.Frame(main_frame, bg=self.bg_main)
        header_frame.pack(fill=tk.X, pady=(0, 20))
        
        title = tk.Label(
            header_frame, 
            text="✨ AI Text Processor",
            font=("Segoe UI", 20, "bold"),
            bg=self.bg_main,
            fg=self.fg_text
        )
        title.pack(side=tk.LEFT)
        
        btn_open = tk.Button(
            header_frame,
            text="📂 Відкрити файл",
            command=self.open_file,
            bg=self.bg_button,
            fg="white",
            font=("Segoe UI", 10),
            relief=tk.FLAT,
            padx=15,
            pady=8,
            cursor="hand2"
        )
        btn_open.pack(side=tk.RIGHT, padx=5)
        self._add_hover_effect(btn_open)
        
        # Поле для введення тексту
        input_label = tk.Label(
            main_frame, 
            text="Введіть текст:",
            font=("Segoe UI", 11, "bold"),
            bg=self.bg_main,
            fg=self.fg_text
        )
        input_label.pack(anchor="w", pady=(0, 5))
        
        input_frame = tk.Frame(main_frame, bg=self.bg_input, relief=tk.SOLID, bd=1)
        input_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 20))
        
        self.input_text = scrolledtext.ScrolledText(
            input_frame,
            font=("Consolas", 10),
            wrap=tk.WORD,
            bg=self.bg_input,
            fg=self.fg_text,
            relief=tk.FLAT,
            padx=10,
            pady=10,
            insertbackground=self.accent_blue
        )
        self.input_text.pack(fill=tk.BOTH, expand=True)
        self._create_context_menu(self.input_text)
        
        # Кнопки дій (Summarize, Translate, Rephrase)
        buttons_frame = tk.Frame(main_frame, bg=self.bg_main)
        buttons_frame.pack(pady=15)
        
        buttons_config = [
            ("📝 Summarize", self.summarize_text, self.accent_green),
            ("🌐 Translate", self.translate_text, self.accent_blue),
            ("✍️ Rephrase", self.rephrase_text, self.accent_orange)
        ]
        
        for text, command, color in buttons_config:
            btn = tk.Button(
                buttons_frame,
                text=text,
                command=command,
                bg=color,
                fg="white",
                font=("Segoe UI", 11, "bold"),
                relief=tk.FLAT,
                width=18,
                height=2,
                cursor="hand2"
            )
            btn.pack(side=tk.LEFT, padx=8)
            self._add_hover_effect(btn, color)
        
        # Поле для виведення результату
        output_label = tk.Label(
            main_frame, 
            text="Результат:",
            font=("Segoe UI", 11, "bold"),
            bg=self.bg_main,
            fg=self.fg_text
        )
        output_label.pack(anchor="w", pady=(0, 5))
        
        output_frame = tk.Frame(main_frame, bg=self.bg_output, relief=tk.SOLID, bd=1)
        output_frame.pack(fill=tk.BOTH, expand=True)
        
        self.output_text = scrolledtext.ScrolledText(
            output_frame,
            font=("Consolas", 10),
            wrap=tk.WORD,
            bg=self.bg_output,
            fg=self.fg_text,
            relief=tk.FLAT,
            padx=10,
            pady=10
        )
        self.output_text.pack(fill=tk.BOTH, expand=True)
        self._create_context_menu(self.output_text)
        
        # Статус-бар внизу вікна
        self.status_label = tk.Label(
            self.root,
            text="✓ Готово до роботи",
            font=("Segoe UI", 9),
            bg=self.bg_main,
            fg=self.fg_text,
            anchor="w",
            padx=20,
            pady=5
        )
        self.status_label.pack(side=tk.BOTTOM, fill=tk.X)
    
    def _add_hover_effect(self, button, base_color=None):
        """Додає ефект зміни кольору при наведенні на кнопку."""
        if base_color is None:
            base_color = self.bg_button
        
        def on_enter(e):
            if base_color == self.accent_green:
                button.config(bg="#229954")
            elif base_color == self.accent_blue:
                button.config(bg="#2980b9")
            elif base_color == self.accent_orange:
                button.config(bg="#d35400")
            else:
                button.config(bg=self.bg_button_hover)
        
        def on_leave(e):
            button.config(bg=base_color)
        
        button.bind("<Enter>", on_enter)
        button.bind("<Leave>", on_leave)
    
    def _bind_shortcuts(self):
        """Прив'язує гарячі клавіші."""
        self.root.bind('<Control-o>', lambda e: self.open_file())
        self.root.bind('<Control-O>', lambda e: self.open_file())
    
    def _create_context_menu(self, text_widget):
        """Створює контекстне меню для текстового поля (правий клік миші)."""
        context_menu = tk.Menu(text_widget, tearoff=0)
        context_menu.add_command(label="Вирізати", command=lambda: text_widget.event_generate("<<Cut>>"))
        context_menu.add_command(label="Копіювати", command=lambda: text_widget.event_generate("<<Copy>>"))
        context_menu.add_command(label="Вставити", command=lambda: text_widget.event_generate("<<Paste>>"))
        context_menu.add_separator()
        context_menu.add_command(label="Виділити все", command=lambda: text_widget.tag_add("sel", "1.0", "end"))
        
        def show_context_menu(event):
            try:
                context_menu.tk_popup(event.x_root, event.y_root)
            finally:
                context_menu.grab_release()
        
        text_widget.bind("<Button-3>", show_context_menu)
    
    def open_file(self):
        """Відкриває діалог вибору файлу та завантажує його вміст."""
        file_path = filedialog.askopenfilename(
            title="Відкрити файл",
            filetypes=[
                ("Текстові файли", "*.txt"),
                ("Markdown файли", "*.md"),
                ("Python файли", "*.py"),
                ("Всі файли", "*.*")
            ]
        )
        
        if file_path:
            try:
                with open(file_path, 'r', encoding='utf-8') as file:
                    content = file.read()
                    self.input_text.delete("1.0", tk.END)
                    self.input_text.insert("1.0", content)
                    self.status_label.config(text=f"✓ Завантажено: {os.path.basename(file_path)}")
            except UnicodeDecodeError:
                try:
                    with open(file_path, 'r', encoding='cp1251') as file:
                        content = file.read()
                        self.input_text.delete("1.0", tk.END)
                        self.input_text.insert("1.0", content)
                        self.status_label.config(text=f"✓ Завантажено: {os.path.basename(file_path)}")
                except Exception as e:
                    messagebox.showerror("Помилка", f"Не вдалося прочитати файл:\n{str(e)}")
            except Exception as e:
                messagebox.showerror("Помилка", f"Не вдалося відкрити файл:\n{str(e)}")
    
    def _get_input_text(self) -> Optional[str]:
        """Отримує текст з поля введення."""
        text = self.input_text.get("1.0", tk.END).strip()
        if not text:
            messagebox.showwarning("Попередження", "Будь ласка, введіть текст!")
            return None
        return text
    
    def _check_api_key(self) -> bool:
        """Перевіряє наявність API ключа."""
        if not self.api_key:
            messagebox.showerror(
                "Помилка",
                "API ключ не знайдено!\n\nВстановіть змінну середовища OPENROUTER_API_KEY"
            )
            return False
        return True
    
    def _call_api(self, prompt: str) -> Optional[str]:
        """Відправляє запит до OpenRouter API та отримує відповідь."""
        if not self._check_api_key():
            return None
        
        self.status_label.config(text="⏳ Обробка запиту...")
        self.root.update_idletasks()
        
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        data = {
            "model": self.model,
            "messages": [{"role": "user", "content": prompt}]
        }
        
        try:
            response = requests.post(self.api_url, headers=headers, json=data, timeout=30)
            response.raise_for_status()
            
            result = response.json()
            content = result["choices"][0]["message"]["content"]
            self.status_label.config(text="✓ Готово!")
            return content
        
        except requests.exceptions.Timeout:
            messagebox.showerror("Помилка", "Час очікування відповіді минув!")
            self.status_label.config(text="✗ Помилка: Timeout")
            return None
        
        except requests.exceptions.RequestException as e:
            messagebox.showerror("Помилка", f"Помилка запиту:\n{str(e)}")
            self.status_label.config(text="✗ Помилка запиту")
            return None
        
        except (KeyError, IndexError) as e:
            messagebox.showerror("Помилка", f"Помилка обробки відповіді:\n{str(e)}")
            self.status_label.config(text="✗ Помилка відповіді")
            return None
    
    def _display_result(self, result: Optional[str]):
        """Відображає результат у полі виведення."""
        self.output_text.delete("1.0", tk.END)
        if result:
            self.output_text.insert("1.0", result)
    
    def summarize_text(self):
        """Створює стислий переказ тексту."""
        text = self._get_input_text()
        if not text:
            return
        
        prompt = f"Summarize the following text concisely:\n\n{text}"
        result = self._call_api(prompt)
        self._display_result(result)
    
    def translate_text(self):
        """Перекладає текст українською мовою."""
        text = self._get_input_text()
        if not text:
            return
        
        prompt = f"Translate the following text to Ukrainian:\n\n{text}"
        result = self._call_api(prompt)
        self._display_result(result)
    
    def rephrase_text(self):
        """Переписує текст у природнішій формі."""
        text = self._get_input_text()
        if not text:
            return
        
        prompt = f"Rephrase the following text in a more natural and fluent way:\n\n{text}"
        result = self._call_api(prompt)
        self._display_result(result)


def main():
    root = tk.Tk()
    app = TextProcessorApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
