from sqlalchemy import create_engine,Column,Integer,String,ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship

Base = declarative_base()
engine = create_engine('sqlite:///dbperson.db',echo=True)

class person(Base):
    __tablename__ = 'persons'
    id=Column('id',Integer,primary_key=True,autoincrement=True)
    p_id=Column('p_id',String(10),default='no')
    f_name=Column('f_name',String(100),default='no')
    l_name=Column('l_name',String(100),default='no')
    b_date=Column('b_date',String(10),default='no')
    fa_id=Column('fa_id',String(10),default='no')
    mo_id=Column('mo_id',String(10),default='no')
    
    r_phone = relationship('phone',back_populates='r_person')
    
    def __init__(self,p_id,f_name,l_name,b_date,fa_id,mo_id):
        self.p_id = p_id
        self.f_name=f_name
        self.l_name=l_name
        self.b_date=b_date
        self.fa_id=fa_id
        self.mo_id=mo_id
    
    def __repr__(self):
        return f'({self.p_id},{self.f_name},{self.l_name})'
    

class phone(Base):
    __tablename__= 'phones'
    id=Column('id',Integer,primary_key=True,autoincrement=True)
    tel=Column('tel',String(11),default='no')
    address=Column('address',String(200))
    person_id=Column('person_id',Integer,ForeignKey(person.id))
    
    r_person = relationship('person',back_populates='r_phone')
    
    def __init__(self,tel,address,person_id):
        self.tel=tel
        self.address=address
        self.person_id=person_id
        
    def __repr__(self):
        return f'({self.tel},{self.address},{self.person_id})'

Base.metadata.create_all(bind=engine)




