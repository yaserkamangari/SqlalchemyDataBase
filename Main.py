from Model import person,phone,engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy import or_,and_
from PyQt5 import QtWidgets
from Ui import Ui_frmMain


if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    frmMain = QtWidgets.QWidget()
    ui = Ui_frmMain()
    ui.setupUi(frmMain)
    
    Session = sessionmaker(bind=engine)
    session = Session()
    
    def personList():
        result = session.query(person)
        ui.tblPerson.setRowCount(result.count())
        row_index = 0
        for row in result :
            ui.tblPerson.setItem(row_index,0,QtWidgets.QTableWidgetItem(row.f_name))
            ui.tblPerson.setItem(row_index,1,QtWidgets.QTableWidgetItem(row.l_name))
            ui.tblPerson.setItem(row_index,2,QtWidgets.QTableWidgetItem(row.p_id))
            row_index += 1
            
    def phoneList():
        result = session.query(phone).filter(phone.person_id == ui.txtId.text())
        ui.tblTel.setRowCount(result.count())
        row_index = 0
        for row in result :
            ui.tblTel.setItem(row_index,0,QtWidgets.QTableWidgetItem(row.tel))
            ui.tblTel.setItem(row_index,1,QtWidgets.QTableWidgetItem(row.address))
            row_index += 1
            
    def childList():
        result = session.query(person).filter(or_( person.fa_id == ui.txtId.text() ,person.mo_id == ui.txtId.text()))
        ui.tblChild.setRowCount(result.count())
        row_index = 0
        for row in result :
            ui.tblChild.setItem(row_index,0,QtWidgets.QTableWidgetItem(row.f_name))
            ui.tblChild.setItem(row_index,1,QtWidgets.QTableWidgetItem(row.l_name))
            ui.tblChild.setItem(row_index,2,QtWidgets.QTableWidgetItem(row.p_id))
            row_index += 1
            
    def searchPerson():
        if ui.txtId.text() != '' :
            result = session.query(person).filter(person.p_id == ui.txtId.text())
        elif ui.txtFname.text() != '' and ui.txtLname.text() != '':
            result = session.query(person).filter(and_(person.f_name.like('%' + ui.txtFname.text() + '%'),person.l_name.like('%' + ui.txtLname.text() + '%')))
        elif ui.txtFname.text() != '':
            result = session.query(person).filter(person.f_name.like('%' + ui.txtFname.text() + '%'))
        elif ui.txtLname.text() != '':
            result = session.query(person).filter(person.l_name.like('%' + ui.txtLname.text() + '%'))
        else:
            result =  session.query(person) 
            
        ui.tblPerson.setRowCount(result.count())
        row_index = 0
        for row in result :
            ui.tblPerson.setItem(row_index,0,QtWidgets.QTableWidgetItem(row.f_name))
            ui.tblPerson.setItem(row_index,1,QtWidgets.QTableWidgetItem(row.l_name))
            ui.tblPerson.setItem(row_index,2,QtWidgets.QTableWidgetItem(row.p_id))
            row_index += 1

    def fillPerson():
        result = session.query(person).filter(person.p_id == ui.txtId.text())
        for row in result :
            ui.txtFname.setText(row.f_name)
            ui.txtLname.setText(row.l_name)
            ui.txtBdate.setText(row.b_date)
            ui.txtFaid.setText(row.fa_id)
            ui.txtMoid.setText(row.mo_id)
            
    def fillFather():
        result = session.query(person).filter(person.p_id == ui.txtFaid.text())
        for row in result :
            ui.txtFaFname.setText(row.f_name)
            ui.txtFaLname.setText(row.l_name)
            ui.txtFaBdate.setText(row.b_date)
    
    def fillMother():
        result = session.query(person).filter(person.p_id == ui.txtMoid.text())
        for row in result :
            ui.txtMoFname.setText(row.f_name)
            ui.txtMoLname.setText(row.l_name)
            ui.txtMoBdate.setText(row.b_date)        
    
    def fillAll():
        cleartext()
        ui.txtId.setText(ui.tblPerson.item(ui.tblPerson.currentRow(),2).text())
        fillPerson()
        childList()
        phoneList()
        fillFather()
        fillMother()
                    
    
    def cleartext():
        ui.txtId.setText('')
        ui.txtFname.setText('')
        ui.txtLname.setText('')
        ui.txtBdate.setText('')
        ui.txtFaid.setText('')
        ui.txtMoid.setText('')
        ui.txtTel.setText('')
        ui.txtAddress.setText('')
        ui.txtFaFname.setText('')
        ui.txtFaLname.setText('')
        ui.txtFaBdate.setText('')
        ui.txtMoFname.setText('')
        ui.txtMoLname.setText('')
        ui.txtMoBdate.setText('')
        
    def personDelete():
        session.query(person).filter(person.p_id == ui.txtId.text()).delete(synchronize_session=False)
        session.commit()
        personList()
        cleartext()
    
    def personAdd():
        newp=person(ui.txtId.text(),ui.txtFname.text(),ui.txtLname.text(),
                    ui.txtBdate.text(),ui.txtFaid.text(),ui.txtMoid.text())
        session.add(newp)
        session.commit()
        personList()
        cleartext()
        
    def personUpdate():
        session.query(person).filter(person.p_id == ui.txtId.text()).update({
                        person.f_name : ui.txtFname.text(),
                        person.l_name : ui.txtLname.text(),
                        person.b_date : ui.txtBdate.text(),
                        person.fa_id : ui.txtFaid.text(),
                        person.mo_id : ui.txtMoid.text()})
        session.commit()
        personList()
        cleartext()       
        
    def telAdd():
        newt=phone(ui.txtTel.text(),ui.txtAddress.text(),ui.txtId.text())
        session.add(newt)
        session.commit()
        personList()
        cleartext()
    
    def fillPhone():
        result = session.query(phone).filter(phone.tel == ui.tblTel.item(ui.tblTel.currentRow(),0).text())
        for row in result :
            ui.txtTel.setText(row.tel)
            ui.txtAddress.setText(row.address)
    
    def phoneDelete():
        session.query(phone).filter(phone.tel == ui.txtTel.text()).delete(synchronize_session=False)
        session.commit()
        personList()
        phoneList()
        cleartext()
    
    personList()
    ui.btnPadd.clicked.connect(personAdd)
    ui.btnTadd.clicked.connect(telAdd)
    ui.btnPsearch.clicked.connect(searchPerson)
    ui.tblPerson.clicked.connect(fillAll)
    ui.btnPdelete.clicked.connect(personDelete)
    ui.btnPupdate.clicked.connect(personUpdate)
    ui.btnTdelete.clicked.connect(phoneDelete)
    ui.tblTel.clicked.connect(fillPhone)
    frmMain.show()
    sys.exit(app.exec_())


    

#j = join(person, phone, person.id == phone.person_id)
#result = session.query(person.f_name,person.l_name, phone.tel,phone.address).select_from(j).all()






