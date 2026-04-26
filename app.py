import streamlit as st
import requests

# Canlı backend adresi
BACKEND_URL = "https://smart-assistant-backend-pyoh.onrender.com"

# Sayfa ayarları
st.set_page_config(
    page_title="Akıllı Asistan",
    page_icon="🤖",
    layout="centered"
)

st.title("Akıllı Asistan")
st.write("Mesajınızı yazın. Asistan sizi yanıtlasın.")

# 1. Sohbet geçmişini session_state üzerinde tanımlayalım
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# 2. Backend'den geçmiş mesajları çekme fonksiyonu
def load_messages_from_backend():
    try:
        # URL sonundaki fazla slaşı temizlemek için f-string düzenlendi
        response = requests.get(f"{BACKEND_URL}/messages", timeout=10)
        if response.status_code == 200:
            data = response.json()
            return data.get("messages", [])
        return []
    except Exception as e:
        print(f"Hata: {e}")
        return []

# 3. Mesajı backend'e gönderme fonksiyonu
def send_message_to_backend(user_message):
    try:
        response = requests.post(
            f"{BACKEND_URL}/chat", 
            json={"user_message": user_message},
            timeout=15
        )
        if response.status_code == 200:
            return response.json()
        # Yazım hatası düzeltildi: assistant_response
        return {"assistant_response": "Sunucu hata döndürdü (Kod: " + str(response.status_code) + ")"}
    except requests.exceptions.ConnectionError:
        return {"assistant_response": "Backend servisine bağlanılamadı. Lütfen internetinizi veya URL'yi kontrol edin."}
    except Exception as e:
        return {"assistant_response": f"Beklenmedik bir hata oluştu: {str(e)}"}

# 4. Sayfa ilk açıldığında veritabanındaki mesajları bir kez çekelim
if len(st.session_state.chat_history) == 0:
    old_messages = load_messages_from_backend()
    for item in old_messages:
        # Backend'den gelen anahtar isimlerine göre eşleme (user_message ve assistant_response)
        st.session_state.chat_history.append({"role": "user", "content": item["user_message"]})
        st.session_state.chat_history.append({"role": "assistant", "content": item["assistant_response"]})

# 5. Sohbet geçmişini ekrana yazdıralım
for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# 6. Yeni mesaj girişi
user_input = st.chat_input("Mesajınızı yazın...")

if user_input:
    # Kullanıcı mesajını ekrana ve geçmişe ekle
    st.session_state.chat_history.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.write(user_input)

    # Backend'e gönder ve yanıtı al
    with st.spinner("Düşünüyor..."):
        result = send_message_to_backend(user_input)
        assistant_response = result.get("assistant_response", "Cevap alınamadı.")

    # Asistan yanıtını ekrana ve geçmişe ekle
    st.session_state.chat_history.append({"role": "assistant", "content": assistant_response})
    with st.chat_message("assistant"):
        st.write(assistant_response)
    
    # Sayfayı yenile ki yeni mesajlar düzgün yerleşsin (opsiyonel)
    st.rerun()

    #streamlit run app.py ile dosyamızı çalıştıralım kontrol edelim.
    #arayüzümüz localde backendimiz canlı da şakır şakır çalışıyor. 
    #hadi konteynıra paketleyip github a ordan da stream cloud a yükleyip canlıya alalım