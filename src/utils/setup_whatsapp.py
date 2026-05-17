import os

def setup_whatsapp():
    print("--- WhatsApp Automation Setup for Businesses ---")
    print("To enable WhatsApp notifications, you need a Twilio account.")
    print("Sign up at https://www.twilio.com/ and get your sandbox or live WhatsApp number.")

    account_sid = input("Enter your Twilio Account SID: ")
    auth_token = input("Enter your Twilio Auth Token: ")
    from_number = input("Enter your Twilio WhatsApp Number (e.g., +14155238886): ")
    to_number = input("Enter your Personal/Business WhatsApp Number to receive alerts: ")

    env_content = ""
    if os.path.exists(".env"):
        with open(".env", "r") as f:
            env_content = f.read()

    new_vars = {
        "TWILIO_ACCOUNT_SID": account_sid,
        "TWILIO_AUTH_TOKEN": auth_token,
        "TWILIO_WHATSAPP_FROM": from_number,
        "TWILIO_WHATSAPP_TO": to_number
    }

    lines = env_content.splitlines()
    updated_lines = []
    found_keys = set()

    for line in lines:
        if "=" in line:
            key = line.split("=")[0].strip()
            if key in new_vars:
                updated_lines.append(f"{key}={new_vars[key]}")
                found_keys.add(key)
                continue
        updated_lines.append(line)

    for key, value in new_vars.items():
        if key not in found_keys:
            updated_lines.append(f"{key}={value}")

    with open(".env", "w") as f:
        f.write("\n".join(updated_lines) + "\n")

    print("\nWhatsApp configuration saved to .env file.")
    print("You can now run the bot with the --notify flag to receive WhatsApp alerts.")

if __name__ == "__main__":
    setup_whatsapp()
