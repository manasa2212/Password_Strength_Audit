from flask import Flask, render_template, request
import subprocess
import random
import string

app = Flask(__name__)

def check_password_strength(password):
    try:
        result = subprocess.run(['cracklib-check'], input=password.encode(), capture_output=True)
        output = result.stdout.decode()
        if "OK" in output:
            return "Very Strong", "More than 5 years (very hard to crack)"
        else:
            return "Weak", output.split(":")[1].strip()
    except Exception as e:
        return "Error", str(e)

def make_password_strong(base):
    random_letters = ''.join(random.choices(string.ascii_letters, k=2))
    symbol = random.choice(['@', '#', '$', '%', '&', '!'])
    number = ''.join(random.choices(string.digits, k=3))
    return f"{base}{symbol}{random_letters}{number}"

def generate_random_password(length=12):
    chars = string.ascii_letters + string.digits + '@#$%&!'
    return ''.join(random.choices(chars, k=length))

def generate_password(length=12, base=None):
    if base and base.strip():
        base = base.strip()
        strong_password = make_password_strong(base)
        if len(strong_password) > length:
            return strong_password[:length]
        elif len(strong_password) < length:
            padding = ''.join(random.choices(string.ascii_letters + string.digits, k=length - len(strong_password)))
            return strong_password + padding
        else:
            return strong_password
    else:
        return generate_random_password(length)

@app.route('/', methods=['GET', 'POST'])
def index():
    password_strength = None
    crack_time = None
    generated_password = None
    password_input = None

    if request.method == 'POST':
        password_input = request.form.get('password_input')

        if 'check_password' in request.form:
            if password_input:
                password_strength, crack_time = check_password_strength(password_input)

        elif 'generate_password' in request.form:
            length = request.form.get('gen_length')
            if length and length.isdigit():
                base = password_input if password_input and password_input.strip() != '' else None
                generated_password = generate_password(int(length), base=base)

    return render_template('index.html',
                           password_strength=password_strength,
                           crack_time=crack_time,
                           generated_password=generated_password,
                           password_input=password_input)

if __name__ == '__main__':
    app.run(debug=True)