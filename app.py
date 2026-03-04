from flask import Flask, render_template_string

app = Flask(__name__)

# This is your combined HTML and CSS
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Anshu Digital | Jorhat</title>
    <style>
        body {
            background: linear-gradient(135deg, #000428, #004e92);
            font-family: 'Segoe UI', sans-serif;
            color: white;
            margin: 0;
            display: flex;
            justify-content: center;
            align-items: center;
            min-height: 100vh;
        }
        .glass-container {
            background: rgba(255, 255, 255, 0.05);
            backdrop-filter: blur(15px);
            border: 1px solid rgba(255, 255, 255, 0.1);
            border-radius: 25px;
            padding: 30px;
            width: 85%;
            max-width: 400px;
            text-align: center;
            box-shadow: 0 10px 30px rgba(0,0,0,0.5);
        }
        .anshu-logo {
            width: 60px; height: 60px;
            background: linear-gradient(135deg, #FFD700, #FFA500);
            border-radius: 50%;
            display: flex; justify-content: center; align-items: center;
            margin: 0 auto 15px auto;
            box-shadow: 0 0 15px rgba(255, 215, 0, 0.5);
        }
        .anshu-logo span { color: #000428; font-size: 30px; font-weight: 900; }
        input, textarea {
            width: 100%; box-sizing: border-box;
            background: rgba(255, 255, 255, 0.1);
            border: 1px solid rgba(255, 255, 255, 0.2);
            border-radius: 12px;
            padding: 12px; color: white; margin-bottom: 15px;
            font-size: 16px;
        }
        .wa-btn {
            width: 100%;
            background: #25D366; color: white;
            border: none; padding: 15px;
            border-radius: 12px; font-weight: bold;
            font-size: 16px; cursor: pointer;
            transition: 0.3s;
        }
        .wa-btn:hover { background: #1da851; transform: translateY(-2px); }
    </style>
</head>
<body>
    <div class="glass-container" id="main-box">
        <div class="anshu-logo"><span>A</span></div>
        <h1>Anshu Digital</h1>
        <p>Expert Tech Services in Jorhat</p>
        <hr style="border: 0.5px solid rgba(255,255,255,0.1); margin: 20px 0;">

        <div id="form-content">
            <input type="text" id="cust_phone" placeholder="Your Phone Number" required>
            <textarea id="cust_desc" placeholder="What service do you need?" rows="4" required></textarea>
            <button onclick="sendToAnshu()" class="wa-btn">Send via WhatsApp</button>
        </div>
    </div>

    <script>
    function sendToAnshu() {
        const phone = document.getElementById('cust_phone').value;
        const desc = document.getElementById('cust_desc').value;
        const myNumber = "917638096900"; 

        if(phone === "" || desc === "") {
            alert("Please fill in your details!");
            return;
        }

        const text = `*NEW ORDER - ANSHU DIGITAL*%0A%0A📱 *Customer:* ${phone}%0A📝 *Service:* ${desc}`;
        window.open(`https://wa.me/${myNumber}?text=${text}`, '_blank');

        document.getElementById('main-box').innerHTML = `
            <div class="anshu-logo"><span>A</span></div>
            <h2 style="color: #00ff64;">✅ Request Prepared!</h2>
            <p>Please press <b>'Send'</b> in WhatsApp.</p>
            <p>You will be contacted within 1 hour.</p>
            <br>
            <button onclick="location.reload()" style="background:none; border:1px solid #FFD700; color:#FFD700; padding:10px; border-radius:10px; cursor:pointer;">New Request</button>
        `;
    }
    </script>
</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(HTML_TEMPLATE)

if __name__ == '__main__':
    # host='0.0.0.0' allows you to view it on your phone if on same WiFi
    app.run(debug=True, host='0.0.0.0', port=5000)
