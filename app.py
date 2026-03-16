from flask import Flask,request,jsonify
from flask_sqlalchemy import SQLAlchemy

app=Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI']='postgresql+psycopg2://postgres:IAMSUN@localhost:5432/postgres'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS']=False

db=SQLAlchemy(app)
class Student(db.Model):
    __tablename__='students1'
    id=db.Column(db.Integer,primary_key=True,autoincrement=True)
    name=db.Column(db.String(90))
    age=db.Column(db.Integer)
@app.route('/',methods=['GET'])
def home():
    return "{home}"
@app.route('/students1',methods=['POST'])
def create_student():
    data=request.get_json()
    student=Student(
        name=data['name'],
        age=data['age']
    )
    db.session.add(student)
    db.session.commit()

#
    return jsonify({"message":"Student created suss"})
@app.route('/students1/<int:id>',methods=['PUT'])
def update_student(id):
    data=request.get_json()
    student=Student.query.get(id)
    student.name=data['name']
    student.age=data['age']

    db.session.commit()

    return jsonify({"message":"student updated"})
@app.route('/students1/<int:id>',methods=['DELETE'])
def stu_delete(id):
    student=Student.query.get(id)

    db.session.delete(student)
    db.session.commit()

    return jsonify({"message":"Student deleted"})

if __name__=='__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)