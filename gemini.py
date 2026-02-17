from google import genai

client = genai.Client(api_key="AIzaSyCoUthxoGcvaID8eNVPQ07SXastXTfihHU")

def ask_gemini(source_text , user_query):
    # combining both generated text and user's query too
    prompt = f"""
    Context text: {source_text}
    
    User Question: {user_query}
    
    You are an expert editor specializing in OCR post-processing.
    Below is text extracted from a image. Please refine it by:
    1. Fixing spelling errors caused by character misrecognition (e.g., 'm0dern' -> 'modern', 'itis' ->'it is').
    2. Rejoining words split across line breaks.
    3. Formatting the text into clean Markdown (use headers, bullet points, and tables).
    4. If there is a table, preserve its structure using Markdown table syntax.
    Please answer the question based strictly on the context provided above.
    """
    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=prompt
        #contents=f"Analyze this text and tell key concepts:\n{text}"
    )
    return response.text

