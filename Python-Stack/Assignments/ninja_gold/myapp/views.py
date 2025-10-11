from django.shortcuts import render, redirect
from django.utils import timezone
import random

def index(request):
    if not request.session.get('gold'):
        request.session['gold'] = 0
    if not request.session.get('activities'):
        request.session['activities'] = []
    return render(request, 'index.html')

def process_money(request):
    if request.method == 'POST':
        location = request.POST.get('location')
        gold = 0
        time = timezone.now().strftime("%B %dth %Y %I:%M %p")
        if location == 'farm':
            gold = random.randint(10, 20)
        elif location == 'cave':
            gold = random.randint(5, 10)
        elif location == 'house':
            gold = random.randint(2, 5)
        elif location == 'quest':
            gold = random.randint(-50, 50)

        request.session['gold'] += gold
        activity = {
            'amount': gold,
            'time': time,
            'message': f"You entered a {location} and earned {gold} gold" if gold >= 0 else f"You failed a {location} and lost {-gold} gold"
        }
        request.session['activities'].insert(0, activity)
        request.session.modified = True
        return redirect('/')
    return redirect('/')