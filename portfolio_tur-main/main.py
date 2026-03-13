# Import
from flask import Flask, render_template,request, redirect



app = Flask(__name__)

# İçerik sayfasını çalıştırma
@app.route('/')
def index():
    return render_template('index.html')


# Dinamik beceriler
@app.route('/', methods=['POST'])
def process_form():
    button_python = request.form.get('button_python'),
    button_futbol = request.form.get('button_futbol'),
    button_html = request.form.get('button_html'),
    button_db = request.form.get('button_db')
    button_satranç = request.form.get('button_satranç')
    email = request.form.get('email')
    text = request.form.get('text')
    feedback_sent = False 
    if email and text:
        with open('feedback.txt', 'a', encoding='utf-8') as f:
            f.write(f"Email: {email} | Mesaj: {text}\n")
        feedback_sent = True
    return render_template('index.html', button_python=button_python, button_discord=button_discord, button_html=button_html, button_db=button_db, button_futbol=button_futbol, button_satranç=button_satranç, feedback_sent=feedback_sent)
   


if __name__ == "__main__":
    app.run(debug=True)
