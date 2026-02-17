import  cv2
import pytesseract
import PIL.Image
from pdf2image import convert_from_path
from google import genai
from gemini import ask_gemini
import numpy as np

custom_config = r'--oem 3 --psm 3'


# GET GRAYSCALE IMAGE
def  get_grayscale(image):
    return cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)


# noise removal
def remove_noise(image):
    return cv2.medianBlur(image, 5)


# Thresholding
def thresholding(image):
    return cv2.threshold(image, 0 ,255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)[1]

def ocr_core(img):
    text = pytesseract.image_to_string(img, config = custom_config)
    return text

def ask_gemini_to_clean(text ):
    client = genai.Client(api_key="AIzaSyCoUthxoGcvaID8eNVPQ07SXastXTfihHU")
    clean_text = f"""
    Context text: {text}
    
    You are an expert editor specializing in OCR post-processing.
    Below is text extracted from a image. Please refine it by:
    1. Fixing spelling errors caused by character misrecognition (e.g., 'm0dern' -> 'modern', 'itis' ->'it is').
    2. Rejoining words split across line breaks.
    """
    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=clean_text)
    return response.text

images = convert_from_path(
    "sample.pdf",
    poppler_path=r"C:\Program Files\poppler-25.12.0\Library\bin"
)

print("Total pages:", len(images))

full_text = ""

for page in images:

    img = np.array(page)
    img = cv2.cvtColor(img, cv2.COLOR_RGB2BGR)

    img = get_grayscale(img)
    img = remove_noise(img)
    img = thresholding(img)

    text = ocr_core(img)
    full_text += text + "\n"

full_text = ask_gemini_to_clean(full_text)
print("OCR TEXT:\n", full_text)

#img = cv2.imread("images.png")

'''ocr_text = ocr_core(img)
print("OCR TEXT:\n", ocr_text)'''

#taking input from user
user_query= input("Enter Your query:-")

# 🔹 SEND OCR TEXT TO GEMINI
gemini_response = ask_gemini(full_text ,user_query )

print("\nGEMINI RESPONSE:\n", gemini_response) 