import csv
import wx

def avg(ret):
    with open("C:\\Users\\Malay Parmar\\Desktop\\students_marks.csv") as f:
        data=list(csv.DictReader(f))
    students=[]
    for row in data:
        students.append((
            row["Name"],
            [int(row["Maths"]),int(row["Physics"]),
             int(row["Chemistry"]),int(row["English"])]
        ))

    stu_total=len(students)
    math_total=sum([x[1][0] for x in students])
    phy_total=sum([x[1][1] for x in students])
    chem_total=sum([x[1][2] for x in students])
    eng_total=sum([x[1][3] for x in students])
    sub_avg={
        "Maths":math_total/stu_total,
        "Physics":phy_total/stu_total,
        "Chemistry":chem_total/stu_total,
        "English":eng_total/stu_total
    }

    student_avg=[(n,sum(m)/4) for n,m in students]
    overall_avg=sum(a for _,a in student_avg)/len(student_avg)
    above=[(n,round(a,2)) for n,a in student_avg if a>=overall_avg]
    below=[(n,round(a,2)) for n,a in student_avg if a<overall_avg]

    if ret=="AVERAGE":
        ket="Subject-wise Class Average:\n\n"
        for s,a in sub_avg.items():
            ket+=f"{s} : {a:.2f}\n"
        ket+=f"\nOverall Class Average: {overall_avg:.2f}\n"
        ket+=f"\nABOVE AVERAGE:\n{above}\n"
        ket+=f"\nBELOW AVERAGE:\n{below}\n"
        return ket

    return student_avg

def deviation(values,mean):
    tot=0.0
    for v in values:
        tot+=abs(v-mean)
    return tot/len(values)

def pot(averages):
    potentials=[]
    dic={}
    with open("C:\\Users\\Malay Parmar\\Desktop\\students_marks.csv",newline='') as file:
        reader=csv.reader(file)
        next(reader)
        for row in reader:
            name=row[0]
            marks=[float(mark) for mark in row[1:]]
            for student_name,avg in averages:
                if student_name==name:
                    md=deviation(marks,avg)
                    if md>15:
                        potentials.append(name)
                        dic.setdefault(name,marks)

    return f"STUDENTS WITH POTENTIAL:\n{potentials}\n\nDETAILS:\n{dic}"

def psfl():
    file=open("C:\\Users\\Malay Parmar\\Desktop\\students_marks.csv")
    csv_reader=csv.reader(file)
    next(csv_reader)
    result={}
    passed=[]
    failed=[]

    for data in csv_reader:
        marks=[int(data[1]),int(data[2]),int(data[3]),int(data[4])]
        name=data[0]
        if all(m>=33 for m in marks):
            result.setdefault(name,"pass")
            passed.append(name)
        else:
            result.setdefault(name,"fail")
            failed.append(name)

    return (
        f"{result}\n\n"
        f"PASSED:\n{passed}\n\n"
        f"FAILED:\n{failed}"
    )

def overall(avg):
    avg=int(avg)
    if avg>=91:
        return "A+"
    elif avg>=81:
        return "A"
    elif avg>=65:
        return "B"
    elif avg>=50:
        return "C"
    elif avg>=33:
        return "D"
    else:
        return "F"

def grad():
    input_file="C:\\Users\\Malay Parmar\\Desktop\\students_marks.csv"
    ketput_file="overall_grades.csv"

    with open(input_file,"r") as file:
        reader=csv.reader(file)
        next(reader)
        students=list(reader)

    with open(ketput_file,"w",newline="") as file:
        writer=csv.writer(file)
        writer.writerow(["Name","Final_Grade"])

        for row in students:
            name=row[0]
            marks=[int(m) for m in row[1:]]
            if any(m<33 for m in marks):
                writer.writerow([name,"F"])
            else:
                avg=sum(marks)/len(marks)
                grade=overall(avg)
                writer.writerow([name,grade])

    return "Overall grading saved to overall_grades.csv"

app=wx.App()
frame=wx.Frame(None,title="Student Performance System",size=(420,420))
panel=wx.Panel(frame)
panel.SetBackgroundColour(wx.Colour("BLUE"))
box=wx.BoxSizer(wx.VERTICAL)

btn_avg=wx.Button(panel,label="AVERAGE")
btn_pfl=wx.Button(panel,label="PASSFAIL")
btn_grd=wx.Button(panel,label="GRADES")
btn_pot=wx.Button(panel,label="POTENTIAL")
img=wx.Bitmap("pesu.png",wx.BITMAP_TYPE_PNG)
imgs=wx.StaticBitmap(panel,bitmap=img)

box.Add(btn_avg,0,wx.ALL|wx.EXPAND,10)
box.Add(btn_pfl,0,wx.ALL|wx.EXPAND,10)
box.Add(btn_grd,0,wx.ALL|wx.EXPAND,10)
box.Add(btn_pot,0,wx.ALL|wx.EXPAND,10)
box.Add(imgs,0,wx.ALL|wx.ALIGN_CENTER,10)
panel.SetSizer(box)

def show_msg(text):
    wx.MessageBox(text,"Result",wx.OK|wx.ICON_INFORMATION)

def on_average(event):
    show_msg(avg("AVERAGE"))

def on_passfail(event):
    show_msg(psfl())

def on_grades(event):
    show_msg(grad())

def on_potential(event):
    averages=avg("POTENTIAL")
    show_msg(pot(averages))

btn_avg.Bind(wx.EVT_BUTTON,on_average)
btn_pfl.Bind(wx.EVT_BUTTON,on_passfail)
btn_grd.Bind(wx.EVT_BUTTON,on_grades)
btn_pot.Bind(wx.EVT_BUTTON,on_potential)

frame.Show()
app.MainLoop()