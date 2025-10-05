import math

def safe_calculator(func):
    def wrapper(expression):
        try:
            allowed_chars = "0123456789+-*/(). "
            if any(ch not in allowed_chars for ch in expression):
                raise ValueError("Вираз містить заборонені символи!")

            result = func(expression)
            return f"Результат: {result}"
        except ZeroDivisionError:
            return "Помилка: ділення на нуль!"
        except SyntaxError:
            return "Помилка: синтаксична помилка у виразі!"
        except Exception as e:
            return f"Помилка: {e}"
    return wrapper


@safe_calculator
def calculate(expression):
    return eval(expression, {"__builtins__": None}, {"math": math})

print(calculate("2 + 2"))
print(calculate("10 / 0"))
print(calculate("5 + (3 * 2"))
print(calculate("math.sqrt(16)"))
print(calculate("5 + abc"))
