from django.template import loader
from django.http import HttpResponse



def home(request):

    html_template = loader.get_template('home/main/index.html')

    username = request.user.username

    context = {}
    context['page'] = home
    context['username'] = username

    return HttpResponse(html_template.render(context, request))

def services(request):

    html_template = loader.get_template('home/main/services.html')

    username = request.user.username

    context = {}
    context['page'] = home
    context['username'] = username

    return HttpResponse(html_template.render(context, request))

def about(request):

    html_template = loader.get_template('home/main/about.html')
    
    username = request.user.username

    context = {}
    context['page'] = home
    context['username'] = username

    return HttpResponse(html_template.render(context, request))

def portfolio(request):

    html_template = loader.get_template('home/main/portfolio.html')
    
    username = request.user.username

    context = {}
    context['page'] = home
    context['username'] = username

    return HttpResponse(html_template.render(context, request))

def blog(request):

    html_template = loader.get_template('home/main/blog.html')
    
    username = request.user.username

    context = {}
    context['page'] = home
    context['username'] = username

    return HttpResponse(html_template.render(context, request))

def contact(request):

    html_template = loader.get_template('home/main/contact.html')
    
    username = request.user.username

    context = {}
    context['page'] = home
    context['username'] = username

    return HttpResponse(html_template.render(context, request))


