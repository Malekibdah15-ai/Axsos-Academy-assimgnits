from django.shortcuts import render, redirect
import random

def index(request):
    # Initialize number if not already stored in session
    if 'number' not in request.session:
        request.session['number'] = random.randint(1, 100)
        request.session['result'] = ""
        request.session['guessed_number'] = None

    context = {
        'result': request.session.get('result', ''),
        'guessed_number': request.session.get('guessed_number')
    }
    return render(request, 'index.html', context)

def guess(request):
    if request.method == 'POST':
        user_guess = int(request.POST['guess'])
        number = request.session['number']
        user_guess =    request.session['guessed_number']

        if user_guess < number:
            request.session['result'] = "Too low!"
        elif user_guess > number:
            request.session['result'] = "Too high!"
        else:
            request.session['result'] = f"{number} was the number!"

    return redirect('/')

