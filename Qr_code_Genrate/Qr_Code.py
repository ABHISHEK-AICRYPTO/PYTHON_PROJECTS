import qrcode
url=input("Enter Url: ").strip()
file_path=input("FILE_PATH").strip()
qr =qrcode.QRCode( box_size=10,border=4)
qr.add_data(url)
img = qr.make_image(fill_color="black",back_color="white")
img.save(file_path)
print(f"qrcode generated and saved as{file_path}")

