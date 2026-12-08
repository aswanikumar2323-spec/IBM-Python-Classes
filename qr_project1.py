import qrcode

data = "www.google.com"
qr=qrcode.make(data)
qr.save("qr_code.png")
print("QR code saved")