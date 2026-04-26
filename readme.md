Backend kısmını hallettik şimdi sıra kullanıcı arayüzünü hazırlamaya geldi.
*streamlit iel chatbot arayüzü geliştirme işlemi yapacağız.
*frontend uygulamasını docker ile test et
*github a yükle ve canlıya al

1. app.py dosyasını oluşturarak devam ediyoruz. fastapi endpointimize bağlanan basit bir chatbot arayüzü geliştireceğiz.

Sanal ortamımızı kuralım
*python -m venv venv 
*.\Scripts\activate

Kütüphane kurulumlarını yapalım.

*pip install streamlit requests

app.py içerisinde kodumuzu tamamladıktan sonra streamlit run app:py ile çalıştırdık test ettik. sonuç başarılı

2. docker ile localde çalıştırıp github a yükleyeceğiz.
requirements.txt dosyasını oluşturup içerisime streamlit ve requests kütüphane isimlerini yazıyoruz.

Dockerfile oluşturuyoruz.İçerisine kodu yazdıktan sonra build etmek için 

"docker build -t smart-assistant-frontend ." kodunu çalıştırıyoruz. Docker desktop açık olmalı tabikine. sonrasında projeyi ayağa kaldırmak için 

"docker run -d -p 8501:8501 --name smart-assistant-frontend-container smart-assistant-frontend"  kodunu çalıştırıyoruz.

http://localhost:8501 url adresinden kontrol ediyoruz.

Çalıştığını görüyorum ve github a yüklüyoruz.bunun için githubdan repo oluşturup yükeleme kodlarını alıyoruz ve sıra ile bu kodları çalıştırıyoruz.

.gitignore dosyasını oluşturup kopyalanmayacak dosyaları belirtiyoruz.


git init
git add .
git add README .
git commit -m "first commit"
git branch -M main
git remote add origin https://github.com/azem46/smart-assistant-frontend.git
git push -u origin main


