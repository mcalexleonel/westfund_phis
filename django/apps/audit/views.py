from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.db.models import Q
from django.db.models import Count, When, Case



# from .models import *

import pandas as pd 
import numpy as np

import json




def paginator(request):

    if request.method == 'POST':

        product = request.POST.get('product')
        if request.POST.get('isopen') == 'on':
            isopen = True
        else:
            isopen = False

        user_id = request.user.id

        filters = Filter.objects.get(user_id=user_id)
        filters.product = product
        filters.is_open = isopen
        filters.save()

    else:
        user_id = request.user.id
        filters = Filter.objects.filter(user_id=user_id).first()

    return render(request, 'phis/compare_step2.html')




# basic table page
@login_required
def dashboard1(request):
    return render(request, 'pages/application/table/basic.html')

# data table page
@login_required
def dashboard2(request):
    return render(request, 'pages/application/table/data.html')

    # dynamic table page
@login_required
def dashboard3(request):
    return render(request, 'pages/mixed/dynamic_table.html')



@login_required
def report(request, report_name):
  
    context = {

               }


    return render(request, 'phis/components/report.html', context)


