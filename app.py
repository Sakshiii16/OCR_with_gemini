import pytesseract
import PIL, os

text = pytesseract.image_to_string("img.png")
print(text)
