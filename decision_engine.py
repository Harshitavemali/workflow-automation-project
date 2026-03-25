class DecisionEngine:
    def decide(self, lead):
        if lead["interest_level"].lower() == "high":
            return "send_email"
        else:
            return "send_sms"