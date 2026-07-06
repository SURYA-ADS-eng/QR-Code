import qrcode

data = "https://www.linkedin.com/in/surya-ads/"

img = qrcode.make(data)

img.save("qr code/linkedin_qr.png")

print("LinkedIn QR code generated successfully!")