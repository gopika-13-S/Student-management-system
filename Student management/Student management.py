#STUDENT DATABASE MANGEMENT SYSTEM.
import os 
from dotenv import load_dotenv
import mysql.connector as sql 
from tkinter import *
import emoji 
import matplotlib.pyplot as plt 
from PIL import ImageTk
from tkinter import messagebox 
from tkinter import ttk 
from tkinter import filedialog
#-----------------------------------------------------load database credentials from .env-----------------------------------------------------
load_dotenv()
DB_HOST = os.getenv("DB_HOST")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_NAME = os.getenv("DB_NAME")
#---------------------------------------------------------login page------------------------------------------------------------------------------
log=Tk()
log.title("STUDENT DATABASE MANAGEMENT SYSTEM")
log.geometry("800x500")
def login():
#To get user and password information.
    if userentry.get()=="" or paswdentry.get()=="":
        messagebox.showerror("Error","Fields cannot be empty")
    elif userentry.get()=="Student" and paswdentry.get()=="234":
        messagebox.showinfo("Success","Welcome to student management system")
        mainpage()
    else:
        messagebox.showerror("Error","Please check correct user and password")
        
bgImage=ImageTk.PhotoImage(file="design.jpg")  #To create background image.

bglabel=Label(log,image=bgImage)   #To create label for background.
bglabel.place(x=0,y=0)

bgtitle=Label(log,bg="purple",text="LOGIN",font=("times",20,"bold"),fg="black")
bgtitle.grid(padx=300,pady=20) 

loginframe=Frame(log,bg="purple")        #To create login frame in the background.
loginframe.place(x=219,y=350)

logoImage=ImageTk.PhotoImage(file="pgeps.jpeg")   #To insert logo.

logolabel=Label(image=logoImage,bg='purple')   #To create label for background.
logolabel.grid(padx=300,pady=17)

userlabel=Label(loginframe,text='Username',font=('times',16,'bold'),bg="purple")   #To create username.
userlabel.grid(row=1,column=0,pady=10,padx=10)

userentry=Entry(loginframe,font=('times',16,'bold'))   #To create username textbox.
userentry.grid(row=1,column=1,pady=10,padx=10)

paswdlabel=Label(loginframe,text='Password',font=('times',16,'bold'),bg="purple")   #To create password.
paswdlabel.grid(row=2,column=0,pady=10,padx=10)

paswdentry=Entry(loginframe,font=('times',16,'bold'))   #To create password textbox.
paswdentry.grid(row=2,column=1,pady=10,padx=10)

loginbutton=Button(loginframe,text="Login",font=("times",16,"bold"),width=8,bg="purple",command=login,padx=30)   #To create button for user and password.
loginbutton.grid(row=3,column=1)

#------------------------------------------------------------------------------creating student database page--------------------------------------------------
#------------------------------------------------creating student database page--------------------------------------------------

def mainpage():
    print("min pge started")
    log.withdraw()   # Hide login page
    obj = Toplevel(log)
    obj.title("STUDENT DATABASE MANAGEMENT SYSTEM")
    obj.geometry("1550x820")
#-------------------------------------------------database connection-------------------------------------------------------------------------
    try:
        mycon=sql.connect(host=DB_HOST,user=DB_USER,passwd=DB_PASSWORD,database=DB_NAME)
        if mycon.is_connected():                        #To check connection between python and Mysql.
            print("Mysql is connected successfully.")
            print(emoji.emojize(":grinning_face_with_big_eyes:"))
        else:
            print("Mysql is not connected successfully.")
            print(emoji.emojize(":face_without_mouth:"))
    except Exception as e:
        print("Mysql is not connected successfully.")
        print(e)
        messagebox.showerror("Database Error", f"Could not connect to MySQL:\n{e}\n\nThe page will still open, but Insert/Update/Delete/Search will not work until this is fixed.")
    def database_connection():
        def submit():
            host=hostentry.get()
            user = usernameentry.get()
            passw = passwordentry.get()
            logintodb(host,user, passw)
        def logintodb(host,user, passw):
            if passw==DB_PASSWORD:
                mycon=sql.connect(host=DB_HOST,user=DB_USER,passwd=DB_PASSWORD,database=DB_NAME)
                cursor = mycon.cursor()
                cursor.execute('select * from student')
                myresult = cursor.fetchall()
                for x in myresult:
                    print(x)
                    print("Query Executed successfully")
                    messagebox.showinfo("Success","Database connected",parent=connect)
            else:
                messagebox.showerror("Error","Database not connected")
                
        connect=Toplevel()
        connect.grab_set()
        connect.geometry("500x400")
        connect.title("DATABASE CONNECTION")

        connectImage=ImageTk.PhotoImage(file="design.jpg")#To create background image.
        connectlabel=Label(connect,image=connectImage)   #To create label for background.
        connectlabel.image=connectImage
        connectlabel.place(x=0,y=0)

        connectframe=Frame(connect,bg='purple')        #To create login frame in the background.
        connectframe.place(x=50,y=100)

        hostlabel=Label(connectframe,text="Host name",font=('times',16,'bold'),bg="black",fg="white")   #To create hostname.
        hostlabel.grid(row=0,column=0,padx=10,pady=10)

        hostentry=Entry(connectframe,font=('times',16,'bold'))   #To create hostname textbox.
        hostentry.grid(row=0,column=1)

        usernamelabel=Label(connectframe,text='Username',font=('times',16,'bold'),bg="black",fg="white")   #To create username.
        usernamelabel.grid(row=1,column=0,pady=10,padx=10)

        usernameentry=Entry(connectframe,font=('times',16,'bold'))   #To create username textbox.
        usernameentry.grid(row=1,column=1,pady=10,padx=10)

        passwordlabel=Label(connectframe,text='Password',font=('times',16,'bold'),bg="black",fg="white")   #To create password.
        passwordlabel.grid(row=2,column=0,pady=10,padx=10)

        passwordentry=Entry(connectframe,font=('times',16,'bold'))   #To create password textbox.
        passwordentry.grid(row=2,column=1,pady=10,padx=10)

        connectbutton=Button(connectframe,text="Connect",font=("times",16,"bold"),width=9,bg="purple",command=submit)  #To create button for user,password and host name.
        connectbutton.grid(row=3,column=1)


   
    
    NAME=StringVar()           # Creating the StringVar
    CLASS= StringVar()
    ROLLNO=StringVar()
    MOTHERNAME= StringVar()
    FATHERNAME=StringVar()
    E_MAIL= StringVar()
    ADMIN_NO= StringVar()
    TOTAL_MARKS=StringVar()

    try:
        lbgimage=ImageTk.PhotoImage(file="design.jpg")        #To create  background image.
        lbglabel=Label(obj,image=lbgimage)   #To create label for background.
        lbglabel.image=lbgimage
        lbglabel.place(x=0,y=0)
    except Exception as e:
        print("Could not load design.jpg:", e)
        obj.configure(bg="purple")

    title=Label(obj,bg="black",text="STUDENT MANAGEMENT SYSTEM",font=("times",20,"bold"),fg="white",pady=10)
    title.pack(side=TOP,fill=X)      #To create title.
#-------------------------------------------student details left page.-------------------------------------------------------------------
    leftframe=Frame(obj,bg='purple')     #To create  leftframe.
    leftframe.place(x=55,y=70,width=480,height=720)

    title=Label(leftframe,bg="black",text="STUDENT DETAILS",font=("times",20,"bold"),fg="white")            #To create leftframe title
    title.grid(row=0,columnspan=8,pady=15)

    namelabel=Label(leftframe,text="NAME",bg="black",fg='white',font=("times ",16,"bold"),width=11)   #To create label
    namelabel.grid(row=1,column=0,pady=15,padx=5)

    txtname=Entry(leftframe,font=("times",15,"bold"))
    txtname.grid(row=1,column=1)

    classlabel=Label(leftframe,text="CLASS",bg="black",fg="white",font=("times ",16,"bold"),width=11)
    classlabel.grid(row=2,column=0,pady=15,padx=5)

    txtclass=Entry(leftframe,font=("times",15,"bold"))
    txtclass.grid(row=2,column=1)

    roll_label=Label(leftframe,text="ROLLNO",bg="black",fg="white",font=("times ",16,"bold"),width=11)
    roll_label.grid(row=3,column=0,pady=15,padx=5)

    txtroll=Entry(leftframe,font=("times",15,"bold"))
    txtroll.grid(row=3,column=1)

    Mnamelabel=Label(leftframe,text="MOTHERNAME",bg="black",fg="white",font=("times ",16,"bold"))
    Mnamelabel.grid(row=4,column=0,pady=15,padx=5)

    txtMname=Entry(leftframe,font=("times",15,"bold"))
    txtMname.grid(row=4,column=1)

    Fnamelabel=Label(leftframe,text="FATHERNAME",bg="black",fg="white",font=("times ",16,"bold"))
    Fnamelabel.grid(row=5,column=0,pady=15,padx=5)

    txtFname=Entry(leftframe,font=("times",15,"bold"))
    txtFname.grid(row=5,column=1)

    mail_label=Label(leftframe,text="E_MAIL",bg="black",fg="white",font=("times ",16,"bold"),width=11)
    mail_label.grid(row=6,column=0,pady=15,padx=5)

    txtmail=Entry(leftframe,font=("times",15,"bold"))
    txtmail.grid(row=6,column=1)

    adminlabel=Label(leftframe,text="ADMIN_NO",bg="black",fg="white",font=("times ",16,"bold"),width=11)
    adminlabel.grid(row=7,column=0,pady=15,padx=5)

    txtadmin=Entry(leftframe,font=("times",15,"bold"))
    txtadmin.grid(row=7,column=1)

    marklabel=Label(leftframe,text="TOTAL_MARKS",bg="black",fg="white",font=("times ",16,"bold"))
    marklabel.grid(row=8,column=0,pady=15,padx=5)

    txtmark=Entry(leftframe,font=("times",15,"bold"))
    txtmark.grid(row=8,column=1)
 
#To create button for the frame.
    framebutton=Frame(leftframe,bg='purple')
    framebutton.place(x=15,y=545,width=470)

    def add():
        if txtname.get()=="" or txtclass.get()=="" or txtroll.get()=="" or txtMname.get()=="" or txtFname.get()=="" or txtmail.get()=="" or txtadmin.get()==""or txtmark.get()=="":
            messagebox.showinfo("Message","Please fill all the records")
        else:
            try:
                mycon=sql.connect(host=DB_HOST,user=DB_USER,passwd=DB_PASSWORD,database=DB_NAME)
                cursor = mycon.cursor()
                cursor.execute("insert into student(NAME,CLASS,ROLLNO,MOTHER_NAME,FATHER_NAME,E_MAIL,ADMIN_NO,TOTAL_MARKS)values(%s,%s,%s,%s,%s,%s,%s,%s)",(txtname.get(),txtclass.get(),txtroll.get(),txtMname.get(),txtFname.get(),txtmail.get(),txtadmin.get(),txtmark.get()))
                mycon.commit()
                messagebox.showinfo("Message","Records are inserted sucessfully")
                show()
                clear()
            except:
                messagebox.showerror("Error","Records are not inserted ")
    def update():
        if txtname.get()=="" or txtclass.get()=="" or txtroll.get()=="" or txtMname.get()=="" or txtFname.get()=="" or txtmail.get()=="" or txtadmin.get()=="" or txtmark.get()=="":
            messagebox.showinfo("Message","Please fill all the records")
        else:
            try:
                mycon=sql.connect(host=DB_HOST,user=DB_USER,passwd=DB_PASSWORD,database=DB_NAME)
                cursor = mycon.cursor()
                cursor.execute("update student set NAME=%s,CLASS=%s,MOTHER_NAME=%s,FATHER_NAME=%s,E_MAIL=%s,ADMIN_NO=%s,TOTAL_MARKS=%s where ROLLNO=%s",(txtname.get(),txtclass.get(),txtMname.get(),txtFname.get(),txtmail.get(),txtadmin.get(),txtmark.get(),txtroll.get()))
                mycon.commit()
                messagebox.showinfo("Message","Record are updated sucessfully")
                show()
                clear()
            except:
                messagebox.showerror("Error","Records are not updated ")

    def delete():
        if (txtroll.get()==""):
            messagebox.showinfo('Message','Please enter the Rollno')
        else:
            try:
                mycon=sql.connect(host=DB_HOST,user=DB_USER,passwd=DB_PASSWORD,database=DB_NAME)
                cursor = mycon.cursor()
                cursor.execute("delete from student WHERE ROLLNO='{}'".format(txtroll.get()))
                mycon.commit()
                messagebox.showinfo('Done', 'Records are deleted successfully.')
                show()
            except:
                messagebox.showerror("Error","Records are not deleted ")
   
    def performance():
        def search_chart():
            if (txtname.get()==""):
                messagebox.showinfo("Message","Please fill the Name")
            else:
                mycon=sql.connect(host=DB_HOST,user=DB_USER,passwd=DB_PASSWORD,database=DB_NAME)
                cursor = mycon.cursor()
                cursor.execute("select* from chart WHERE NAME='{}'".format(txtname.get()))
                charttable.delete(*charttable.get_children())
                row=cursor.fetchall()
                for rows in row:
                    charttable.insert("",END,values=rows)
                    messagebox.showinfo("Message","Records are searched sucessfully")
                
        def insert_chart():
            if txtname.get()=="" or txtroll.get()=="" or txtComp.get()=="" or txtPhy.get()=="" or txtChem.get()=="" or txtMath.get()==""or txtEng.get()=="":
                messagebox.showinfo("Message","Please fill all the records")
            else:
                try:
                    mycon=sql.connect(host=DB_HOST,user=DB_USER,passwd=DB_PASSWORD,database=DB_NAME)
                    cursor = mycon.cursor()
                    cursor.execute("insert into chart(NAME,ROLLNO,COMPUTER_SCIENCE,PHYSICS,CHEMISTRY,MATHS,ENGLISH)values(%s,%s,%s,%s,%s,%s,%s)",(txtname.get(),txtroll.get(),txtComp.get(),txtPhy.get(),txtChem.get(),txtMath.get(),txtEng.get()))
                    mycon.commit()
                    messagebox.showinfo("Message","Records are inserted sucessfully")
                    show_chart()
                except:
                    messagebox.showerror("Message","Records are not inserted")

        def update_chart():
            if txtname.get()=="" or txtroll.get()=="" or txtComp.get()=="" or txtPhy.get()=="" or txtChem.get()=="" or txtMath.get()=="" or txtEng.get()=="":
                messagebox.showinfo("Message","Please fill rollno to update the records")
            else:
                try:
                    mycon=sql.connect(host=DB_HOST,user=DB_USER,passwd=DB_PASSWORD,database=DB_NAME)
                    cursor = mycon.cursor()
                    cursor.execute("update chart set NAME=%s,COMPUTER_SCIENCE=%s,PHYSICS=%s,CHEMISTRY=%s,MATHS=%s,ENGLISH=%s where ROLLNO=%s",(txtname.get(),txtComp.get(),txtPhy.get(),txtChem.get(),txtMath.get(),txtEng.get(),txtroll.get()))
                    mycon.commit()
                    messagebox.showinfo("Message","Record are updated sucessfully")
                    show_chart()
                except:
                    messagebox.showerror("Error","Records are not updated ")
                    
        def delete_chart():
            if (txtroll.get()==""):
                messagebox.showinfo('Message','Please enter the Rollno')
            else:
                try:
                    mycon=sql.connect(host=DB_HOST,user=DB_USER,passwd=DB_PASSWORD,database=DB_NAME)
                    cursor = mycon.cursor()
                    cursor.execute("delete from chart WHERE ROLLNO='{}'".format(txtroll.get()))
                    mycon.commit()
                    messagebox.showinfo('Done', 'Records are deleted successfully.')
                    show_chart()
                except:
                    messagebox.showerror("Error","Records are not deleted ")

        def chart_getdata(a):
            txtname.delete(0,END)
            txtroll.delete(0,END)
            txtComp.delete(0,END)
            txtPhy.delete(0,END)
            txtChem.delete(0,END)
            txtMath.delete(0,END)
            txtEng.delete(0,END)

            selectedItem = charttable.selection()[0]
            txtname.insert(0,charttable.item(selectedItem)['values'][0])
            txtroll.insert(0,charttable.item(selectedItem)['values'][1])
            txtComp.insert(0,charttable.item(selectedItem)['values'][2])
            txtPhy.insert(0,charttable.item(selectedItem)['values'][3])
            txtChem.insert(0,charttable.item(selectedItem)['values'][4])
            txtMath.insert(0,charttable.item(selectedItem)['values'][5])
            txtEng.insert(0,charttable.item(selectedItem)['values'][6])

        def show_chart():
            mycon=sql.connect(host=DB_HOST,user=DB_USER,passwd=DB_PASSWORD,database=DB_NAME)
            charttable.delete(*charttable.get_children())
            cursor = mycon.cursor()
            cursor.execute("select * from chart")
            rows=cursor.fetchall()
            for row in rows:
                charttable.insert("",END,values=row)

        def clear_chart():
            txtname.delete(0,END)
            txtroll.delete(0,END)
            txtComp.delete(0,END)
            txtPhy.delete(0,END)
            txtChem.delete(0,END)
            txtMath.delete(0,END)
            txtEng.delete(0,END)

        def create_charts(comp, phy, chem, math, eng):
            subjects = ["Computer Science", "Physics", "Chemistry", "Maths", "English"]
            marks = [comp, phy, chem, math, eng]
            # Create a figure and axes for all three charts
            fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(15, 5))
            # Bar graph
            ax1.bar(subjects, marks)
            ax1.set_xlabel("Subjects")
            ax1.set_ylabel("Marks")
            ax1.set_title("Student's Performance Bar Graph")
            # Pie chart
            ax2.pie(marks, labels=subjects, autopct="%1.1f%%", wedgeprops={"edgecolor": "black", "linewidth": 2, "antialiased": True})
            ax2.set_title("Student's Performance Pie Chart")
            # Line chart
            ax3.plot(subjects, marks, marker='o')
            ax3.set_xlabel("Subjects")
            ax3.set_ylabel("Marks")
            ax3.set_title("Student's Performance Line Chart")
            plt.show()

        def get_graph():
          comp = txtComp.get()
          phy = txtPhy.get()
          chem = txtChem.get()
          math = txtMath.get()
          eng = txtEng.get()

          create_charts(float(comp), float(phy), float(chem), float(math), float(eng))


        def text_box():
            note=Toplevel()
            note.grab_set()
            note.geometry("500x600")
            note.title("STUDENTS OBSERVATIONS")
            def save_file():
                add_file=filedialog.askopenfile(mode="w",defaultextension=".txt")
                if add_file is None:
                    return
                text=str(entrybox.get(1.0,END))
                add_file.write(text)
                add_file.close()
            def add_file():
                f=filedialog.askopenfile(mode="r",filetype=[("text files","*.txt")])
                if f is not None:
                    content=f.read()
                entrybox.insert(INSERT,content)
            def del_words():
                entrybox.delete(1.0,END)

            B1=Button(note,text="Save file",font=("times",16,"bold"),command=save_file)
            B1.place(x=50,y=10)

            B2=Button(note,text="New file",font=("times",16,"bold"),command=add_file)
            B2.place(x=200,y=10)

            B3=Button(note,text="Clear",font=("times",16,"bold"),command=del_words)
            B3.place(x=350,y=10)

            entrybox=Text(note,height=33,width=58,wrap=WORD)
            entrybox.place(x=10,y=50)
            
            

        def exit_chart():
            Data=messagebox.askyesno("Confirm","Do you want to Exit")
            if Data:
                chart.destroy()
            else:
                pass
            
        chart=Toplevel()
        chart.grab_set()
        chart.geometry("1550x820")
        chart.title("STUDENT PERFORMANCE CHART")

        chartImage=ImageTk.PhotoImage(file="design.jpg")#To create background image for performance chart.
        chartlabel=Label(chart,image=chartImage)   #To create label for background for performance chart.
        chartlabel.image=chartImage
        chartlabel.place(x=0,y=0)

#-----------------------------------------------------------------------------------chart left frame----------------------------------------------------------------------------------------------------------------------------------------------------        
        chartframe=Frame(chart,bg='purple')     #To create  leftframe.
        chartframe.place(x=55,y=70,width=430,height=700)

        charttitle=Label(chartframe,bg="black",text="STUDENTS PERFORMANCE",font=("times",20,"bold"),fg="white")            #To create leftframe title
        charttitle.grid(row=0,columnspan=4,pady=15,padx=15)

        namelabel=Label(chartframe,text="NAME",bg="black",font=("times ",16,"bold"),fg="white",width=11)
        namelabel.grid(row=1,column=0,pady=15,padx=5)
        
        txtname=Entry(chartframe,font=("times",15,"bold"))
        txtname.grid(row=1,column=1)

        rolllabel=Label(chartframe,text="ROLL NO",bg="black",font=("times ",16,"bold"),fg="white",width=11)
        rolllabel.grid(row=2,column=0,pady=15,padx=5)
        
        txtroll=Entry(chartframe,font=("times",15,"bold"))
        txtroll.grid(row=2,column=1)

        complabel=Label(chartframe,text="COMPUTER",bg="black",font=("times ",16,"bold"),fg="white",width=11)
        complabel.grid(row=3,column=0,pady=15,padx=5)
        
        txtComp=Entry(chartframe,font=("times",15,"bold"))
        txtComp.grid(row=3,column=1)

        phylabel=Label(chartframe,text="PHYSICS",bg="black",font=("times ",16,"bold"),fg="white",width=11)
        phylabel.grid(row=4,column=0,pady=15,padx=5)
        
        txtPhy=Entry(chartframe,font=("times",15,"bold"))
        txtPhy.grid(row=4,column=1)

        chemlabel=Label(chartframe,text="CHEMISTRY",bg="black",font=("times ",16,"bold"),fg="white",width=11)
        chemlabel.grid(row=5,column=0,pady=15,padx=5)
        
        txtChem=Entry(chartframe,font=("times",15,"bold"))
        txtChem.grid(row=5,column=1)

        mathlabel=Label(chartframe,text="MATHS",bg="black",font=("times ",16,"bold"),fg="white",width=11)
        mathlabel.grid(row=6,column=0,pady=15,padx=5)
        
        txtMath=Entry(chartframe,font=("times",15,"bold"))
        txtMath.grid(row=6,column=1)

        englabel=Label(chartframe,text="ENGLISH",bg="black",font=("times ",16,"bold"),fg="white",width=11)
        englabel.grid(row=7,column=0,pady=15,padx=5)
        
        txtEng=Entry(chartframe,font=("times",15,"bold"))
        txtEng.grid(row=7,column=1)
#---------------------------------------------------------------------------------------------------chart  button---------------------------------------------------------------------------------------------------
        chartbutton=Frame(chartframe,bg="purple")
        chartbutton.place(x=15,y=545,width=470)

        B9=Button(chartbutton,text="Search",bg="black",font=("times",16,"bold"),fg="white",command=search_chart,width=10)
        B9.grid(row=0,column=1)

        B10=Button(chartbutton,text="Insert",bg="black",font=("times",16,"bold"),fg="white",command=insert_chart,width=10)
        B10.grid(row=0,column=2)

        B11=Button(chartbutton,text="Show marks",bg="black",font=("times",16,"bold"),fg="white",command=show_chart,width=10)
        B11.grid(row=0,column=3)

        B12=Button(chartbutton,text="Update",bg="black",font=("times",16,"bold"),fg="white",command=update_chart,width=10)
        B12.grid(row=1,column=1)

        B13=Button(chartbutton,text="Delete",bg="black",font=("times",16,"bold"),fg="white",command=delete_chart,width=10)
        B13.grid(row=1,column=2)

        B14=Button(chartbutton,text="Clear",bg="black",font=("times",16,"bold"),fg="white",command=clear_chart,width=10)
        B14.grid(row=1,column=3)

        B15=Button(chartbutton,text=" Show Garph",bg="black",font=("times",16,"bold"),command=get_graph,fg="white",width=10)
        B15.grid(row=2,column=1)

        B16=Button(chartbutton,text="Textbox",bg="black",font=("times",16,"bold"),fg="white",command=text_box,width=10)
        B16.grid(row=2,column=2)

        B17=Button(chartbutton,text="Exit",bg="black",font=("times",16,"bold"),fg="white",command=exit_chart,width=10)
        B17.grid(row=2,column=3)

#--------------------------------------------------------------------------------------chart right frame---------------------------------------------------------------------------------------------------------------
        chartrightframe=Frame(chart,bg='purple')
        chartrightframe.place(x=650,y=75,width=860,height=700)

        charttitle=Label(chartrightframe,bg="black",text="STUDENTS MARKS",font=("times",20,"bold"),fg="white")
        charttitle.pack(side=TOP,fill=X)

        chartscrollbarX=Scrollbar(chartrightframe,orient=HORIZONTAL)
        chartscrollbarY=Scrollbar(chartrightframe,orient=VERTICAL)

        charttable=ttk.Treeview(chartrightframe,columns=(0,1,2,3,4,5,6),xscrollcommand=chartscrollbarX,yscrollcommand=chartscrollbarY)

        chartscrollbarX.config(command=charttable.xview)
        chartscrollbarY.config(command=charttable.yview)

        chartscrollbarX.pack(side=BOTTOM,fill=X)
        chartscrollbarY.pack(side=RIGHT,fill=Y)

        charttable.heading('0',text='NAME',anchor=CENTER)
        charttable.heading('1',text='ROLL NO',anchor=CENTER)
        charttable.heading('2',text='COMPUTER',anchor=CENTER)
        charttable.heading('3',text='PHYSICS',anchor=CENTER)
        charttable.heading('4',text='CHEMISTRY',anchor=CENTER)
        charttable.heading('5',text='MATHS',anchor=CENTER)
        charttable.heading('6',text='ENGLISH',anchor=CENTER)
        charttable['show']='headings'
        charttable.bind("<Double-1>",chart_getdata)

        charttable.pack(fill=BOTH)
          
    def search():
        if (txtname.get()==""):
            messagebox.showinfo("Message","Please fill the Name")
        else:
            mycon=sql.connect(host=DB_HOST,user=DB_USER,passwd=DB_PASSWORD,database=DB_NAME)
            cursor = mycon.cursor()
            cursor.execute("select* from student WHERE NAME='{}'".format(txtname.get()))
            table.delete(*table.get_children())
            row=cursor.fetchall()
            for rows in row:
                table.insert("",END,values=rows)
                messagebox.showinfo("Message","Records are searched sucessfully")
                
    def show():
        mycon=sql.connect(host=DB_HOST,user=DB_USER,passwd=DB_PASSWORD,database=DB_NAME)
        table.delete(*table.get_children())
        cursor = mycon.cursor()
        cursor.execute("select * from student")
        rows=cursor.fetchall()
        for row in rows:
            table.insert("",END,values=row)

    def getdata(a):
        txtname.delete(0,END)
        txtclass.delete(0,END)
        txtroll.delete(0,END)
        txtMname.delete(0,END)
        txtFname.delete(0,END)
        txtmail.delete(0,END)
        txtadmin.delete(0,END)
        txtmark.delete(0,END)
        
        selectedItem = table.selection()[0]
        txtname.insert(0,table.item(selectedItem)['values'][0])
        txtclass.insert(0,table.item(selectedItem)['values'][1])
        txtroll.insert(0,table.item(selectedItem)['values'][2])
        txtMname.insert(0,table.item(selectedItem)['values'][3])
        txtFname.insert(0,table.item(selectedItem)['values'][4])
        txtmail.insert(0,table.item(selectedItem)['values'][5])
        txtadmin.insert(0,table.item(selectedItem)['values'][6])
        txtmark.insert(0,table.item(selectedItem)['values'][7])
    
    def clear():
        txtname.delete(0,END)
        txtclass.delete(0,END)
        txtroll.delete(0,END)
        txtMname.delete(0,END)
        txtFname.delete(0,END)
        txtmail.delete(0,END)
        txtadmin.delete(0,END)
        txtmark.delete(0,END)

    def exit():
        Data=messagebox.askyesno("Conform","Do you want to Exit")
        if Data:
            obj.destroy()
        else:
            pass
        
#-----------------------------------------------------------------------------------leftframe buttons---------------------------------------------------------------------------------------------------------------------------------
    B1=Button(framebutton,text="Insert",bg="black",fg="white",font=("times",16,"bold"),command=add,width=17)
    B1.grid(row=0,column=0)

    B2=Button(framebutton,text="Update",bg="black",fg="white",font=("times",16,"bold"),command=update,width=17)
    B2.grid(row=1,column=0)

    B3=Button(framebutton,text="Delete",bg="black",fg="white",font=("times",16,"bold"),command=delete,width=17)
    B3.grid(row=2,column=0)

    B4=Button(framebutton,text="Performance chart",bg="black",fg="white",font=("times",16,"bold"),command=performance,width=19)
    B4.grid(row=0,column=1)

    B5=Button(framebutton,text="Search details",bg="black",fg="white",font=("times",16,"bold"),command=search,width=19)
    B5.grid(row=1,column=1)

    B6=Button(framebutton,text="Show students details",bg="black",fg="white",font=("times",16,"bold"),command=show,width=19)
    B6.grid(row=2,column=1)

    B7=Button(framebutton,text="Clear",bg="black",fg="white",font=("times",16,"bold"),command=clear,width=17)
    B7.grid(row=3,column=0)

    B8=Button(framebutton,text="Exit",bg="black",fg="white",font=("times",16,"bold"),command=exit,width=19)
    B8.grid(row=3,column=1)

#-----------------------------------------------database connection button----------------------------------------------------------------
    connectbutton=ttk.Button(obj,text='Connect database',width=25,command=database_connection)
    connectbutton.place(x=1200,y=0)

#---------------------------------------------------------right frame---------------------------------------------------------------------------
    rightframe=Frame(obj,bg='purple')
    rightframe.place(x=630,y=75,width=860,height=700)

    title=Label(rightframe,bg="black",text="STUDENT RECORDS",font=("times",20,"bold"),fg="white")
    title.pack(side=TOP,fill=X) 

    scrollbarX=Scrollbar(rightframe,orient=HORIZONTAL)
    scrollbarY=Scrollbar(rightframe,orient=VERTICAL)

    table=ttk.Treeview(rightframe,columns=(0,1,2,3,4,5,6,7),xscrollcommand=scrollbarX,yscrollcommand=scrollbarY)

    scrollbarX.config(command=table.xview)
    scrollbarY.config(command=table.yview)

    scrollbarX.pack(side=BOTTOM,fill=X)
    scrollbarY.pack(side=RIGHT,fill=Y)

    table.heading('0',text='NAME',anchor=CENTER)
    table.heading('1',text='CLASS',anchor=CENTER)
    table.heading('2',text='ROLL NO',anchor=CENTER)
    table.heading('3',text='MOTHER NAME',anchor=CENTER)
    table.heading('4',text='FATHER NAME',anchor=CENTER)
    table.heading('5',text='E-MAIL',anchor=CENTER)
    table.heading('6',text='ADMIN_NO',anchor=CENTER)
    table.heading('7',text='TOTAL_MARKS',anchor=CENTER)
    table['show']='headings'
    table.bind("<Double-1>",getdata)


    table.pack(fill=BOTH)
    obj.update()
    obj.deiconify()
    obj.lift()
#---------------------------------------------------------------pie chart----------------------------------------------------------------------
log.mainloop()