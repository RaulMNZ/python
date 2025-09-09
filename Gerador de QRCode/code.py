pip instal qrcode[pil]
import code

#entrada ao usuario
link-input("link ou tecti para QrCode: ")

#criando o qrcode
qr = qrcode.QRCode(
  version-1, #tamanho do qrcode
  eror.correction=qrcode.constants.ERROR_CORRECT_L,
  box_size-10, #tamanho de cada quadradinho
  border=4, #espesura da borda
)

qr.add_data(link)
qr.make(fit=true)

#criar a imagem
img = qr.make_image(fill_color="black", back_color="white")

#salvar o arquivo
img.save("qrcode.png")

print("QR Code gerado: 'qrcode.png'")