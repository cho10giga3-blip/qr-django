import qrcode

url = "http://172.16.3.11:8000/q/"
img = qrcode.make(url)
img.save("my_qr.png")

print("saved:", url)