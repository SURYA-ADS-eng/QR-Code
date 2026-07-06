import qrcode

data = "tel:+919489228075"

img = qrcode.make(data)

img.save("qr code/phone_qr.png")

print("Phone QR code generated successfully!")