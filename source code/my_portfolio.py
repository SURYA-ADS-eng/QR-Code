import qrcode

data = "https://surya-ads.vercel.app/"

img = qrcode.make(data)

img.save("qr code/portfolio_qr.png")

print("QR code generated and saved as 'portfolio_qr.png'.")