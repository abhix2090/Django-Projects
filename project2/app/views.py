from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
student1={'rollno':1,'name':'Ram','course':'AWS'}
student_marks={'rollno':1,'sub1':50,'sub2':30}
student2={'rollno':2,'name':'Brr','course':'AZURE'}
student_marks={'rollno':2,'sub1':30,'sub2':60}

def display_student(request):
    result="Pass" if student_marks['sub1']>=40 and student_marks['sub2']>=40  else "Fail"
    output=f'''<HTML>
    <BODY>
    <table border="1" width=50%>
    <th>Rollno.</th>
    <th>Name</th>
    <th>Course</th>
    <th>Result</th>
    <tr>
    <td>{student1['rollno']}</td>
    <td>{student1['name']}</td>
    <td>{student1['course']}</td>
    <td>{result}</td>

    </tr>
     <tr>
    <td>{student2['rollno']}</td>
    <td>{student2['name']}</td>
    <td>{student2['course']}</td>
    <td>{result}</td>
    </tr>
    </table>
    </body>
    </html>'''
    response=HttpResponse(output)
    return response
def find_result(request):
    result="Pass" if student_marks['sub1']>=40 and student_marks['sub2']>=40  else "Fail"
    output=f'''<HTML>
    <BODY>
    <p>Rollno:{student_marks['rollno']}<br>
    Subjetc1:{student_marks['sub1']}<br>
    Subject2:{student_marks['sub2']}<br>
    Result:{result}</p>
    </body>
    </html>'''
    response=HttpResponse(output)
    return response


