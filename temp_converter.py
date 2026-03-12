"""
Temperature Converter (Celsius <-> Fahrenheit)

Инструкции по запуску:
  - Windows (PowerShell):
      python .\temp_converter.py
  - Linux/macOS:
      python3 ./temp_converter.py

Скрипт без зависимостей. Предлагает выбрать направление конвертации:
  1) Цельсий -> Фаренгейт
  2) Фаренгейт -> Цельсий

Затем запрашивает значение температуры, валидирует ввод и выводит результат.
"""

from __future__ import annotations

import sys


def c_to_f(celsius: float) -> float:
    return (celsius * 9.0 / 5.0) + 32.0


def f_to_c(fahrenheit: float) -> float:
    return (fahrenheit - 32.0) * 5.0 / 9.0


def parse_float(user_input: str) -> float:
    """
    Парсит число с поддержкой:
    - лишних пробелов
    - десятичной запятой (например, "36,6")

    Выбрасывает ValueError с понятным текстом при ошибке.
    """
    if user_input is None:
        raise ValueError("Пустой ввод.")

    s = user_input.strip()
    if not s:
        raise ValueError("Пустой ввод.")

    # Поддержка десятичной запятой.
    s = s.replace(",", ".")

    try:
        value = float(s)
    except ValueError as exc:
        raise ValueError("Введите число (например, 25, 25.5 или -10).") from exc

    if value != value:  # NaN
        raise ValueError("Значение NaN недопустимо.")
    if value in (float("inf"), float("-inf")):
        raise ValueError("Слишком большое по модулю значение.")

    return value


def prompt_choice() -> str:
    """
    Возвращает выбранное направление:
      "1" для C->F
      "2" для F->C
    """
    while True:
        print("Выберите конвертацию температуры:")
        print("  1) Цельсий -> Фаренгейт")
        print("  2) Фаренгейт -> Цельсий")
        choice = input("Ваш выбор (1/2): ").strip()

        if choice in {"1", "2"}:
            return choice

        print("Ошибка: введите 1 или 2.\n")


def prompt_temperature(prompt: str) -> float:
    while True:
        raw = input(prompt)
        try:
            return parse_float(raw)
        except ValueError as err:
            print(f"Ошибка: {err}\n")


def main() -> int:
    # На Windows некоторые терминалы по умолчанию отображают UTF-8 некорректно.
    # Переопределяем кодировку вывода/ошибок, чтобы русский текст печатался нормально.
    try:
        sys.stdout.reconfigure(encoding="utf-8")  # type: ignore[attr-defined]
        sys.stderr.reconfigure(encoding="utf-8")  # type: ignore[attr-defined]
    except Exception:
        pass

    try:
        choice = prompt_choice()

        if choice == "1":
            c = prompt_temperature("Введите температуру в °C: ")
            f = c_to_f(c)
            print(f"\nРезультат: {c:.2f} °C = {f:.2f} °F")
        else:
            f = prompt_temperature("Введите температуру в °F: ")
            c = f_to_c(f)
            print(f"\nРезультат: {f:.2f} °F = {c:.2f} °C")

        return 0
    except (KeyboardInterrupt, EOFError):
        print("\nВвод прерван.")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())

