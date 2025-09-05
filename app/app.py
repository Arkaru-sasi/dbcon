'''import mysql.connector
from flask import Flask,render_template,request,redirect,url_for,session
from werkzeug.security import check_password_hash,generate_password_hash
import os
from datetime import timedelta
conn=mysql.connector.connect(user='root',
                            host='localhost',
                            password='sasi',
                            database='the'
                            )
                       
cursor=conn.cursor()

app=Flask(__name__)
app.secret_key='sasikumar'
upload_folder=os.path.join(app.root_path,'static/uploads')

app.config['UPLOAD_FOLDER']=upload_folder
os.makedirs(app.config['UPLOAD_FOLDER'],exist_ok=True)


@app.route('/',methods=['GET','POST'])
def home():
    return render_template('index.html')

@app.route('/check',methods=['GET','POST'])
def check():
    n=request.form.get('username')
    p=request.form.get('password')
    try:
        cursor.execute('select password,path,username from users where user=%s ;',(n,))
    except Exception as error1:
        error1=error1
    y=cursor.fetchone()
    z=False
    if isinstance(y,tuple):
        z=check_password_hash(y[0],p)
        s=y[1]
        session['s']=s
    error="Invalid user name or password!"
    
    if  n:
        if z==True:
            return render_template('sports.html',n=n,s=s,u=y[2])
        else:
            return render_template('index.html',error=error)
            
    else:
        return render_template('index.html',error="enter your details",y=y)

    
    

@app.route('/signup.html')
def signup():
    return render_template('signup.html')



@app.route('/dept',methods=['GET','POST'])
def dept():
    if request.method=='POST':Unsure the paragraph 
        sign='Signup successful'
    nname=request.form.get('name')
    
    nusername=request.form.get('nusername')
    npassword=request.form.get('npassword')
    file=request.files.get('photo')
    npasswor=generate_password_hash(npassword)


    filename=os.path.basename(file.filename) or 'default.jpg'
    filepath=os.path.join(app.config['UPLOAD_FOLDER'],filename)
    file.save(filepath)


    cursor.execute('insert into users values(%s,%s,%s,%s);',(nname,nusername,npasswor,filename))
    conn.commit()
    return render_template('index.html',sin=sign)


@app.route('/resume',methods=['GET','POST'])
def resume():
    FullName=request.form.get('FullName')
    FatherName=request.form.get('FatherName')
    MotherName=request.form.get('MotherName')
    DOB=request.form.get('DOB')
    PhoneNumber=request.form.get('PhoneNumber')
    address=request.form.get('address')
    Email=request.form.get('E-mail')
    linked=request.form.get('linked')
    color=request.form.get('color')
    app.permanent_session_lifetime=timedelta(minutes=1)
    img=session.get('s')
    return render_template('resume.html',FullName=FullName,FatherName=FatherName,
                           MotherName=MotherName,DOB=DOB,PhoneNumber=PhoneNumber,
                           address=address,Email=Email,linked=linked,img=img,color=color)

@app.route('/logoff')
def logoff():
    logof='logOff Successful'
    session.clear()
    return redirect(url_for('home'))
if __name__=="__main__":
    app.run(debug=True)'''

import mysql.connector
from flask import Flask, render_template, request, redirect, url_for, session
from werkzeug.security import check_password_hash, generate_password_hash
import os
from datetime import timedelta


conn = mysql.connector.connect(
    user=os.getenv("MYSQLUSER", "root"),
    host=os.getenv("MYSQLHOST", "localhost"),
    password=os.getenv("MYSQLPASSWORD", "sasi"),
    database=os.getenv("MYSQLDATABASE", "the"),
    port=int(os.getenv("MYSQLPORT", 3306))
)

cursor = conn.cursor()

app = Flask(__name__)

# Secret key for sessions (use env variable in production)
app.secret_key = os.getenv("SECRET_KEY", "sasikumar")

# Upload folder setup
upload_folder = os.path.join(app.root_path, 'static/uploads')
app.config['UPLOAD_FOLDER'] = upload_folder
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)


@app.route('/', methods=['GET', 'POST'])
def home():
    return render_template('index.html')


@app.route('/check', methods=['GET', 'POST'])
def check():
    n = request.form.get('username')
    p = request.form.get('password')
    try:
        cursor.execute('SELECT password, path, username FROM users WHERE user=%s;', (n,))
    except Exception as error1:
        error1 = error1
    y = cursor.fetchone()
    z = False
    if isinstance(y, tuple):
        z = check_password_hash(y[0], p)
        s = y[1]
        session['s'] = s
    error = "Invalid user name or password!"

    if n:
        if z is True:
            return render_template('sports.html', n=n, s=s, u=y[2])
        else:
            return render_template('index.html', error=error)
    else:
        return render_template('index.html', error="Enter your details", y=y)


@app.route('/signup.html')
def signup():
    return render_template('signup.html')


@app.route('/dept', methods=['GET', 'POST'])
def dept():
    if request.method == 'POST':
        sign = 'Signup successful'
        nname = request.form.get('name')
        nusername = request.form.get('nusername')
        npassword = request.form.get('npassword')
        file = request.files.get('photo')
        npasswor = generate_password_hash(npassword)

        filename = os.path.basename(file.filename) or 'default.jpg'
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)

        cursor.execute('INSERT INTO users VALUES (%s, %s, %s, %s);',
                       (nname, nusername, npasswor, filename))
        conn.commit()
        return render_template('index.html', sin=sign)


@app.route('/resume', methods=['GET', 'POST'])
def resume():
    FullName = request.form.get('FullName')
    FatherName = request.form.get('FatherName')
    MotherName = request.form.get('MotherName')
    DOB = request.form.get('DOB')
    PhoneNumber = request.form.get('PhoneNumber')
    address = request.form.get('address')
    Email = request.form.get('E-mail')
    linked = request.form.get('linked')
    color = request.form.get('color')
    app.permanent_session_lifetime = timedelta(minutes=1)
    img = session.get('s')
    return render_template('resume.html',
                           FullName=FullName, FatherName=FatherName,
                           MotherName=MotherName, DOB=DOB, PhoneNumber=PhoneNumber,
                           address=address, Email=Email, linked=linked,
                           img=img, color=color)


@app.route('/logoff')
def logoff():
    session.clear()
    return redirect(url_for('home'))


if __name__ == "__main__":
    # Important: use 0.0.0.0 so it works on cloud hosting
    app.run(host="0.0.0.0", port=5000, debug=True)
