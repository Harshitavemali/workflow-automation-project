# send_sms_thank_you.py

from db import get_connection
from integrations import SMSService
from logger import log_action

def send_thank_you_sms():
    sms_service = SMSService()

    # Connect to database
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    # Select all leads with an email
    cursor.execute("SELECT id, name, phone, email FROM leads WHERE email IS NOT NULL")
    leads = cursor.fetchall()

    if not leads:
        print("⚠️ No leads found with email")
        cursor.close()
        conn.close()
        return

    # Send SMS to each lead
    for lead in leads:
        try:
            message_text = f"Hello {lead['name']}, thank you for connecting with us!"
            sms_service.send({
                "name": lead['name'],
                "phone": lead['phone'],
                "email": lead['email'],
                "message": message_text  # optional, you can modify SMSService to use this
            })
            log_action(lead['id'], "Thank You SMS Sent")
            print(f"✅ SMS sent to {lead['name']} ({lead['phone']})")
        except Exception as e:
            print(f"❌ Failed to send SMS to {lead['name']}: {e}")

    # Close DB connection
    cursor.close()
    conn.close()
    print("✅ Finished sending thank you SMS to all leads")

# Run directly
if __name__ == "__main__":
    send_thank_you_sms()