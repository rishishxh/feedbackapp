from flask import Flask, request, render_template

application = Flask(__name__)

@application.route('/')
def home():
    return render_template('index.html')

@application.route('/submit', methods=['POST'])
def submit():
    name = request.form['name']
    subject = request.form['subject']
    feedback = request.form['feedback']

    with open("feedback.txt", "a") as f:
        f.write(f"{name} | {subject} | {feedback}\n")

    return "Feedback Submitted Successfully!"

if __name__ == '__main__':
    application.run(host='0.0.0.0', port=5000)
