from flask import Blueprint,render_template,request,flash,redirect,url_for
from . import db
from .models import User
from werkzeug.security import generate_password_hash,check_password_hash
from flask_login import login_user,login_required,logout_user,current_user


auth=Blueprint('auth',__name__)

@auth.route('/login', methods=['GET','POST'])
def login():
    if request.method=='POST':
        email=request.form.get('email')
        password=request.form.get('password')
        user =User.query.filter_by(email=email).first()
        if user:
            if check_password_hash(user.password,password):
                flash('logged in sucessfully!',category='sucess')
                login_user(user,remember=True)
                return redirect(url_for('veiws.home'))
            else:
                flash('Incorrect Password',category='error')
        else:
            flash('email doesnt exist',category='error')
    return render_template("login.html",user=current_user)


@auth.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('auth.login'))


@auth.route('/sign-in',methods=['GET','POST'])
def singin():
    if request.method=='POST':
        email=request.form.get('email')
        firstname=request.form.get('First name')
        password1=request.form.get('password1')
        password2=request.form.get('password2')
        user =User.query.filter_by(email=email).first()
        if user:
            flash('email already has an account',category='error')
        elif password2 != password1:
            flash('Password do not match',category='error')
        elif len(firstname)<1:
            flash('Please enter a valid firstname',category='error')
        else:
          new_user=User(email=email,first_name=firstname,password=generate_password_hash(password1,method='pbkdf2:sha256'))
          db.session.add(new_user)
          db.session.commit()
          flash('Account created',category='sucess')
          login_user(new_user,remember=True)
          return redirect(url_for('veiws.home'))

    return render_template("signup.html",user=current_user)