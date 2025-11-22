import logging

logging.basicConfig(
    filename='app.log',
    level=logging.ERROR,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def divide(a, b):
    try:
        return a / b
    except Exception as e:
        logging.error(f"Помилка під час ділення: {e}")
        print("Сталася помилка! Деталі записано у файл app.log")
        return None

result = divide(10, 0)
print("Результат:", result)