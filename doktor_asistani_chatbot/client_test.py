import requests

API_URL = "http://127.0.0.1:8000/chat"#local

name = input('Adınız:')
age = int(input('Yaşınız:'))
history = input('Sağlık geçmişiniz:')

print('sohbet başladı. Çıkmak için q yazın.')

while True:
    user_msg = input(f"{name}: ")

    if user_msg.lower() == "q":
        break

    payload = {
        "name": name,
        "age": age,
        "history": history,
        "message": user_msg
    }

    try:
        response = requests.post(API_URL, json=payload, timeout=15)

        if response.status_code == 200: #200 başarılı kod
            print(f"Doktor asistanı: {response.json()["response"]}")
        else:
            print("hata", response.status_code, response.text)
    except requests.exceptions.RequestException as e:
        print("bağlantı hatası")