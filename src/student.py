from sqlalchemy import create_engine, Column, String, Integer, Float
from sqlalchemy.orm import sessionmaker, declarative_base

# ====================== Database Setup ======================

engine = create_engine("sqlite:///school.db")
engine.connect()
Base = declarative_base()

# ====================== School Model ======================

class School(Base):
    __tablename__ = "school"

    Id = Column(Integer, primary_key=True)
    Name = Column(String)
    Lname = Column(String)
    Score = Column(Float)

# ====================== Create Tables ======================

Base.metadata.create_all(engine)

# ====================== Session Setup ======================

Session = sessionmaker(bind=engine)
sessionlocal = Session()


# ======= Insert Record =======
'''custom2 = School(Id=2, Name="Paniz", Lname="Hajiali", Score=9.9)
sessionlocal.add(custom2)
sessionlocal.commit()'''

# ======= Read All Record =========
'''students = sessionlocal.query(School).all()
for student in students:
    info = f"ID: {student.Id}\nName: {student.Name}\nLname: {student.Lname}\nScore: {student.Score}"
    print(info)
    print(' - ' * 10)'''

# ====== Read Record By Id ========
'''id_student = int(input("Enter Your Id: "))
student = sessionlocal.query(School).filter(School.Id == id_student).first()
if student == None:
    print("Not Found Id")
else:
    print(student.Name)
    print(student.Lname)
    print(student.Score)'''

# ===== Update Record By Id =========
'''id_student = int(input("Enter Your Id: "))
record = sessionlocal.query(School).filter(School.Id == id_student).first()
if record == None:
    print("Not Found Id Student")
else:
    score = float(input("Enter Your Score: "))
    record.Score = score
    sessionlocal.commit()'''

# ===== Delete Record By Id =========
'''id_student = int(input("Enter Your Id: "))
record = sessionlocal.query(School).filter(School.Id == id_student).first()
if record == None:
    print("Not Found ID")
else:
    sessionlocal.delete(record)
    sessionlocal.commit()
'''