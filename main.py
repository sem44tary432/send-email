from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
import smtplib
import os
from dotenv import load_dotenv


def main():
    load_dotenv()
    msg = MIMEMultipart()
    msg["From"] = "eighWK.HVklfwqhLF1@yandex.ru"
    msg["To"] = "eighWK.HVklfwqhLF1@yandex.ru"
    msg["Subject"] = "Тестовое письмо 📧"
    process_modules = ["Основы Python", "GitHub", "API"]
    completed_modules = ["Командная строка", "Введение в Python", "Введение в JS", "WEB-разработка"]
    time = "2-3 года"

    if not completed_modules:
        text = f"Привет Мама(Папа), я занимаюсь в школе третье место уже {time}. Сейчас я работаю над модулями {process_modules}. Пока что я улучшаю свои навыки и узнаю много нового!"
    else:
        text = f"Привет Мама(Папа), я занимаюсь в школе третье место уже {time}. В процессе я выполнил модули: {completed_modules}! Сейчас я работаю над модулями {process_modules}. Обучение мне нравится, я получил море знаний!"
    msg.attach(MIMEText(text))
    server = smtplib.SMTP_SSL('smtp.yandex.ru',465)
    email = "eighWK.HVklfwqhLF1@yandex.ru"
    password = os.getenv("EMAIL_PASSWORD")
    server.login(email, password)
    server.sendmail(msg["From"], msg["To"], msg.as_string())
    server.quit()


if __name__ == '__main__':
    main()