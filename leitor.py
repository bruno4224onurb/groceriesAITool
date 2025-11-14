from openai import OpenAI

client = OpenAI(api_key="apikey")

IMAGE_PATH = "C:\Users\bruno\OneDrive\Área de Trabalho\notaFiscal\notas\nota1.jpg"

import base64
with open(IMAGE_PATH, "rb") as f:
    img_bytes = f.read()
encoded_image = base64.b64encode(img_bytes).decode("utf-8")

response = client.chat.completions.create(
    model="gpt-4o-mini",  
    messages=[
        {
            "role": "user",
            "content": [
                {"type": "input_text", "text": "Transcreva exatamente o texto presente nesta imagem:"},
                {
                    "type": "input_image",
                    "image_url": f"data:image/png;base64,{encoded_image}"
                }
            ]
        }
    ]
)

print(response.choices[0].message["content"])