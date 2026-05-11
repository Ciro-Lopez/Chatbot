from flask import Flask, request
from twilio.twiml.messaging_response import MessagingResponse
from twilio.rest import Client

app = Flask(__name__)


ACCOUNT_SID = "tu_account_sid"
AUTH_TOKEN = "tu_auth_token"
TU_NUMERO = "whatsapp:+549XXXXXXXXXX"  
TWILIO_NUMERO = "whatsapp:+14155238886"  

estados = {}  

@app.route("/webhook", methods=["POST"])
def webhook():
    mensaje = request.form.get("Body").strip()
    numero_cliente = request.form.get("From")
    
    respuesta = MessagingResponse()

    if numero_cliente not in estados:
        estados[numero_cliente] = {}
        respuesta.message("¡Hola! Soy el bot de la librería. ¿Qué desea llevar?")

    elif "item" not in estados[numero_cliente]:
        estados[numero_cliente]["item"] = mensaje
        respuesta.message("¿Cuántos desea llevar?")

    elif "cantidad" not in estados[numero_cliente]:
        if mensaje.isdigit():
            estados[numero_cliente]["cantidad"] = mensaje
            item = estados[numero_cliente]["item"]
            cantidad = mensaje

            
            client = Client(ACCOUNT_SID, AUTH_TOKEN)
            client.messages.create(
                body=f"📦 Nuevo pedido!\nCliente: {numero_cliente}\nProducto: {item}\nCantidad: {cantidad}",
                from_=TWILIO_NUMERO,
                to=TU_NUMERO
            )

            respuesta.message("¡Gracias! Tu pedido fue registrado.")
            del estados[numero_cliente]  
        else:
            respuesta.message("Por favor ingresá solo el número.")

    return str(respuesta)

if __name__ == "__main__":
    app.run(debug=True)