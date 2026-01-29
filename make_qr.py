import qrcode

url = "https://qr-django-pezy.onrender.com/q/"
img = qrcode.make(url)
img.save("public_qr.png")

print("QR created:", url)