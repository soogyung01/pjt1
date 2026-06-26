from flask import Blueprint, render_template, request, redirect, session
from utils.json_manager import load_members, save_members

member_bp = Blueprint(
    'member',
    __name__,
    url_prefix='/member'
)

# 로그인
@member_bp.route('/login')
def login():
    return render_template('login.html')

# 회원가입
@member_bp.route('/signup')
def signup():
    return render_template('signup.html')