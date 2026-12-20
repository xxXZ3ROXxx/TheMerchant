import os

from mistralai.client import Mistral

client = Mistral(api_key=os.environ["MISTRAL_API_KEY"])
risposta = client.chat.complete(
    model="zai-glm-5-3",
    messages=[{"role": "user", "content": "Ciao! Presentati in una frase."}],
    reasoning_effort="low",
)
# La risposta arriva a pezzi: uno di ragionamento e uno di testo.
for parte in risposta.choices[0].message.content:
    if parte.type == "thinking":
        # Il ragionamento è a sua volta una lista di pezzetti di testo.
        testo = "".join(pezzo.text for pezzo in parte.thinking if pezzo.type == "text")
        print("RAGIONAMENTO:", testo)
    elif parte.type == "text":
        print("RISPOSTA:", parte.text)
print("TOKEN USATI:", risposta.usage)
