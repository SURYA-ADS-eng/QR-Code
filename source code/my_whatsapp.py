import qrcode

data = "https://wa.me/919489228075"

img = qrcode.make(data)

img.save("qr code/whatsapp_qr.png")

print("WhatsApp QR code generated successfully!")