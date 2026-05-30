from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from dotenv import load_dotenv
import smtplib
import os


def main():
    load_dotenv()
    msg = MIMEMultipart()
    msg["From"] = "boroushko@yandex.by"
    msg["To"] = "boroushko@yandex.by"
    msg["Subject"] = "Мои успехи в школе программирования"

    progress_modules = [
        "Основы Python",
        "GitHub",
        "API"
    ]

    passed_modules = [
        "Командная строка",
        "Введение в Python",
        "Введение в JS",
        "WEB-разработка"
    ]

    time = "3 месяца"

    answer = input("Есть ли у тебя пройденные модули? (да/нет): ").strip().lower()
    if answer == "да":
        text_content = f"Привет Мама и Папа, я занимаюсь в школе третье место уже {time}. Сейчас закончил работу на модулями: {', '.join(passed_modules)} и в данный момент работаю над модулями: {', '.join(progress_modules)}. Пока что я улучшаю свои навыки и узнаю много нового!"
    elif answer == "нет":
        text_content = f"Привет Мама и Папа, я занимаюсь в школе третье место уже {time}. Сейчас я работаю над модулями: {', '.join(progress_modules)}."
    else:
        print("Вы ввели что-то другое. Ваше сообщение отправится с модулями в прогрессе.")
        text_content = f"Привет Мама и Папа, я занимаюсь в школе третье место уже {time}. Сейчас я работаю над модулями: {', '.join(progress_modules)}."
    msg.attach(MIMEText(text_content, "plain"))
        
    login = "boroushko@yandex.by"
    password = os.getenv("PASSWORD")
    server = smtplib.SMTP('smtp.yandex.by', 587)

    server.starttls()
    server.login(login, password)
    server.sendmail(msg["From"], msg["To"], msg.as_string())
    print("Письмо успешно отправлено!")

    server.quit()

    
if __name__ == '__main__':
    main()