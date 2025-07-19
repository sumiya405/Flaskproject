from flask import Flask,render_template,request
import os
app=Flask(__name__)
app.config['UPLOAD_PATH']='static/images'






@app.route('/')
def index():
    return render_template('register.html')
@app.route('/register' , methods=['POST'])

def register():
        student_name= request.form.get('student_name')
        date_of_birth= request.form.get('date_of_birth')
        course_enrolled= request.form.get('course_enrolled')
        file= request.files.get('file')
        file.save(os.path.join(app.config['UPLOAD_PATH'],file.filename))

        di={ 'student_name':student_name ,'date_of_birth':date_of_birth,'course_enrolled':course_enrolled,'file':file}
        return render_template("index.html",**di)
@app.route('/first/home/<name>,<location>')
def home(name,location):
    di={ 'name':name,
        'location':location
    }
    return render_template('about.html',**di)


@app.route('/about')
def second():

    return render_template('register.html')


@app.route('/<int>:num')
def third(num):
    return render_template('table.html',num=num)


app.add_url_rule('/home','home',home)
app.add_url_rule('/index','index',index)



if __name__=='__main__':

    app.run(debug=True)
