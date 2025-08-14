from flask import Flask, request, session, redirect, url_for, render_template, make_response

app = Flask(__name__)
app.secret_key = 'mysecretkeyoz'

@app.route('/')
def index():
    # 쿠키에서 username을 가져옴 (만료됐으면 None)
    cookie_user = request.cookies.get('username')

    # 쿠키가 만료됐으면 → 세션도 강제로 로그아웃 처리
    if 'username' in session and cookie_user is None:
        session.pop('username', None)

    # 세션에서 로그인 정보 확인
    username = session.get('username')

    return render_template('index.html', username=username, cookie_user=cookie_user)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']

        # 세션과 쿠키에 사용자 이름 저장
        session['username'] = username
        resp = make_response(redirect(url_for('index')))
        resp.set_cookie('username', username, max_age=10)  # 쿠키 10초 유지
        return resp

    return render_template('login.html')

@app.route('/logout')
def logout():
    session.pop('username', None)
    resp = make_response(redirect(url_for('index')))
    resp.set_cookie('username', '', max_age=0)  # 쿠키 삭제
    return resp

if __name__ == '__main__':
    app.run(debug=True)