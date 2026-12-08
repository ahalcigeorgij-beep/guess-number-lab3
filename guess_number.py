"""Лабораторная работа №3. Игра «Угадай число».

Вариант №4. GUI-приложение на Tkinter.
"""

import random
import tkinter as tk
from tkinter import messagebox


class GuessNumberApp:
    """Приложение «Угадай число»."""

    MIN_NUMBER = 1
    MAX_NUMBER = 100

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Угадай число")
        self.root.geometry("420x260")
        self.root.minsize(360, 220)

        self.secret_number = 0
        self.attempts = 0

        self._create_menu()
        self._create_widgets()
        self.new_game()

    def _create_menu(self) -> None:
        """Создаёт главное меню приложения."""
        menubar = tk.Menu(self.root)

        game_menu = tk.Menu(menubar, tearoff=0)
        game_menu.add_command(label="Новая игра", command=self.new_game)
        game_menu.add_separator()
        game_menu.add_command(label="Выход", command=self.root.destroy)
        menubar.add_cascade(label="Игра", menu=game_menu)

        help_menu = tk.Menu(menubar, tearoff=0)
        help_menu.add_command(label="Правила", command=self.show_rules)
        help_menu.add_command(label="О программе", command=self.show_about)
        menubar.add_cascade(label="Справка", menu=help_menu)

        self.root.config(menu=menubar)

    def _create_widgets(self) -> None:
        """Создаёт виджеты и настраивает масштабирование."""
        main_frame = tk.Frame(self.root, padx=12, pady=12)
        main_frame.pack(fill=tk.BOTH, expand=True)

        # Растягиваем элементы при изменении размера окна.
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(3, weight=1)

        self.info_label = tk.Label(
            main_frame,
            text="Я загадал число от 1 до 100.",
            font=("Arial", 12),
        )
        self.info_label.grid(row=0, column=0, sticky="ew", pady=(0, 8))

        self.entry = tk.Entry(
            main_frame,
            font=("Arial", 14),
            justify="center",
        )
        self.entry.grid(row=1, column=0, sticky="ew", pady=(0, 8))

        self.check_button = tk.Button(
            main_frame,
            text="Проверить",
            command=self.check_guess,
        )
        self.check_button.grid(row=2, column=0, sticky="ew", pady=(0, 8))

        self.status_label = tk.Label(
            main_frame,
            text="",
            font=("Arial", 11),
            wraplength=380,
            justify="center",
        )
        self.status_label.grid(row=3, column=0, sticky="nsew")

        self.attempts_label = tk.Label(
            main_frame,
            text="Попыток: 0",
            font=("Arial", 10),
        )
        self.attempts_label.grid(row=4, column=0, sticky="ew", pady=(8, 0))

        self.entry.bind("<Return>", self._on_enter)
        self.entry.focus_set()

    def _on_enter(self, event=None) -> None:
        """Обрабатывает нажатие Enter в поле ввода."""
        self.check_guess()

    def new_game(self) -> None:
        """Начинает новую игру."""
        try:
            self.secret_number = random.randint(
                self.MIN_NUMBER,
                self.MAX_NUMBER,
            )
            self.attempts = 0
            self.status_label.config(
                text="Введите число и нажмите «Проверить»."
            )
            self.attempts_label.config(text="Попыток: 0")
            self.entry.delete(0, tk.END)
            self.check_button.config(state=tk.NORMAL)
            self.entry.focus_set()
        except Exception as error:
            messagebox.showerror(
                "Ошибка",
                f"Не удалось начать игру:\n{error}",
            )

    def check_guess(self) -> None:
        """Проверяет введённое число и обрабатывает ошибки ввода."""
        try:
            raw_value = self.entry.get().strip()

            if not raw_value:
                raise ValueError("Введите число.")

            guess = int(raw_value)

            if not self.MIN_NUMBER <= guess <= self.MAX_NUMBER:
                raise ValueError(
                    f"Число должно быть от {self.MIN_NUMBER} "
                    f"до {self.MAX_NUMBER}."
                )

            self.attempts += 1
            self.attempts_label.config(text=f"Попыток: {self.attempts}")

            if guess < self.secret_number:
                self.status_label.config(
                    text="Загаданное число больше."
                )
            elif guess > self.secret_number:
                self.status_label.config(
                    text="Загаданное число меньше."
                )
            else:
                self.status_label.config(
                    text=(
                        f"Вы угадали! Число: {self.secret_number}. "
                        f"Попыток: {self.attempts}."
                    )
                )
                self.check_button.config(state=tk.DISABLED)

            self.entry.delete(0, tk.END)
            self.entry.focus_set()

        except ValueError as error:
            messagebox.showwarning("Проверка ввода", str(error))
            self.entry.delete(0, tk.END)
            self.entry.focus_set()
        except Exception as error:
            messagebox.showerror(
                "Ошибка",
                f"Непредвиденная ошибка:\n{error}",
            )

    def show_rules(self) -> None:
        """Показывает правила игры."""
        messagebox.showinfo(
            "Правила",
            "Компьютер загадывает число от 1 до 100.\n"
            "Введите число и нажмите «Проверить».\n"
            "Программа подскажет: больше или меньше загаданное число.\n"
            "Цель — угадать число за минимальное число попыток.",
        )

    def show_about(self) -> None:
        """Показывает информацию о программе."""
        messagebox.showinfo(
            "О программе",
            "Лабораторная работа №3.\n"
            "Игра «Угадай число».\n"
            "Технология: Python + Tkinter.",
        )


def main() -> None:
    """Запускает приложение."""
    try:
        root = tk.Tk()
        GuessNumberApp(root)
        root.mainloop()
    except Exception as error:
        try:
            messagebox.showerror(
                "Критическая ошибка",
                f"Программа завершилась с ошибкой:\n{error}",
            )
        except Exception:
            print(f"Критическая ошибка: {error}")


if __name__ == "__main__":
    main()
