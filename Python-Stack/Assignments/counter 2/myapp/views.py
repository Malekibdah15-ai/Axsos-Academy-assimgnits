from django.shortcuts import render, redirect

# Create your views here.
def index(request):
    if "visting" in request.session:
        request.session['visting'] += 1
    else:
        request.session['visting'] = 1
        
    context = {
        'count' : request.session['visting']
    }
    return render(request, 'index.html', context)


def destroy_session(request):
    request.session.flush()
    
    return redirect('/')