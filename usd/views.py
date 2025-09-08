from django.shortcuts import render
from .models import BeforeAfter, Influncer
# Create your views here.
def usd(request):
    data = BeforeAfter.objects.all()
    data2 = Influncer.objects.all()
    context = {
        'data':data,
        'data2':data2,
    }
    return render(request, 'usd.html', context)
