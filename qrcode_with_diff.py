import qrcode

from qrcode.constants import ERROR_CORRECT_H
from qrcode.image.styles.moduledrawers.pil import RoundedModuleDrawer
from qrcode.image.styles.colormasks import RadialGradiantColorMask
from qrcode.image.styledpil import StyledPilImage
qr = qrcode.QRCode(
    version=6, #1-40
    error_correction=ERROR_CORRECT_H,
    box_size=10,
    border=4   
)

qr.add_data("www.google.com")
qr.make(fit=True)
img=qr.make_image(
                  image_factory=StyledPilImage,
                  module_drawer=RoundedModuleDrawer(),
                  embedded_image_path="minecraft.jpg",
                  )

img.save("google.png")