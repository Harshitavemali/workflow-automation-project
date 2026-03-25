# workflow_engine.py
from decision_engine import DecisionEngine
from integrations import EmailService
from logger import log_action
from db import get_connection

class WorkflowEngine:
    def __init__(self):
        self.decision_engine = DecisionEngine()
        self.email = EmailService()  # Only EmailService

    def run(self, lead):
        print("🚀 Workflow Started")

        # Step 1: Decision
        action = self.decision_engine.decide(lead)

        # Step 2: Auto Status Update
        if action == "send_email":
            lead["status"] = "contacted"
        else:
            lead["status"] = "follow_up"

        # Step 3: Store in DB
        conn = get_connection()
        cursor = conn.cursor()

        # Insert lead into DB (make sure 'email' column exists)
        cursor.execute(
            "INSERT INTO leads (name, phone, email, status, interest_level) VALUES (%s, %s, %s, %s, %s)",
            (lead["name"], lead["phone"], lead.get("email"), lead["status"], lead["interest_level"])
        )
        conn.commit()
        lead_id = cursor.lastrowid

        # Step 4: Execute Action
        if action == "send_email" and lead.get("email"):
            self.email.send(lead)
            log_action(lead_id, "Email Sent")

        print("✅ Workflow Completed")
        return action, lead["status"]