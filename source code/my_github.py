import qrcode

data = "https://www.github.com/SURYA-ADS-eng/"

img = qrcode.make(data)

img.save("qr code/github_qr.png")

print("GitHub QR code generated successfully!")