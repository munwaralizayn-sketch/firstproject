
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
