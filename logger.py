from db import get_connection

def log_action(lead_id, action):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO workflow_logs (lead_id, action) VALUES (%s, %s)",
        (lead_id, action)
    )

    conn.commit()
    cursor.close()
    conn.close()