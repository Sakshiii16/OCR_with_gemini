from pdf2image import convert_from_path

images = convert_from_path(
    "sample.pdf",
    poppler_path=r"C:\Program Files\poppler-25.12.0\Library\bin"
)

print("Total pages:", len(images))

# Save pages as images
for i, img in enumerate(images):
    img.save(f"page_{i+1}.png", "PNG")
