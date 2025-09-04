# import the QRCODE class from qrcode package
from qrcode import QRCode

# define the data to be included in the QR code - I have used the BIOX url as the data
qr_data = "https://www.bioxsystems.com/"

# create an instance of the QRCODE
qr = QRCode(version=1, box_size=10, border=3)

# add the data to the QRCODE instance
qr.add_data(qr_data)
qr.make(fit=True)

# now generate the qr image
img = qr.make_image()

# save the generated qr image
img.save("Biox QR Code.png")