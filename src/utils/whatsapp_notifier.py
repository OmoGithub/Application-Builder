import os
from twilio.rest import Client
from dotenv import load_dotenv

class WhatsAppNotifier:
    def __init__(self):
        load_dotenv()
        self.account_sid = os.getenv('TWILIO_ACCOUNT_SID')
        self.auth_token = os.getenv('TWILIO_AUTH_TOKEN')
        self.from_whatsapp_number = os.getenv('TWILIO_WHATSAPP_FROM')
        self.to_whatsapp_number = os.getenv('TWILIO_WHATSAPP_TO')

        if self.account_sid and self.auth_token:
            self.client = Client(self.account_sid, self.auth_token)
        else:
            self.client = None

    def send_message(self, body):
        if not self.client:
            print("WhatsApp Notifier: Twilio credentials not configured. Skipping notification.")
            return

        if not self.from_whatsapp_number or not self.to_whatsapp_number:
            print("WhatsApp Notifier: Phone numbers not configured. Skipping notification.")
            return

        try:
            message = self.client.messages.create(
                body=body,
                from_=f'whatsapp:{self.from_whatsapp_number}',
                to=f'whatsapp:{self.to_whatsapp_number}'
            )
            print(f"WhatsApp message sent: {message.sid}")
            return message.sid
        except Exception as e:
            print(f"Error sending WhatsApp message: {e}")
            return None

if __name__ == "__main__":
    # Quick test if credentials are provided in .env
    notifier = WhatsAppNotifier()
    notifier.send_message("Test message from Crypto Trading Bot WhatsApp Notifier.")
