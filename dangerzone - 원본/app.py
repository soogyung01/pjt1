from flask import Flask, render_template
# from blueprints.member.routes import member_bp
# from blueprints.dashboard.routes import dashboard_bp
from ai.camera_manager import init_camera

app = Flask(__name__)
app.secret_key = "dw-aiot5th-20260622"

# app.register_blueprint(member_bp)
# app.register_blueprint(dashboard_bp)

# 메인
@app.route('/')
def index():
    return render_template("index.html")

# 로그인
@app.route('/login')
def login():
    return render_template('login.html')

# 회원가입
@app.route('/signup')
def signup():
    return render_template('signup.html')

# 관제실
@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

if __name__ == '__main__':
    init_camera()
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False,
        threaded=True
    )