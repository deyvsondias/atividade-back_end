

from django.shortcuts import render
from django.contrib.auth.decorators import login_required

@login_required(login_url='/')
def pagina_barbearia(request):
   
    return render(request, 'templates/barbearia.html')