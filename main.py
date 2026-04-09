from flask import Flask, render_template_string
import os

app = Flask(__name__)

API_URL = "https://your-backend.up.railway.app"  # 👈 CHANGE THIS

HTML_PAGE = """
<!DOCTYPE html>
<html>
<body>
<h2>Signup</h2>
<input id="su"><br><br>
<input id="sp" type="password"><br><br>
<button onclick="signup()">Signup</button>

<h2>Login</h2>
<input id="lu"><br><br>
<input id="lp" type="password"><br><br>
<button onclick="login()">Login</button>

<p id="res"></p>

<script>
const API_URL = "{{api_url}}";

async function signup() {
    let res = await fetch(API_URL + "/api/signup", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({
            username: su.value,
            password: sp.value
        })
    });
    document.getElementById("res").innerText = JSON.stringify(await res.json());
}

async function login() {
    let res = await fetch(API_URL + "/api/login", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({
            username: lu.value,
            password: lp.value
        })
    });
    document.getElementById("res").innerText = JSON.stringify(await res.json());
}
</script>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML_PAGE, api_url=API_URL)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 3000))
    app.run(host="0.0.0.0", port=port)
