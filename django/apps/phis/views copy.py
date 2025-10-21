from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.db.models import Q
from django.db.models import Count, When, Case

from ..home.models import *

from .models import *

import pandas as pd 
import numpy as np

import json

select_product = 'all'
select_fund = ['all']
select_type = ['all']
select_state = ['all']

list_Scale = {"All":"All the covers avilable",
              "Single":"Covers only one person",
              "Couple":"Covers two adults (and no-one else)",
              "Family":"Covers two adults and child/student dependants",
              "SingleParentFamily":"Covers one adult plus child/student dependant",
              "ChildrenOnly":"Covers child/student dependants only",
              "ExtendedFamily":"3 or more people, at least 3 of whom are adults - includes cover for child/student dependants",
              "SingleAnyDependants":"Covers one adult plus child/student and non-student dependants",
              "CoupleAnyDependants":"Covers two adults plus child/student and non-student dependants"}


list_WaitingPeriodTitle = ["SubAcute","PreExisting","PregnancyBirth","Other"]
lst_ProductType = ["Hospital","GeneralHealth","Combined"]
lst_State = ['All','NSW','VIC','QLD','SA','WA','NT','TAS']
list_whoiscovered_title = ['Child','Student','NonClassified','NonStudent','ConditionalNonStudent','Disability']

list_hospitaltier_title = ["Gold","Silver","SilverPlus","Bronze","BronzePlus","BasicPlus","Basic"]
list_medicalServices_title = ['AssistedReproductive','BackNeckSpine','Blood','BoneJointMuscle','BrainNervousSystem','BreastSurgery','Cataracts','ChemotherapyRadiotherapyImmunotherapy',
'DentalSurgery','Diabetes','Dialysis','DigestiveSystem','EarNoseThroat','Eye','GastrointestinalEndoscopy','Gynaecology','HeartVascular','HerniaAppendix',
'HospitalPsychiatric','ImplantationHearingDevices','InsulinPumps','JointReconstructions','JointReplacements','KidneyBladder','LungChest','MaleReproductive',
'MiscarriageTerminationOfPregnancy','PainManagement','PainManagementWithDevice','PalliativeCare','PlasticReconstructiveSurgery','PodiatricSurgery',
'PregnancyBirth','Rehabilitation','Skin','SleepStudies','TonsilsAdenoidsGrommets','WeightLossSurgery']

list_providerservices_title = ['Optical','Dental']
list_generalhealthservices_title = ['Acupuncture','AntenatalPostnatal','Audiology','ChineseHerbalMedicine','Chiropractic','DentalGeneral','DentalMajor','Dietetics','Endodontic',
'ExercisePhysiology','GlucoseMonitor','HealthManagement','HearingAids','HomeNursing','NonPBS','OccupationalTherapy','Optical','Orthodontic','Orthoptics','Orthotics',
'Osteopathy','Physiotherapy','Podiatry','Psychology','RemedialMassage','SpeechTherapy','Vaccinations']

lst_Covertypes = list(list_Scale.keys())

def filter_covers(product):
    cover_type = []
    cover_state = []
    di = {'cover_type': cover_type,'cover_state': cover_state,'cover_type': cover_type}
    return di

def convert_df_to_qs(df):
    cols = [i for i in df]
    queryset = [dict(zip(cols, i)) for i in df.values]
    return queryset

def order_name_columns(df,product,isopen,companies):
    di = {'hospital':{True:'totalproductshospitalopen', False:'totalproductshospital'},
        'combine':{True:'totalproductscombineopen', False:'totalproductscombine'},
        'general':{True:'totalproductsgeneralhealthopen', False:'totalproductsgeneralhealth'},
        'all':{True:'totalproductsopen', False:'totalproducts'}}
    
    var = di[product][isopen]
    df = df[['funditemid', var,'fundname', 'address_town', 'website']]
    df = df.rename(columns={var:'totalproducts'})


    df = df[~df['totalproducts'].isna()]

    df1 = df[df['fundname'].str.contains('Westfund')].copy()
    df2 = df[~df['fundname'].str.contains('Westfund')].copy()
    df2 = df2.sort_values(by='totalproducts', ascending=False)

    df = pd.concat([df1,df2])
    df['checked'] = np.where(df['funditemid'].isin(companies), 'checked', 'nochecked')

    return df

def pagination(queryset, page_number, row_size):

    paginator = Paginator(queryset, row_size)
    # num_items = paginator.count
    page_range = paginator.page_range
    num_items = paginator.num_pages
    # num_items = paginator.page_range
    # print(page_range)

    try:
        page_obj = paginator.get_page(page_number)  # returns the desired page object
    except PageNotAnInteger:
        page_number = 1
        page_obj = paginator.page(page_number)
    except EmptyPage:
        page_number = paginator.num_pages
        page_obj = paginator.page(page_number)

    shift_start = (page_number-1) * row_size

    start = min(page_range) + shift_start
    end = max(page_range) + shift_start

    
    page_state = str(start) + ' - ' + str(end)

    return page_obj, num_items, page_state, page_range

def reorder_list(lst, first_cols=[],last_cols=[],drop_cols=[]):
    cols = lst
    cols = list(set(cols)-set(drop_cols))
    cols = list(set(cols)-set(first_cols))
    cols = list(set(cols)-set(last_cols))

    temp_order = first_cols+cols+last_cols
    new_order = []
    
    for var in temp_order:
        if var in lst:
            new_order.append(var) 
    
    return new_order

def GenerateRawQuery(filters, step):

    company = filters.company2 if step == 4 else filters.company1

    list_filters = []

    if filters.product in ['Hospital','GeneralHealth']:
        var = f" ProductType = '{filters.product}' \n "
        list_filters.append(var)

    if filters.is_open:
        var = " ProductStatus = 'Open' \n "
        list_filters.append(var)

    if filters.non_corporate:
        var = " phi_ID in (SELECT phi_ID FROM PHI_Corporate_2A WHERE IsCorporate = 0) \n "
        list_filters.append(var)

    var = f" State ='{filters.coverState.upper()}' "
    list_filters.append(var)

    if filters.coverType == 'Single':
        var = " phi_ID in (SELECT phi_ID FROM PHI_WhoIsCovered_4A WHERE OnlyOnePerson = 1) \n "
        list_filters.append(var)
    elif filters.coverType == 'Family':
        var = " phi_ID in (SELECT phi_ID FROM PHI_WhoIsCovered_4B WHERE NumberOfAdults = 2) \n "
        var2 = " phi_ID in (SELECT DISTINCT(phi_ID) FROM PHI_WhoIsCovered_4C WHERE Covered = 1) \n "
        list_filters.append(var)
        list_filters.append(var2)
    
    list_filters_hosp = list_filters.copy()
    list_filters_extr = list_filters.copy()

    if step != 2:

        list_groupcode = json.loads(filters.list_groupcode)
        if len(list_groupcode) > 0:
            lst_string =  "', '".join(list_groupcode)
            lst_string = "'"+lst_string+"'"
            var = f" ProductGroupCode in ({lst_string}) \n "
            list_filters.append(var)
            list_filters_hosp.append(var)
            list_filters_extr.append(var)
        

        list_whoiscovered = json.loads(filters.list_whoiscovered)
        if len(list_whoiscovered) > 0:
            lst_string =  "', '".join(list_whoiscovered)
            lst_string = "'"+lst_string+"'"
            var = f" phi_ID IN (SELECT DISTINCT(phi_ID) FROM PHI_WhoIsCovered_4C WHERE Covered = 1 AND Title in ({lst_string})) \n "
            list_filters.append(var)
            list_filters_hosp.append(var)
            list_filters_extr.append(var)
        
        list_hospitaltier = json.loads(filters.list_hospitaltier)
        if len(list_hospitaltier) > 0:
            lst_string =  "', '".join(list_hospitaltier)
            lst_string = "'"+lst_string+"'"
            var = f" phi_ID IN (SELECT DISTINCT(phi_ID) FROM PHI_HospitalCover_9A WHERE HospitalTier in ({lst_string})) \n "
            list_filters.append(var)
            list_filters_hosp.append(var)

        list_medicalservices = json.loads(filters.list_medicalservices)
        if len(list_medicalservices) > 0:
            lst_string =  "', '".join(list_medicalservices)
            lst_string = "'"+lst_string+"'"
            var = f" phi_ID IN (SELECT DISTINCT(phi_ID) FROM PHI_HospitalCover_9E WHERE Cover = 'Covered' AND Title in ({lst_string})) \n "
            list_filters.append(var)
            list_filters_hosp.append(var)

        list_providerservices = json.loads(filters.list_providerservices)
        if len(list_providerservices) > 0:
            lst_string = "', '".join(list_providerservices)
            lst_string = "'"+lst_string+"'"
            var = f" phi_ID IN (SELECT DISTINCT(phi_ID)  FROM PHI_GeneralHealthCover_10D WHERE PHI_GeneralHealthCover_10D_ID IN (SELECT DISTINCT(PHI_GeneralHealthCover_10D_ID) FROM PHI_GeneralHealthCover_10F WHERE [0] IN ({lst_string}))) \n "
            list_filters.append(var)
            list_filters_extr.append(var)

        list_generalhealthservices = json.loads(filters.list_generalhealthservices)
        if len(list_generalhealthservices) > 0:
            lst_string =  "', '".join(list_generalhealthservices)
            lst_string = "'"+lst_string+"'"
            var = f" phi_ID IN (SELECT DISTINCT(phi_ID) FROM PHI_GeneralHealthCover_10H WHERE Covered = 1 AND Title in ({lst_string})) \n "
            list_filters.append(var)
            list_filters_extr.append(var)



    filter_1 = 'WHERE'+'AND'.join(list_filters)


    query_funds = """
    SELECT A.*, B.Num_Products
    FROM Funds_Main_1A AS A 
    INNER JOIN (SELECT FundItemID, COUNT(ProductItemID) AS 'Num_Products'
                FROM (SELECT FundItemID, ProductItemID FROM PHI_Main_1A {}) AS X
                GROUP BY FundItemID) AS B 
    ON A.FundItemID = B.FundItemID
    ORDER BY (CASE WHEN A.FundItemID = '{}' THEN 1 ELSE 2 END), Num_Products DESC
    """.format(filter_1, company)

    var = f" FundItemID = '{company}' "
    list_filters.append(var)
    list_filters_hosp.append(var)
    list_filters_extr.append(var)

    var = f" ProductType = 'Hospital' "
    list_filters_hosp.append(var)

    filter_2 = 'WHERE'+'AND'.join(list_filters_hosp)

    query_hosp ="SELECT * FROM PHI_Main_1A {} ".format(filter_2)

    var = f" ProductType = 'GeneralHealth'"
    list_filters_extr.append(var)

    filter_3 = 'WHERE'+'AND'.join(list_filters_extr)

    query_extr ="SELECT * FROM PHI_Main_1A {} ".format(filter_3)

    var = f" ProductType = 'Combined' "
    list_filters.append(var)

    filter_4 = 'WHERE'+'AND'.join(list_filters)

    query_comb ="SELECT * FROM PHI_Main_1A {} ".format(filter_4)

    return query_funds, query_hosp, query_extr, query_comb

def CreateTables2(filters, step, page_hosp, page_extr, page_comb, num_rows):

    query_funds, query_hosp, query_extr, query_comb = GenerateRawQuery(filters, step)

    # print(query_funds)
    # print('##############')
    # print(query_hosp)
    # print('##############')
    # print(query_extr)
    # print('##############')
    # print(query_comb)

    qs_funds = FundsMain1A.objects.using("phis_data").raw(query_funds)

    qs_hosp = PhiMain1A.objects.using("phis_data").raw(query_hosp)
    page_obj, num_items, page_state, page_range = pagination(qs_hosp, page_hosp, num_rows)
    hosp_paginator = {'page_obj':page_obj, 'num_items':num_items, 'page_state':page_state, 'page_range':page_range}
    
    qs_extr = PhiMain1A.objects.using("phis_data").raw(query_extr)
    page_obj, num_items, page_state, page_range = pagination(qs_extr, page_extr, num_rows)
    extr_paginator = {'page_obj':page_obj, 'num_items':num_items, 'page_state':page_state, 'page_range':page_range}
    
    qs_comb = PhiMain1A.objects.using("phis_data").raw(query_comb)
    page_obj, num_items, page_state, page_range = pagination(qs_comb, page_comb, num_rows) 
    comb_paginator = {'page_obj':page_obj, 'num_items':num_items, 'page_state':page_state, 'page_range':page_range}

    return qs_funds, hosp_paginator, extr_paginator, comb_paginator


def  CreateTables(filters, step):
    # Filter cover with ProductType, CoverType, coverState, is_open, Non_corporate
    qs = PhiSummary.objects.using("phis_data").values()

    company_id =  filters.company1 if step == 2 else filters.company2


    if filters.product !='Combined':
        qs = qs.filter(producttype=filters.product, state=filters.coverState.upper() )
    else:
        qs = qs.filter(state=filters.coverState.upper() )

    if filters.is_open :
        qs = qs.filter(productstatus='Open')

    if filters.non_corporate :
        qs = qs.filter(iscorporate=False)

    di_coverType = {"Single":qs.filter(family=True),  "Couple":qs.filter(family=True), "Family":qs.filter(family=True),
                    "SingleParentFamily":qs.filter(family=True), "ChildrenOnly":qs.filter(family=True), "ExtendedFamily":qs.filter(family=True),
                    "SingleAnyDependants":qs.filter(family=True), "CoupleAnyDependants":qs.filter(family=True)}

    if filters.coverType != 'All' :
        qs = di_coverType[filters.coverType]


    grouped_qs = qs.values('funditemid','fundname',)
    grouped_qs = grouped_qs.annotate(Num_Products=Count('productitemid'), Order=Case(When(funditemid=company_id, then=1), default=2, output_field=models.IntegerField(),))
    grouped_qs = grouped_qs.order_by('Order','-Num_Products')            



    page_hosp =  filters.page_hosp1 if step == 2 else filters.page_hosp2
    page_extr =  filters.page_extr1 if step == 2 else filters.page_extr2
    page_comb =  filters.page_comb1 if step == 2 else filters.page_comb2

    ## Hospital

    qs_temp = qs.filter(producttype='Hospital', funditemid=company_id)
    page_obj, num_items, page_state, page_range = pagination(qs_temp, page_hosp, 10)
    hosp_paginator = {'page_obj':page_obj, 'num_items':num_items, 'page_state':page_state, 'page_range':page_range}
    
    ## GeneralHealth

    qs_temp = qs.filter(producttype='GeneralHealth', funditemid=company_id)
    page_obj, num_items, page_state, page_range = pagination(qs_temp, page_extr, 10)
    extr_paginator = {'page_obj':page_obj, 'num_items':num_items, 'page_state':page_state, 'page_range':page_range}

    ## Combined

    qs_temp = qs.filter(producttype='Combined', funditemid=company_id)
    page_obj, num_items, page_state, page_range = pagination(qs_temp, page_comb, 10)
    comb_paginator = {'page_obj':page_obj, 'num_items':num_items, 'page_state':page_state, 'page_range':page_range}

    return grouped_qs, hosp_paginator, extr_paginator, comb_paginator

def UpdateFilterProducts(user_id, company, lst_productitem):

    company = company.split('#&#')

    lst_productitem_save = set(FilterProducts.objects.filter(user_id=user_id).values_list('productItem', flat=True))
    for product in lst_productitem:
        product = product.split('#&#')
        if product[0] not in lst_productitem_save:
            FilterProducts.objects.create(user_id=user_id, fundItem = company[0], fundName = company[1], productItem = product[0], productName= product[1])

def CreateDataSection5(lst_products):
            
    di = {}
    for e in lst_products:
        if e[0] not in di.keys():
            di[e[0]] = e[1]
    
    data = []
    for key in di.keys():
        fundItem = key
        fundName = di[key]
        lst_temp = []
        for e in lst_products:
            if e[0] == key:
                productItem = e[2]
                productName = e[3]
                lst_temp.append({'productItem':productItem,'productName':productName}) 
        data.append({'fundItem':fundItem,'fundName':fundName,'covers':lst_temp})
    
    return data

import sqlalchemy as sa
import urllib.parse

def SQLConnect (query):
    """
    Search odbc in our local program and check for version of odbc. 'ODBC Data Source Administrator'
    """
    
    server = 'prdsql02'
    database = 'PH_SIS'
    username = 'phsis'
    password = 'yCznYO2FWCqrh99E'
    
    try:
        # GET THE CONNECTION OBJECT (ENGINE) FOR THE DATABASE
        params = urllib.parse.quote_plus("DRIVER={ODBC Driver 13 for SQL Server};"
                                     "SERVER="+server+";"
                                     "DATABASE="+database+";"
                                     "UID="+username+";"
                                     "PWD="+ password+";"
                                    "Trusted_Connection=no")

        engine = sa.create_engine("mssql+pyodbc:///?odbc_connect={}".format(params))
        connection = engine.connect()
        
        # print(f"Connection to the {host} for user {user} created successfully.")

        try:
            df = pd.read_sql(query,connection)
            print(f"Reading {len(df)} rows")
            
            return df
        except:
            print(f"Error writing {len(df)} rows")
        connection.close()

    except Exception as ex:
        print("Connection could not be made due to the following error: \n", ex)
                
    return pd.DataFrame()


################


@login_required
def phis_app(request):
    return render(request, 'phis/dahsboard.html')

@login_required
def agent(request):
    return render(request, 'phis/agent.html')


@login_required
def steps_start(request):
    user_id = request.user.id
    
    filters = Filter.objects.filter(user_id=user_id)
    optional = OptionalSection.objects.filter(user_id=user_id)
    
    serialized_list = json.dumps([])

    if not filters.first():
        print('crete new filter')
        filters = Filter.objects.create(user_id=user_id)
    else:
        filters = Filter.objects.get(user_id=user_id)
        filters.product = 'Combined'
        filters.is_open = True
        filters.non_corporate = True
        filters.coverType = 'All'
        filters.coverState = 'All'

        filters.company1 = 'b7d5ecf0-c19c-498a-bd25-18749c768954'
        filters.page_hosp1 = 1
        filters.page_extr1 = 1
        filters.page_comb1 = 1

        filters.list_groupcode = serialized_list
        filters.list_whoiscovered = serialized_list
        filters.list_hospitaltier = serialized_list
        filters.list_medicalservices = serialized_list
        filters.list_providerservices = serialized_list
        filters.list_generalhealthservices = serialized_list

        filters.company2 = 'b7d5ecf0-c19c-498a-bd25-18749c768954'
        filters.page_hosp2 = 1
        filters.page_extr2 = 1
        filters.page_comb2 = 1
        
        filters.save()

    if not optional.first():
        print('crete new filter')
        optional = OptionalSection.objects.create(user_id=user_id)
    else:
        optional = OptionalSection.objects.get(user_id=user_id)
        optional.groupcode = serialized_list
        optional.whoiscovered = serialized_list
        optional.hospitaltier = serialized_list
        optional.medicalservice = serialized_list
        optional.providerservice = serialized_list
        optional.generalhealthservice = serialized_list
        optional.save()

    products = FilterProducts.objects.filter(user_id=user_id)
    products.delete()

    context = {}
    context['filters'] = filters
    context['lst_ProductType'] = lst_ProductType
    context['lst_Covertypes'] = lst_Covertypes
    context['lst_State'] = lst_State
    context['progress'] = 1

    return render(request, 'phis/steps.html', context)

@login_required
def steps_get(request, step):

    user_id = request.user.id
    
    filters = Filter.objects.filter(user_id=user_id).first()

    context = {}
    context['filters'] = filters
    context['lst_ProductType'] = lst_ProductType
    context['lst_Covertypes'] = lst_Covertypes
    context['lst_State'] = lst_State
    context['progress'] = int(step)

    return render(request, 'phis/steps.html', context)


@login_required
def steps_post(request):

    user_id = request.user.id

    if request.method == 'POST':

        if 'jumpstep2' in request.POST:

            step = 2

            form = request.POST

            filters = Filter.objects.get(user_id=user_id)
            filters.product = form.get('product')
            filters.is_open = True if form.get('isopen') == 'on' else False
            filters.non_corporate = True if form.get('noncorporate') == 'on' else False
            filters.coverType = form.get('cover_type')
            filters.coverState = form.get('cover_state')
            filters.save()

            grouped_qs, hosp_paginator, extr_paginator, comb_paginator = CreateTables(filters, step)

            context = {}
            context['filters'] = filters
            context['qs_funds'] = grouped_qs
            context['hosp_paginator'] = hosp_paginator
            context['extr_paginator'] = extr_paginator
            context['comb_paginator'] = comb_paginator
            context['progress'] = step


            return render(request, 'phis/steps.html', context)

        elif 'jumpstep3' in request.POST:

            products = FilterProducts.objects.filter(user_id=user_id)
            products.delete()

            step = 3
            
            form = request.POST
            print(form)
            company = form.get('select-company')
            lst_productitem = form.getlist('lst-productitem')

            UpdateFilterProducts(user_id, company, lst_productitem)

            filters = Filter.objects.get(user_id=user_id)
            filters.company1 = company.split('#&#')[0]
            filters.save()

            lst_products = set(FilterProducts.objects.filter(user_id=user_id).values_list('productItem', flat=True))

            list_product_id = set(PhiMain1A.objects.using("phis_data").filter(productitemid__in=lst_products).values_list('phi_id', flat=True))

            if len(list_product_id) > 0:

                model = OptionalSection.objects.get(user_id=user_id)

                list_groupcode = list(set(PhiMain1A.objects.using("phis_data").filter(phi_id__in=list_product_id).values_list('productgroupcode', flat=True)))
                serialized_list = json.dumps(list_groupcode)
                model.groupcode = serialized_list  

                list_whoiscovered = list(set(PhiWhoiscovered4C.objects.using("phis_data").filter(phi_id__in=list_product_id, covered = 1).values_list('title', flat=True)))
                serialized_list = json.dumps(list_whoiscovered)
                model.whoiscovered = serialized_list  

                list_hospitaltier = list(set(PhiHospitalcover9A.objects.using("phis_data").filter(phi_id__in=list_product_id).values_list('hospitaltier', flat=True)))
                serialized_list = json.dumps(list_hospitaltier)
                model.hospitaltier = serialized_list  

                list_medicalservices = list(set(PhiHospitalcover9E.objects.using("phis_data").filter(phi_id__in=list_product_id, cover = 'Covered').values_list('title', flat=True)))
                serialized_list = json.dumps(list_medicalservices)
                model.medicalservice = serialized_list  

                list_10D = set(PhiGeneralhealthcover10D.objects.using("phis_data").filter(Q(phi_id__in=list_product_id) & Q(covered='Covered') & ((Q(state='ALL') | Q(state=filters.coverState)))).values_list('phi_generalhealthcover_10d_id', flat=True))
                list_providerservices = list(set(PhiGeneralhealthcover10F.objects.using("phis_data").filter(phi_generalhealthcover_10d_id__in=list_10D).values_list('number_0', flat=True)))
                serialized_list = json.dumps(list_providerservices)
                model.providerservice = serialized_list  

                list_generalhealthservices = list(set(PhiGeneralhealthcover10H.objects.using("phis_data").filter(phi_id__in=list_product_id, covered = 1).values_list('title', flat=True)))
                serialized_list = json.dumps(list_generalhealthservices)
                model.generalhealthservice = serialized_list  

                model.save()

            else:
                
                list_groupcode = []
                list_whoiscovered = list_whoiscovered_title

                list_hospitaltier = list_hospitaltier_title
                list_medicalservices = list_medicalServices_title

                list_providerservices = list_providerservices_title
                list_generalhealthservices = list_generalhealthservices_title
                
            # print(list_groupcode)
            # print(list_whoiscovered)
            # print(list_hospitaltier)
            # print(list_medicalservices)
            # print(list_providerservices)
            # print(list_generalhealthservices)
            
            # lst_productitem = set(FilterProducts.objects.filter(user_id=user_id).values_list('productItem', flat=True))
            filters = Filter.objects.filter(user_id=user_id).first()
            context = {}
            context['filters'] = filters
            # context['lst_productitem'] = lst_productitem

            context['groupcode'] = list_groupcode
            context['whoiscovered'] = list_whoiscovered
            context['hospitaltier'] = list_hospitaltier
            context['medicalservices'] = list_medicalservices
            context['providerservices'] = list_providerservices
            context['generalhealthservices'] = list_generalhealthservices

            context['progress'] = step

            return render(request, 'phis/steps.html',context)

        elif 'jumpstep4' in request.POST:

            step = 4
            
            form = request.POST        

            filters = Filter.objects.get(user_id=user_id)

            serialized_list = json.dumps(form.getlist('productgroup'))
            filters.list_groupcode = serialized_list
            serialized_list = json.dumps(form.getlist('whoiscovered'))
            filters.list_whoiscovered = serialized_list

            serialized_list = json.dumps(form.getlist('hospitalTier'))   
            filters.list_hospitaltier = serialized_list
            serialized_list = json.dumps(form.getlist('providerservices'))
            filters.list_medicalservices = serialized_list

            serialized_list = json.dumps(form.getlist('medicalservices'))
            filters.list_providerservices = serialized_list
            serialized_list = json.dumps(form.getlist('healthservices'))
            filters.list_generalhealthservices = serialized_list

            filters.save()

            
            filters = Filter.objects.filter(user_id=user_id).first()
            lst_productitem = set(FilterProducts.objects.filter(user_id=user_id).values_list('productItem', flat=True))

            # print(Filter.objects.filter(user_id=user_id).values_list())

            qs_funds, hosp_paginator, extr_paginator, comb_paginator = CreateTables(filters, step, 1, 1 ,1 ,10)
            
            context = {}
            context['filters'] = filters
            context['lst_productitem'] = lst_productitem

            context['qs_funds'] = qs_funds
            context['hosp_paginator'] = hosp_paginator
            context['extr_paginator'] = extr_paginator
            context['comb_paginator'] = comb_paginator

            context['progress'] = step

            return render(request, 'phis/steps.html',context)

        elif 'jumpstep5' in request.POST:

            step = 5

            form = request.POST

            # print(form)

            company = form.get('select-company')
            lst_productitem = form.getlist('lst-productitem')

            UpdateFilterProducts(user_id, company, lst_productitem)

            filters = Filter.objects.get(user_id=user_id)
            filters.company2 = company.split('#&#')[0]
            filters.save()

            lst_products = FilterProducts.objects.filter(user_id=user_id).values_list('fundItem','fundName','productItem','productName')

            data = CreateDataSection5(lst_products)

            # print(data)

            # """
            # [{'fundItem': 'b7d5ecf0-c19c-498a-bd25-18749c768954', 
            #   'fundName': 'Westfund Limited', 
            #   'covers': [{'productItem': '6C5FADF6-931A-41F4-BD5E-45492742CF07', 'productName': 'Silver 750 Hospital'}, 
            #              {'productItem': '170BDBC9-7D7B-484E-B4BF-39F15DAB5D70', 'productName': 'Silver Plus Assure Hospital'}, 
            #              {'productItem': 'FD8B1744-F46F-416D-ABC7-A57C4785D2F5', 'productName': 'Mid Extras'}, 
            #              {'productItem': '9D32414B-DB77-4564-826F-522D89D2C7D4', 'productName': 'Ambulance'}]}, 
            #  {'fundItem': '08367fd7-fc9e-42ff-8b97-3ced03718863', 
            #   'fundName': 'nib Health Funds Ltd.', 
            #   'covers': [{'productItem': 'F42B37C6-32AC-45C1-A84B-4B93DBAB24E4', 'productName': 'Basic Kickstarter $500 Excess'}, 
            #              {'productItem': '96AAEBF0-C52A-4E02-8331-C652E93AA451', 'productName': 'Basic Kickstarter $750 Excess'}]}]
            # """



            filters = Filter.objects.filter(user_id=user_id).first()

            context = {}
            context['filters'] = filters
            context['lst_productitem'] = lst_productitem
            
            context['num_companies'] = len(data)
            context['companies_group'] = data

            context['progress'] = step
            
            return render(request, 'phis/steps.html', context)
        
        elif 'button-sc' in request.POST :

            form = request.POST

            step = int(form.get('button-sc'))

            # print (form)

            if step == 2:
                company = form.get('select-company')
                filters = Filter.objects.get(user_id=user_id)
                filters.company1 = company.split('#&#')[0]
                filters.save()
            else:
                company = form.get('select-company')
                lst_productitem = form.getlist('lst-productitem')

                UpdateFilterProducts(user_id, company, lst_productitem)

                filters = Filter.objects.get(user_id=user_id)
                filters.company2 = company.split('#&#')[0]
                filters.save()

            filters = Filter.objects.filter(user_id=user_id).first()

            lst_productitem = set(FilterProducts.objects.filter(user_id=user_id).values_list('productItem', flat=True))

            # list_groupcode = json.loads(filters.list_groupcode)
            # list_whoiscovered = json.loads(filters.list_whoiscovered)
            # list_hospitaltier = json.loads(filters.list_hospitaltier)
            # list_medicalservices = json.loads(filters.list_medicalservices)
            # list_providerservices = json.loads(filters.list_providerservices)
            # list_generalhealthservices = json.loads(filters.list_generalhealthservices)

            qs_funds, hosp_paginator, extr_paginator, comb_paginator = CreateTables(filters, step, 1, 1 ,1 ,10)
            
            context = {}
            context['filters'] = filters
            context['lst_productitem'] = lst_productitem

            context['qs_funds'] = qs_funds
            context['hosp_paginator'] = hosp_paginator
            context['extr_paginator'] = extr_paginator
            context['comb_paginator'] = comb_paginator

            context['progress'] = step

            return render(request, 'phis/steps.html',context)
        
        else:
            print('error!!!!')
            step = 1
            filters = Filter.objects.filter(user_id=user_id).first()

            context = {}
            context['filters'] = filters
            context['progress'] = step
            
            return render(request, 'phis/steps.html', context)
    
    else:
        
        filters = Filter.objects.get(user_id=user_id)
        form = request.GET
        step = int(form.get('step'))

        v_hosp = form.get('page_hosp')
        v_extr = form.get('page_extr')
        v_comb = form.get('page_comb')
        
        if step in (2, 4):
            if v_hosp  != None:
                v_hosp = int(v_hosp)
                filters.page_hosp1 = v_hosp
                qs_funds, hosp_paginator, extr_paginator, comb_paginator = CreateTables(filters, step, v_hosp, filters.page_extr1 , filters.page_comb1 ,10)
        
            elif v_extr!= None:
                v_extr = int(v_extr)
                filters.page_extr1 = v_extr
                qs_funds, hosp_paginator, extr_paginator, comb_paginator = CreateTables(filters, step, filters.page_hosp1 , v_extr , filters.page_comb1 ,10)
            elif v_comb != None:
                v_comb = int(v_comb)
                filters.page_extr1 = v_comb
                qs_funds, hosp_paginator, extr_paginator, comb_paginator = CreateTables(filters, step, filters.page_hosp1 , filters.page_extr1  , v_comb ,10)

            filters.save()

            filters = Filter.objects.filter(user_id=user_id).first()

            context = {}
            context['filters'] = filters

            context['qs_funds'] = qs_funds
            context['hosp_paginator'] = hosp_paginator
            context['extr_paginator'] = extr_paginator
            context['comb_paginator'] = comb_paginator
            
            context['progress'] = step
            
            return render(request, 'phis/steps.html', context)

        else:
            step = 1

            filters.save()

            filters = Filter.objects.filter(user_id=user_id).first()

            context = {}
            context['filters'] = filters
            
            context['progress'] = step
            
            return render(request, 'phis/steps.html', context)




def transpose_view(data):


    if not data:
        transposed_data = []
    else:
        # Extract keys (column names)
        keys = data[0].keys()

        # Extract values and transpose using zip
        transposed_data = list(zip(*[item.values() for item in data]))

        # Convert transposed data to list of dictionaries
        transposed_data = [dict(zip(keys, row)) for row in transposed_data]

    return transposed_data


@login_required
def report(request):
    
    user_id = request.user.id

    # lst_covers = list(FilterProducts.objects.filter(user_id=user_id).values_list('productItem', flat=True))

    # num_products = len(list_covers)


    form = request.POST
    print(form)

    keep_productitem = form.getlist('lst-productitem')
    print(keep_productitem)
    lst_phi = list(PhiMain1A.objects.using("phis_data").filter(productitemid__in=keep_productitem).values_list('phi_id', flat=True))
    # lst_phi = "'" + "','".join(lst_phi)+"'"
    
    qs1 = GeneralhealthcoverGeneralhealthservicesDentalgeneral.objects.using("phis_data").filter(productitemid__in=keep_productitem)

    data = list(qs1.values())
    df = pd.DataFrame(data)
    print(df.T)

    qs2 = GeneralhealthcoverBenefitlimitsBenefitlimitDentalgeneral.objects.using("phis_data").filter(productitemid__in=keep_productitem)

    data = list(qs2.values())
    df = pd.DataFrame(data)
    print(df.T)

    qs3 = GeneralhealthcoverBenefitlimitsBenefitlimitServicecountlimitDentalgeneral.objects.using("phis_data").filter(productitemid__in=keep_productitem)

    data = list(qs3.values())
    df = pd.DataFrame(data)
    print(df.T)
    qs4 = GeneralhealthcoverBenefitlimitsBenefitlimitServicescombinedDentalgeneral.objects.using("phis_data").filter(productitemid__in=keep_productitem)
    
    data = list(qs4.values())
    df = pd.DataFrame(data)
    print(df.T)

    phi_id = lst_phi[0]

    lst_main=[]
    lst_fund=[]

    lst_hosp1=[]
    lst_hosp2=[]
    lst_hosp3=[]

    lst_extr1=[]
    lst_extr2=[]
    lst_extr3=[]
    lst_extr4=[]
    lst_extr5=[]
    lst_extr6=[]
    lst_extr7=[]
    lst_extr8=[]
    lst_extr9=[]
    print(lst_phi)
    
    for phi_id in lst_phi:

        print(phi_id)

        query = f"SELECT top 5 * FROM PHI_Main_1A WHERE phi_ID = '{phi_id}'"
        dfMain = SQLConnect (query)
        fund_id = dfMain['FundItemID'].to_list()[0]
        var_state = dfMain['State'].to_list()[0]

        dfMain = dfMain[['Name','PremiumNoRebate','DateIssued','State', 'ProductStatus',]]
        dfMain['PremiumNoRebate'] = dfMain['PremiumNoRebate'].astype(float)
        dfMain['PremiumNoRebate2'] = dfMain['PremiumNoRebate']*12

        query = f"SELECT top 5 * FROM Funds_Main_1A WHERE FundItemID = '{fund_id}'"
        dfFund = SQLConnect (query)
        dfFund = dfFund[[ 'fund_ID', 'FundName', 'FundCode', 'FundDescription', 'Website', 'StatusDate', 'file_tag',  'Phone']]
        fund_name = dfFund['FundName'].to_list()[0]

        dfFund = dfFund.T.reset_index()
        dfFund.columns = ['Title', fund_name ]
        lst_fund.append(dfFund)

        dfMain = dfMain.T.reset_index()
        dfMain.columns = ['Title', fund_name ]
        lst_main.append(dfMain)


        ### HospitalCover Summary

        query = f"SELECT top 5 * FROM PHI_HospitalCover_9A WHERE phi_ID = '{phi_id}'"
        df1 = SQLConnect (query)
        if df1.shape[0] !=0:

            query = f"SELECT top 5 * FROM PHI_HospitalCover_9B WHERE phi_ID = '{phi_id}'"
            df2 = SQLConnect (query)
            query = f"SELECT top 5 * FROM PHI_HospitalCover_9C WHERE phi_ID = '{phi_id}'"
            df3 = SQLConnect (query)

            df =  pd.merge(df1, df2,  how='inner', on = 'phi_ID')
            df =  pd.merge(df, df3,  how='inner', on = 'phi_ID')

            df = df.sort_index(ascending=False)

            df = df.drop(columns=['phi_ID'])

            df = df.T.reset_index()
            df.columns = ['Title', fund_name ]
            lst_hosp1.append(df)
            # print(df['Title'].to_list())

            ### HospitalCover MedicalServices MedicalService

            query = f"SELECT top 5 * FROM PHI_HospitalCover_9E WHERE phi_ID = '{phi_id}'"
            df = SQLConnect (query)
            df[fund_name] = df['Cover'].astype(str)
            df = df[['Title',fund_name]].reset_index(drop=True)
            lst_hosp2.append(df)
            # print(df['Title'].to_list())

            ### HospitalCover WaitingPeriods WaitingPeriod

            query = f"SELECT top 5 * FROM PHI_HospitalCover_9G WHERE phi_ID = '{phi_id}'"
            df = SQLConnect (query)
            df[fund_name] = df['$'].astype(str)+' '+df['Unit'].astype(str)
            df = df[['Title',fund_name]]
            lst_hosp3.append(df)
            # print(df['Title'].to_list())

        else:
            data = [['HospitalPercent',None], ['LimitHospitalDays',None], ['AccommodationText',None], ['BasedOnID',None], 
                    ['HospitalTier',None], ['TravelOrAccommodationBenefits',None], ['OtherProductFeatures',None], 
                    ['Accommodation',None], ['AccidentCover',None], ['Available',None], ['AvailableForTransferee',None],
                    ['UseFund',None], ['KnownGapCover',None]]
            df = pd.DataFrame(data = data, columns=['Title',fund_name])
            lst_hosp1.append(df)
            data = [['AssistedReproductive',None],  ['BackNeckSpine',None],  ['Blood',None],  ['BoneJointMuscle',None],  ['BrainNervousSystem',None]]
            df = pd.DataFrame(data = data, columns=['Title',fund_name])
            lst_hosp2.append(df)
            data = [['SubAcute',None],  ['PreExisting',None],  ['Other',None]]
            df = pd.DataFrame(data = data, columns=['Title',fund_name])
            lst_hosp3.append(df)

        # ### GeneralHealthCover

        query = f"SELECT top 5 * FROM PHI_GeneralHealthCover_10A WHERE phi_ID = '{phi_id}'"
        print(query)
        df = SQLConnect (query)

        if df.shape[0] != 0:

            df = df.drop(columns=['phi_ID'])
            df = df.T.reset_index()
            df.columns = ['Title',fund_name]
            lst_extr1.append(df)
            # print(df['Title'].to_list())

            ###  ProductPreferredProviderServices

            query = f"SELECT top 5 * FROM PHI_GeneralHealthCover_10D WHERE phi_ID = '{phi_id}' AND  State in ('ALL','{var_state}') AND Covered = 'Covered' "
            df = SQLConnect (query)
            lst_10D_id = df['PHI_GeneralHealthCover_10D_ID'].to_list()
            lst_10D_id = "'" + "','".join(lst_10D_id)+"'"

            query = f"SELECT top 5 * FROM PHI_GeneralHealthCover_10F WHERE PHI_GeneralHealthCover_10D_ID in ({lst_10D_id})"
            df = SQLConnect (query)

            try:
                var = '('+ var_state + ') ' + ' & '.join(set(df['0'].to_list()))
            except:
                var = 'NoApply'

            df = pd.DataFrame(columns=['Title',fund_name], data=[['PreferredProviderServices', var]])
            lst_extr2.append(df)
            # print(df['Title'].to_list())

            ###  GeneralHealthServices

            query = f"SELECT top 5 * FROM PHI_GeneralHealthCover_10G WHERE phi_ID = '{phi_id}'"
            df = SQLConnect (query)
            df = df.drop(columns=['phi_ID'])
            df = df.T.reset_index()
            df.columns = ['Title',fund_name]
            lst_extr3.append(df)
            # print(df['Title'].to_list())

            ###  GeneralHealthService

            # query = f"""SELECT A.Title, A.HasSpecialFeatures, A.Covered, CONCAT(CONCAT(B.[$],' '), B.Unit) AS WaitingPeriod, C.State, D.Type, D.Item, D.[$]
            # FROM PHI_GeneralHealthCover_10H AS A
            # INNER JOIN PHI_GeneralHealthCover_10I AS B
            #     ON A.PHI_GeneralHealthCover_10H_ID = B.PHI_GeneralHealthCover_10H_ID
            # INNER JOIN PHI_GeneralHealthCover_10J AS C
            #     ON A.PHI_GeneralHealthCover_10H_ID = C.PHI_GeneralHealthCover_10H_ID
            # INNER JOIN PHI_GeneralHealthCover_10K AS D
            #     ON C.PHI_GeneralHealthCover_10J_ID = D.PHI_GeneralHealthCover_10J_ID

            # WHERE A.phi_ID = '{phi_id}' AND C.State IN ('ALL','{var_state}')"""

            # df = SQLConnect (query)
            # df = df[['Title', 'HasSpecialFeatures', 'Covered', 'Unit', '$', 'State','Type', 'Item', '$']]
            # print(df)

            # lst = ['Acupuncture',
            # 'AntenatalPostnatal',
            # 'Audiology',
            # 'ChineseHerbalMedicine',
            # 'Chiropractic',
            # 'DentalGeneral',
            # 'DentalMajor',
            # 'Dietetics',
            # 'Endodontic',
            # 'ExercisePhysiology',
            # 'GlucoseMonitor',
            # 'HealthManagement',
            # 'HearingAids',
            # 'HomeNursing',
            # 'NonPBS',
            # 'OccupationalTherapy',
            # 'Optical',
            # 'Orthodontic',
            # 'Orthoptics',
            # 'Orthotics',
            # 'Osteopathy',
            # 'Physiotherapy',
            # 'Podiatry',
            # 'Psychology',
            # 'RemedialMassage',
            # 'SpeechTherapy',
            # 'Vaccinations']

            # for service in lst:


            query = f"SELECT * FROM PHI_GeneralHealthCover_10H WHERE phi_ID = '{phi_id}'"
            df1 = SQLConnect (query)
            lst_10H_id = df1['PHI_GeneralHealthCover_10H_ID'].to_list()
            lst_10H_id = "'"+"','".join(lst_10H_id)+"'"


            df1['Covered'] = np.where(df1['Covered'],'Covered','NotCovered')
            df1['HasSpecialFeatures'] = np.where(df1['HasSpecialFeatures'],'HasSpecialFeature',None)


            query = f"SELECT top 5 * FROM PHI_GeneralHealthCover_10I WHERE PHI_GeneralHealthCover_10H_ID IN ({lst_10H_id}) "
            df2 = SQLConnect (query)

            df2['WaitingPeriod'] = df2['$'].astype(str)+' '+df2['Unit'].astype(str)
            df2 = df2.drop(columns=['$','Unit'])

            # print(df2.head())
            # print(df2.dtypes)

            query = f"SELECT top 5 * FROM PHI_GeneralHealthCover_10J WHERE PHI_GeneralHealthCover_10H_ID IN ({lst_10H_id}) "
            df3 = SQLConnect (query)
            lst_10J_id = df3['PHI_GeneralHealthCover_10J_ID'].to_list()
            lst_10J_id = "'"+"','".join(lst_10J_id)+"'"

            query = f"SELECT top 5 * FROM PHI_GeneralHealthCover_10K WHERE PHI_GeneralHealthCover_10J_ID IN ({lst_10J_id}) "
            df4 = SQLConnect (query)
            df4.loc[:,'Type'] = np.select([(df4['Type']=='Dollars'),  (df4['Type']=='Percent')], ['$','%'], df4['Type'])
            df4[fund_name] = df4['$'].astype(str)+ ' ' + df4['Type'] 
            df4 = df4[['Item',fund_name,'PHI_GeneralHealthCover_10J_ID']]

            df =  pd.merge(df1, df2,  how='inner', on = 'PHI_GeneralHealthCover_10H_ID')
            df = df[['Title', 'Covered', 'HasSpecialFeatures', 'WaitingPeriod', 'PHI_GeneralHealthCover_10H_ID']]

            # print(df.head())

            di = {}
            for index in df.index:
                dftemp = pd.DataFrame(df.iloc[index]).reset_index()
                dftemp.columns = ['Item',fund_name]
                title = df['Title'][index]
                link = df['PHI_GeneralHealthCover_10H_ID'][index]
                lst_link = df3[df3['PHI_GeneralHealthCover_10H_ID']==link]['PHI_GeneralHealthCover_10J_ID'].to_list()
                lst_state = df3[df3['PHI_GeneralHealthCover_10H_ID']==link]['State'].to_list()

                if len(lst_link) >= 1:
                    link2 = lst_link[0]
                    dftemp2 = pd.DataFrame([['state',lst_state[0]]],columns=['Item',fund_name])
                    dftemp3 = df4[df4['PHI_GeneralHealthCover_10J_ID']==link2]
                    dftemp3 = dftemp3.drop(columns=['PHI_GeneralHealthCover_10J_ID'])
                    dftemp = pd.concat([dftemp, dftemp2, dftemp3], ignore_index=True)

                di[title] = dftemp
            
            query = f"SELECT * FROM PHI_GeneralHealthCover_10M WHERE phi_ID = '{phi_id}'"
            df1 = SQLConnect (query)
            # df1 = dict_phis['PHI_GeneralHealthCover_10M']
            # df1 = df1[df1['phi_ID'].isin(lst_id)]
            lst_10M_id = df1['PHI_GeneralHealthCover_10M_ID'].to_list()
            lst_10M_id = "'"+"','".join(lst_10M_id)+"'"

            query = f"SELECT * FROM PHI_GeneralHealthCover_10M WHERE PHI_GeneralHealthCover_10M_ID IN ({lst_10M_id}) "
            df2 = SQLConnect (query)
            # df2 = dict_phis['PHI_GeneralHealthCover_10N']
            # df2 = df2[df2['PHI_GeneralHealthCover_10M_ID'].isin(lst_10M_id)]

            df =  pd.merge(df1, df2,  how='inner', on = 'PHI_GeneralHealthCover_10M_ID')
            df = df[['PHI_GeneralHealthCover_10M_ID','Title','FreeTextLimit','LimitPerPolicy','NoBenefitLimits','LimitPerPerson','LifetimeLimit','LimitPerService','AnnualLimit','IncludesOtherUnlisted']]

            query = f"SELECT * FROM PHI_GeneralHealthCover_10O WHERE PHI_GeneralHealthCover_10M_ID IN ({lst_10M_id}) "
            df3 = SQLConnect (query)
            # df3 = dict_phis['PHI_GeneralHealthCover_10O']
            # df3 = df3[df3['PHI_GeneralHealthCover_10M_ID'].isin(lst_10M_id)]

            di = {}
            for index in df.index:

                title = df['Title'][index]
                link = df['PHI_GeneralHealthCover_10M_ID'][index]
                
                dfTemp2 = df3[df3['PHI_GeneralHealthCover_10M_ID']==link].reset_index(drop=True)
                dfTemp2 = dfTemp2.drop(columns=['PHI_GeneralHealthCover_10O_ID','PHI_GeneralHealthCover_10M_ID'])

                lst = []
                for index2 in dfTemp2.index:
                    x = tuple(zip(dfTemp2.iloc[index2].index, dfTemp2.iloc[index2]))
                    lst.append(x)

                dftemp = pd.DataFrame(df.iloc[index][2:]).reset_index()
                dftemp.columns = ['Item',fund_name]
                
                di[title] = [dftemp, lst]
                
            di.keys()

            # lst_extr4.append(di['DentalGeneral'])
            # lst_extr5.append(di['DentalMajor'])
            # lst_extr6.append(di['Orthodontic'])
            # lst_extr7.append(di['Optical'])
            # lst_extr8.append(di['NonPBS'])
            # lst_extr9.append(di['Physiotherapy'])

        else:
        
            data = [['OtherProductFeatures',None], ['SpecialFeatures',None],['BasedOnID',None]]
            df = pd.DataFrame(data = data, columns=['Title',fund_name])
            lst_extr1.append(df)
            data = [['PreferredProviderServices',None]]
            df = pd.DataFrame(data = data, columns=['Title',fund_name])
            lst_extr2.append(df)
            data = [['AllStatesHaveSameBenefits',None],  ['OptionalServicesProduct',None],  ['OtherServices',None],  ['MaxServicesCovered',None]]
            df = pd.DataFrame(data = data, columns=['Title',fund_name])
            lst_extr3.append(df)


        # print(di.keys())



    dfMain =  pd.merge(lst_main[0], lst_main[1],  how='outer', on = 'Title')
    dfFund =  pd.merge(lst_fund[0], lst_fund[1],  how='outer', on = 'Title')

    dfHosp1 =  pd.merge(lst_hosp1[0], lst_hosp1[1],  how='outer', on = 'Title')
    dfHosp2 =  pd.merge(lst_hosp2[0], lst_hosp2[1],  how='outer', on = 'Title')
    dfHosp3 =  pd.merge(lst_hosp3[0], lst_hosp3[1],  how='outer', on = 'Title')

    dfExtr1 =  pd.merge(lst_extr1[0], lst_extr1[1],  how='outer', on = 'Title')
    dfExtr2 =  pd.merge(lst_extr2[0], lst_extr2[1],  how='outer', on = 'Title')
    dfExtr3 =  pd.merge(lst_extr3[0], lst_extr3[1],  how='outer', on = 'Title')
    # dfExtr4 =  pd.merge(lst_extr4[0], lst_extr4[1],  how='outer', on = 'Title')
    # dfExtr5 =  pd.merge(lst_extr5[0], lst_extr5[1],  how='outer', on = 'Title')
    # dfExtr6 =  pd.merge(lst_extr6[0], lst_extr6[1],  how='outer', on = 'Title')
    # dfExtr7 =  pd.merge(lst_extr7[0], lst_extr7[1],  how='outer', on = 'Title')
    # dfExtr8 =  pd.merge(lst_extr8[0], lst_extr8[1],  how='outer', on = 'Title')
    # dfExtr9 =  pd.merge(lst_extr9[0], lst_extr9[1],  how='outer', on = 'Title')



    dfMain = dfMain.to_html(classes='dataframe table table-striped table-bordered')

    dfHosp1 = dfHosp1.to_html(classes='dataframe table table-striped table-bordered')
    dfHosp2 = dfHosp2.to_html(classes='dataframe table table-striped table-bordered')
    dfHosp3 = dfHosp3.to_html(classes='dataframe table table-striped table-bordered')

    dfExtr1 = dfExtr1.to_html(classes='dataframe table table-striped table-bordered')
    dfExtr2 = dfExtr2.to_html(classes='dataframe table table-striped table-bordered')
    dfExtr3 = dfExtr3.to_html(classes='dataframe table table-striped table-bordered')
    
    # dfExtr4 = dfExtr4.to_html(classes='dataframe table table-striped table-bordered')
    # dfExtr5 = dfExtr5.to_html(classes='dataframe table table-striped table-bordered')
    # dfExtr6 = dfExtr6.to_html(classes='dataframe table table-striped table-bordered')
    # dfExtr7 = dfExtr7.to_html(classes='dataframe table table-striped table-bordered')
    # dfExtr8 = dfExtr8.to_html(classes='dataframe table table-striped table-bordered')
    # dfExtr9 = dfExtr9.to_html(classes='dataframe table table-striped table-bordered')

    context = {'dfMain': dfMain, 
               
               'dfHosp1': dfHosp1, 
               'dfHosp2': dfHosp2, 
               'dfHosp3': dfHosp3, 

               'dfExtr1': dfExtr1, 
               'dfExtr2': dfExtr2, 
               'dfExtr3': dfExtr3,

            #    'dfExtr4': dfExtr4, 
            #     'dfExtr5': dfExtr5, 
            #    'dfExtr6': dfExtr6, 
            #    'dfExtr7': dfExtr7, 
            #    'dfExtr8': dfExtr8, 
            #    'dfExtr9': dfExtr9 
               }


    return render(request, 'phis/components/report.html', context)



@login_required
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



