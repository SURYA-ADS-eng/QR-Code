import qrcode

data = "mailto:vpksurya05@gmail.com"

img = qrcode.make(data)

img.save("qr code/email_qr.png")

print("Email QR code generated successfully!")