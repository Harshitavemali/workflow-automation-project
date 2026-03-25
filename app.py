from flask import Flask, render_template, request
from workflow_engine import WorkflowEngine

app = Flask(__name__)
engine = WorkflowEngine()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/run', methods=['POST'])
def run():
    lead = {
        "name": request.form['name'],
        "phone": request.form['phone'],
        "email": request.form['email'],          # NEW
        "interest_level": request.form['interest']
    }

    action, status = engine.run(lead)

    return f"""
    <html>
    <head>
        <title>Workflow Result</title>
        <style>
            body {{
                font-family: Arial;
                text-align: center;
                background: linear-gradient(to right, #667eea, #764ba2);
                color: white;
                padding-top: 100px;
            }}
            .box {{
                background: white;
                color: black;
                padding: 30px;
                border-radius: 10px;
                display: inline-block;
            }}
            a {{
                display: inline-block;
                margin-top: 20px;
                padding: 10px;
                background: #667eea;
                color: white;
                text-decoration: none;
                border-radius: 5px;
            }}
        </style>
    </head>
    <body>
        <div class="box">
            <h2>✅ Workflow Completed</h2>
            <p><b>👤 Name:</b> {lead['name']}</p>
            <p><b>📱 Phone:</b> {lead['phone']}</p>
            <p><b>📧 Email:</b> {lead['email']}</p>
            <p><b>⚡ Action Taken:</b> {action}</p>
            <p><b>📌 Status Updated:</b> {status}</p>
            <a href="/">🔙 Go Back</a>
        </div>
    </body>
    </html>
    """

if __name__ == '__main__':
    app.run(debug=True)