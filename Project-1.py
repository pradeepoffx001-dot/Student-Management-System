students=[]
def Add_student():
    name=input('Name: ')
    roll_no=input('Roll no: ')
    mark=int(input('Mark: '))
    student={'Name':name,'Roll no':roll_no,'mark':mark}
    students.append(student)
    print('✅ student successfully added')
def view_students():
    if not students:
        print('❌ no students found')
    else:
        print('\n--- Student List ---')
        for s in students:
            print('Name: ',s['Name'],
                  '| Roll no: ',s['Roll no'],
                  '| Mark: ',s['mark'])
def search_student():
    roll=input('Enter roll no to search: ')
    for s in students:
        if s['Roll no']==roll:
            print('✅ students found')
            print('Name: ',s['Name'])
            print('Mark: ',s['mark'])
            return
    print('❌ students not found') 
def del_student():
    roll=input('Enter roll to delete: ')
    for s in students:
        if s['Roll no']==roll:
            students.remove(s)
            print('✅ Student deleted: ')
            return
    print('❌ students not found') 
while True:
    print('\n--- Student Management System ---')
    print('1.Add student')
    print('2.View students')
    print('3.Search student')
    print('4.Delete student')
    print('5.Exit')
    choise=input('Enter your choice: ')
    if choise=='1':
        Add_student()
    elif choise=='2':
        view_students()
    elif choise=='3':
        search_student()
    elif choise=='4':
        del_student()
    elif choise=='5':
        print('👋 Program closed')
        break
    else:
        print('❌ Invalid choice')
