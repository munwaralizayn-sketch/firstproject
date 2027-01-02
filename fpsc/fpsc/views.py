
from django.shortcuts import render, redirect


def home(request):

    languages = [
        'Python',
        'Java',
        'C++',
        'JavaScript',
        'PHP'
    ]

    if request.method == 'POST':

        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')

        request.session['name'] = name
        request.session['email'] = email
        request.session['message'] = message

        return redirect('success')

    return render(request, 'contacts.html', {
        'languages': languages
    })


def success(request):

    data = {
        'name': request.session.get('name'),
        'email': request.session.get('email'),
        'message': request.session.get('message')
    }

    return render(request, 'success.html', data)


def aboutus(request):

    return render(request, 'aboutus.html')

# Students Data
students_data = [
    {
        'id': 1,
        'name': 'Munawar Ali',
        'roll_no': 'BS2734',
        'course': 'BS Computer Science',
        'semester': '5th',
        'age': 22,
        'gender': 'Male',
        'email': 'munawar@example.com',
        'phone': '03001234567',
        'address': 'Gilgit, Pakistan',
        'dob': '2004-01-15',
        'hobbies': 'Programming, Reading, Cricket',
        'bio': 'I am a Computer Science student interested in web development.'
    },
    {
        'id': 2,
        'name': 'Ali Ahmed',
        'roll_no': 'BS2735',
        'course': 'BS Computer Science',
        'semester': '4th',
        'age': 21,
        'gender': 'Male',
        'email': 'ali@example.com',
        'phone': '03001234568',
        'address': 'Gilgit, Pakistan',
        'dob': '2005-02-10',
        'hobbies': 'Football, Coding',
        'bio': 'I enjoy learning new programming languages.'
    },
    {
        'id': 3,
        'name': 'Ahmed Khan',
        'roll_no': 'BS2736',
        'course': 'BS Information Technology',
        'semester': '3rd',
        'age': 20,
        'gender': 'Male',
        'email': 'ahmed@example.com',
        'phone': '03001234569',
        'address': 'Hunza, Pakistan',
        'dob': '2006-03-12',
        'hobbies': 'Gaming, Reading',
        'bio': 'I am interested in information technology.'
    },
    {
        'id': 4,
        'name': 'Usman Ali',
        'roll_no': 'BS2737',
        'course': 'BS Computer Science',
        'semester': '6th',
        'age': 23,
        'gender': 'Male',
        'email': 'usman@example.com',
        'phone': '03001234570',
        'address': 'Skardu, Pakistan',
        'dob': '2003-05-20',
        'hobbies': 'Cricket, Photography',
        'bio': 'I want to become a professional software developer.'
    },
    {
        'id': 5,
        'name': 'Hamza Khan',
        'roll_no': 'BS2738',
        'course': 'BS Information Technology',
        'semester': '2nd',
        'age': 20,
        'gender': 'Male',
        'email': 'hamza@example.com',
        'phone': '03001234571',
        'address': 'Gilgit, Pakistan',
        'dob': '2006-06-18',
        'hobbies': 'Traveling, Coding',
        'bio': 'I am passionate about learning technology.'
    }
]


# Students Page
def students(request):
    return render(request, 'students.html', {
        'students': students_data
    })


# Student Details Page
def student_details(request, student_id):

    student = next(
        (s for s in students_data if s['id'] == student_id),
        None
    )

    if student is None:
        return render(request, 'students.html', {
            'students': students_data
        })

    return render(request, 'student_details.html', {
        'student': student
    })

def newpage(request):
    return render(request, 'newpage.html')
