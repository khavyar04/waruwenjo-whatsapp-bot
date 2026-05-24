from flask import Flask, request
from twilio.twiml.messaging_response import MessagingResponse

app = Flask(__name__)


@app.route("/")
def home():
    return "WaruWenJo WhatsApp Bot Running"


@app.route("/whatsapp", methods=["POST"])
def whatsapp_bot():

    incoming_msg = request.values.get("Body", "").lower().strip()

    response = MessagingResponse()

    msg = response.message()

    # -----------------------------------
    # HI
    # -----------------------------------

    if incoming_msg in ["hi", "hello", "hey"]:

        msg.body(
            "👋 Hi! Welcome to WaruWenJo Healthcare.\n\n"

            "How can we help you today?\n\n"

            "🌐 Website:\n"
            "https://www.waruwenjo.com/\n\n"

            "1️⃣ View Services\n"
            "2️⃣ Doctors & Hospitals\n"
            "3️⃣ Treatment Cost\n"
            "4️⃣ Second Opinion\n"
            "5️⃣ Contact Support"
        )

    # -----------------------------------
    # SERVICES
    # -----------------------------------

    elif incoming_msg == "1":

        msg.body(
            "🏥 Our Medical Services:\n\n"
            "✔ Cardiology\n"
            "✔ Neurology\n"
            "✔ Orthopedics\n"
            "✔ Cancer Treatment\n\n"
            "🌐 https://www.waruwenjo.com/"
        )

    # -----------------------------------
    # DOCTORS
    # -----------------------------------

    elif incoming_msg == "2":

        msg.body(
            "👨‍⚕️ Doctors & Hospitals:\n\n"
            "https://www.waruwenjo.com/doctors-hospitals"
        )

    # -----------------------------------
    # COST
    # -----------------------------------

    elif incoming_msg == "3":

        msg.body(
            "💰 Please share your treatment name for cost estimation."
        )

    # -----------------------------------
    # SECOND OPINION
    # -----------------------------------

    elif incoming_msg == "4":

        msg.body(
            "🩺 Upload reports for second opinion:\n\n"
            "https://www.waruwenjo.com/"
        )

    # -----------------------------------
    # SUPPORT
    # -----------------------------------

    elif incoming_msg == "5":

        msg.body(
            "📞 Contact Support\n\n"
            "📧 support@waruwenjo.com\n"
            "🌐 https://www.waruwenjo.com/"
        )

    # -----------------------------------
    # DEFAULT
    # -----------------------------------

    else:

        msg.body(
            "❌ Invalid option.\n\n"
            "Please type Hi again."
        )

    return str(response)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)