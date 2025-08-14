from flask import Flask, jsonify, render_template, request, make_response
from routes.user import user_bp
from routes.admin import admin_bp

app = Flask(__name__)

@app.route("/")
def index():
  return render_template("index.html", name="대범")

@app.route('/set')
def set_cookie():
  resp = make_response("쿠키 설정 완료")

  resp.set_cookie('username','kim')
  return resp

@app.route('/get')
def get_cookie():
  username = request.cookies.get('username')
  return f"지갑에서 꺼낸 쿠키 : {username}"

if __name__ == "__main__":
  app.run(debug=True)

