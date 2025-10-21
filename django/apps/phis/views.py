from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.db.models import Q
from django.db.models import Count, When, Case
from django.core.serializers import serialize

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

list_providerservices_title = ['Dental','Optical']
list_generalhealthservices_title = ['Acupuncture','AntenatalPostnatal','Audiology','ChineseHerbalMedicine','Chiropractic','DentalGeneral','DentalMajor','Dietetics','Endodontic',
'ExercisePhysiology','GlucoseMonitor','HealthManagement','HearingAids','HomeNursing','NonPBS','OccupationalTherapy','Optical','Orthodontic','Orthoptics','Orthotics',
'Osteopathy','Physiotherapy','Podiatry','Psychology','RemedialMassage','SpeechTherapy','Vaccinations']

lst_Covertypes = list(list_Scale.keys())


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

    if max(page_range) - min(page_range) > 4:
        if page_number - 2 <= 0:
            min_page  = 1 
            max_page = 5
       
        elif page_number + 2 > max(page_range) :
            min_page  = max(page_range) - 4 
            max_page = max(page_range)
        else:
            min_page  = page_number - 2 
            max_page = page_number + 2

        page_range = range(min_page,max_page+1)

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


#### Create Queries and tables to display in section 2 and 4

def GenerateRawQuery(filters, ProductType):

    list_filters = []

    var = f" ProductType ='{ProductType}'  \n "
    list_filters.append(var)

    if filters.is_open:
        var = " ProductStatus = 'Open' \n "
        list_filters.append(var)

    if filters.non_corporate:
        var = " IsCorporate = 0 \n "
        list_filters.append(var)

    di_coverType = {"Single": " Single = 1 \n ",  
                "Couple": " Couple = 1 \n ", 
                "Family": " Family = 1 \n ",
                "SingleParentFamily": " SingleParentFamily = 1 \n ", 
                "ChildrenOnly": " ChildrenOnly = 1 \n ", 
                "ExtendedFamily": " ExtendedFamily = 1 \n ",
                "SingleAnyDependants": " SingleAnyDependants = 1 \n ", 
                "CoupleAnyDependants": " CoupleAnyDependants = 1 \n "}
    
    if filters.coverType != 'All' :
        var = di_coverType[filters.coverType]
        list_filters.append(var)
    
    var = f" State ='{filters.coverState.upper()}'  \n "
    list_filters.append(var)


    #####

    list_groupcode = json.loads(filters.list_groupcode)
    if len(list_groupcode) > 0 :
        lst_string =  "', '".join(list_groupcode)
        lst_string = "'"+lst_string+"'"
        var = f" ProductGroupCode in ({lst_string}) \n "
        list_filters.append(var)

    #####

    list_whoiscovered = json.loads(filters.list_whoiscovered)
    if len(list_whoiscovered) > 0 :
        di_whoiscovered = {"Child": " Child = 1 ", 
                "Student": " Student = 1 ", 
                "NonStudent": " NonStudent = 1 ", 
                "ConditionalNonStudent": " ConditionalNonStudent = 1 ", 
                "Disability": " Disability = 1 ", 
                "NonClassified": " NonClassified = 1 ", }
        list_filters_whoiscover = []
        for whoiscover in list_whoiscovered:
            var_whoiscover  = di_whoiscovered[whoiscover]
            list_filters_whoiscover.append(var_whoiscover)
        filter = 'WHERE'+'AND'.join(list_filters_whoiscover)

        var = f" ProductItemID IN ( SELECT ProductItemID FROM B1_WhoIsCovered {filter} ) \n "
        list_filters.append(var)

    return list_filters

def GenerateRawQueryHospital(filters):

    list_filters = []

    list_hospitaltier = json.loads(filters.list_hospitaltier)
    if len(list_hospitaltier) > 0:
        lst_string =  "', '".join(list_hospitaltier)
        lst_string = "'"+lst_string+"'"
        var = f" ProductItemID IN ( SELECT ProductItemID FROM F1_HospitalCover WHERE HospitalTier in ( {lst_string} ) ) \n "
        list_filters.append(var)

    list_medicalservices = json.loads(filters.list_medicalservices)
    # print(f'number of medical services: {str(list_medicalservices)}')
    if len(list_medicalservices) > 0 :
        di_medicalservices = {"AssistedReproductive": " AssistedReproductive = 'Covered' ", 
                              "PainManagementWithDevice": " PainManagementWithDevice = 'Covered' ", 
                              "JointReconstructions": " JointReconstructions = 'Covered' ", 
                              "JointReplacements": " JointReplacements = 'Covered' ", 
                              "KidneyBladder": " KidneyBladder = 'Covered' ", 
                              "LungChest": " LungChest = 'Covered' ", 
                              "MaleReproductive": " MaleReproductive = 'Covered' ", 
                              "MiscarriageTerminationOfPregnancy": " MiscarriageTerminationOfPregnancy = 'Covered' ", 
                              "PainManagement": " PainManagement = 'Covered' ", 
                              "PalliativeCare": " PalliativeCare = 'Covered' ", 
                              "BackNeckSpine": " BackNeckSpine = 'Covered' ", 
                              "PlasticReconstructiveSurgery": " PlasticReconstructiveSurgery = 'Covered' ", 
                              "PodiatricSurgery": " PodiatricSurgery = 'Covered' ", 
                              "PregnancyBirth": " PregnancyBirth = 'Covered' ", 
                              "Rehabilitation": " Rehabilitation = 'Covered' ", 
                              "Skin": " Skin = 'Covered' ", 
                              "SleepStudies": " SleepStudies = 'Covered' ", 
                              "TonsilsAdenoidsGrommets": " TonsilsAdenoidsGrommets = 'Covered' ", 
                              "InsulinPumps": " InsulinPumps = 'Covered' ", 
                              "ImplantationHearingDevices": " ImplantationHearingDevices = 'Covered' ", 
                              "HospitalPsychiatric": " HospitalPsychiatric =  'Covered' ", 
                              "HerniaAppendix": " HerniaAppendix =  'Covered' ", 
                              "Blood": " Blood = 'Covered' ", 
                              "BoneJointMuscle": " BoneJointMuscle = 'Covered' ", 
                              "BrainNervousSystem": " BrainNervousSystem = 'Covered' ", 
                              "BreastSurgery": " BreastSurgery = 'Covered' ", 
                              "Cataracts": " Cataracts = 'Covered' ", 
                              "ChemotherapyRadiotherapyImmunotherapy": " ChemotherapyRadiotherapyImmunotherapy = 'Covered' ", 
                              "DentalSurgery": " DentalSurgery = 'Covered' ", 
                              "Diabetes": " Diabetes = 'Covered' ", 
                              "Dialysis": " Dialysis = 'Covered' ", 
                              "DigestiveSystem": " DigestiveSystem = 'Covered' ", 
                              "EarNoseThroat": " EarNoseThroat = 'Covered' ", 
                              "Eye": " Eye = 'Covered' ", 
                              "GastrointestinalEndoscopy": " GastrointestinalEndoscopy = 'Covered' ", 
                              "Gynaecology": " Gynaecology = 'Covered' ", 
                              "HeartVascular": " HeartVascular = 'Covered' ", 
                              "WeightLossSurgery": " WeightLossSurgery = 'Covered' " }

        list_filters_medicalservices= []
        for medicalservice in list_medicalservices:
            var_medicalservice  = di_medicalservices[medicalservice]
            list_filters_medicalservices.append(var_medicalservice)
        filter = 'WHERE'+'AND'.join(list_filters_medicalservices)

        var = f" ProductItemID IN ( SELECT ProductItemID FROM F2_MedicalServices {filter} ) \n "
        list_filters.append(var)


    return list_filters

def GenerateRawQueryGeneral(filters):

    list_filters = []
    
    list_providerservices = json.loads(filters.list_providerservices)
    if len(list_providerservices) > 0 :
        
        list_filters_providerservices = []
        var_providerservices = f" State ='{filters.coverState.upper()}' "
        list_filters_providerservices.append(var_providerservices)
        
        for providerservices in list_providerservices:
            if providerservices == 'Dental' :
                var_providerservices = f" Dental = 1  "
                list_filters_providerservices.append(var_providerservices)
            elif providerservices == 'Optical' :
                var_providerservices = f" Optical = 1  "
                list_filters_providerservices.append(var_providerservices)
        filter = 'WHERE'+'AND'.join(list_filters_providerservices)

        var = f" ProductItemID IN ( SELECT ProductItemID FROM G2_ProductPreferred {filter} ) \n "
        list_filters.append(var)

    list_generalhealthservices = json.loads(filters.list_generalhealthservices)
    if len(list_generalhealthservices) > 0 :
        list_filters_generalhealthservices = []
        for generalhealthservice in list_generalhealthservices:
            var = f" {generalhealthservice} = 1 "
            list_filters_generalhealthservices.append(var)
        filter = 'WHERE'+'AND'.join(list_filters_generalhealthservices)

        var = f" ProductItemID IN ( SELECT ProductItemID FROM PHI_SummaryGeneralService {filter} ) \n "
        list_filters.append(var)


    return list_filters
    

def CreateQueryHospital(filters):
    list_filters1 = GenerateRawQuery(filters, 'Hospital')
    list_filters2 = GenerateRawQueryHospital(filters)

    list_filters = list_filters1 + list_filters2

    filter = 'WHERE'+'AND'.join(list_filters)

    query ="SELECT * FROM PHI_Summary {} ".format(filter)

    return query

def CreateQueryGeneral(filters):
    list_filters1 = GenerateRawQuery(filters, 'GeneralHealth')
    list_filters2 = GenerateRawQueryGeneral(filters)

    list_filters = list_filters1 + list_filters2

    filter = 'WHERE'+'AND'.join(list_filters)

    query ="SELECT * FROM PHI_Summary {} ".format(filter)

    return query

def CreateQueryCombine(filters):
    list_filters1 = GenerateRawQuery(filters, 'Combined')
    list_filters2 = GenerateRawQueryHospital(filters)
    list_filters3 = GenerateRawQueryGeneral(filters)

    list_filters = list_filters1 + list_filters2 + list_filters3

    filter = 'WHERE'+'AND'.join(list_filters)

    query ="SELECT * FROM PHI_Summary {} ".format(filter)

    return query

def CreateQueryhead(lst_queries, productType, companyitemid):


    if productType == 'Combined' :

        query_temp = """
        SELECT FundItemID, COUNT(ProductItemID) AS 'Num_Products' 
        FROM (
                (
                    {}
                )
            UNION ALL
                (
                    {}
                )
            UNION ALL
                (
                    {}
                )
        ) AS A
        GROUP BY FundItemID
        """.format(lst_queries[0], lst_queries[1], lst_queries[2])
    
    else:
        query_temp = """
        SELECT FundItemID, COUNT(ProductItemID) AS 'Num_Products' 
        FROM (
        {}
        ) AS A
        GROUP BY FundItemID
        """.format(lst_queries[0])

    query_head = """
    SELECT A.*, B.Num_Products
    FROM Fund_Main_1A AS A
    INNER JOIN 
    (
        {}
    ) AS B
    ON A.FundItemID = B.FundItemID
    ORDER BY (CASE WHEN B.FundItemID = '{}' THEN 1 ELSE 2 END), Num_Products DESC
    """.format(query_temp, companyitemid)
    
    return query_head


def CreateTables2(filters, step):

    productType = filters.product
    num_rows = filters.num_rows

    # print(f'cover type ################### {productType}')
    
    if step == 2 :

        companyitemid = filters.company1
        page_hosp =  filters.page_hosp1
        page_extr =  filters.page_extr1
        page_comb =  filters.page_comb1

    elif step == 4:
        
        companyitemid = filters.company2
        page_hosp =  filters.page_hosp2
        page_extr =  filters.page_extr2
        page_comb =  filters.page_comb2
        

    if productType == 'Hospital':
        
        query_hospital = CreateQueryHospital(filters)

        query_head = CreateQueryhead([query_hospital], productType, companyitemid)

        query_hospital = query_hospital + f" AND FundItemID = '{companyitemid}' "

        grouped_qs = FundMain1A.objects.using("phis_data").raw(query_head)
        
        qs_hosp = PhiSummary.objects.using("phis_data").raw(query_hospital)
        page_obj, num_items, page_state, page_range = pagination(qs_hosp, page_hosp, num_rows)
        hosp_paginator = {'page_obj':page_obj, 'num_items':num_items, 'page_state':page_state, 'page_range':page_range}
        
        extr_paginator = {}

        comb_paginator = {}

        print(query_head)
        print(query_hospital)


    elif productType == 'GeneralHealth':
        
        query_general = CreateQueryGeneral(filters)

        query_head = CreateQueryhead([query_general], productType, companyitemid)

        query_general = query_general + f" AND FundItemID = '{companyitemid}' "

        grouped_qs = FundMain1A.objects.using("phis_data").raw(query_head)

        hosp_paginator = {}

        qs_extr = PhiSummary.objects.using("phis_data").raw(query_general)
        page_obj, num_items, page_state, page_range = pagination(qs_extr, page_extr, num_rows)
        extr_paginator = {'page_obj':page_obj, 'num_items':num_items, 'page_state':page_state, 'page_range':page_range}

        comb_paginator = {}

        print(query_head)
        print(query_general)        

    else:
        
        query_hospital = CreateQueryHospital(filters)
        query_general = CreateQueryGeneral(filters)
        query_combine = CreateQueryCombine(filters)

        query_head = CreateQueryhead([query_hospital, query_general, query_combine], productType, companyitemid)

        query_hospital = query_hospital + f" AND FundItemID = '{companyitemid}' "
        query_general = query_general + f" AND FundItemID = '{companyitemid}' "
        query_combine = query_combine + f" AND FundItemID = '{companyitemid}' "

        grouped_qs = FundMain1A.objects.using("phis_data").raw(query_head)
        
        qs_hosp = PhiSummary.objects.using("phis_data").raw(query_hospital)
        page_obj, num_items, page_state, page_range = pagination(qs_hosp, page_hosp, num_rows)
        hosp_paginator = {'page_obj':page_obj, 'num_items':num_items, 'page_state':page_state, 'page_range':page_range}
        
        qs_extr = PhiSummary.objects.using("phis_data").raw(query_general)
        page_obj, num_items, page_state, page_range = pagination(qs_extr, page_extr, num_rows)
        extr_paginator = {'page_obj':page_obj, 'num_items':num_items, 'page_state':page_state, 'page_range':page_range}

        qs_comb = PhiSummary.objects.using("phis_data").raw(query_combine)
        page_obj, num_items, page_state, page_range = pagination(qs_comb, page_comb, num_rows)
        comb_paginator = {'page_obj':page_obj, 'num_items':num_items, 'page_state':page_state, 'page_range':page_range}

        print(query_head)
        print(query_hospital)   
        print(query_general)   
        print(query_combine)   
    

    return grouped_qs, hosp_paginator, extr_paginator, comb_paginator

def CreateTables(filters, step):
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

    di_coverType = {"Single":qs.filter(single=True),  
                    "Couple":qs.filter(couple=True), 
                    "Family":qs.filter(family=True),
                    "SingleParentFamily":qs.filter(singleparentfamily=True), 
                    "ChildrenOnly":qs.filter(childrenonly=True), 
                    "ExtendedFamily":qs.filter(extendedfamily=True),
                    "SingleAnyDependants":qs.filter(singleanydependants=True), 
                    "CoupleAnyDependants":qs.filter(coupleanydependants=True)}

    if filters.coverType != 'All' :
        qs = di_coverType[filters.coverType]

    # if step != 2:

    #     list_groupcode = json.loads(filters.list_groupcode)
    #     if len(list_groupcode) > 0 :
    #         qs = qs.filter(productgroupcode__in=list_groupcode)

    #     list_whoiscovered = json.loads(filters.list_whoiscovered)
    #     if len(list_whoiscovered) > 0 :
    #         lst_products = list(set(qs_temp.values_list('productitemid', flat=True)))
    #         qs_temp = B1Whoiscovered.objects.using("phis_data").filter(productitemid__in=lst_products)
    #         di_whoiscovered = {"child":qs_temp.filter(child=True),  
    #                 "student":qs_temp.filter(student=True), 
    #                 "nonstudent":qs_temp.filter(nonstudent=True),
    #                 "conditionalnonstudent":qs_temp.filter(conditionalnonstudent=True), 
    #                 "disability":qs_temp.filter(disability=True), 
    #                 "nonclassified":qs_temp.filter(nonclassified=True)}
    #         for whoiscover in list_whoiscovered:
    #             qs_temp = di_whoiscovered[whoiscover]
    #         lst_products = list(set(qs_temp.values_list('productitemid', flat=True)))
    #         qs = qs.filter(productitemid__in=lst_products)
        
    #     list_hospitaltier = json.loads(filters.list_hospitaltier)
    #     if len(list_hospitaltier) > 0 :
    #         lst_products = list(set(F1Hospitalcover.objects.using("phis_data").filter(hospitaltier__in=list_hospitaltier).values_list('productitemid', flat=True)))
    #         qs = qs.filter(productitemid__in=lst_products)

    #     list_medicalservices = json.loads(filters.list_medicalservices)
    #     if len(list_medicalservices) > 0 :
    #         print(list_medicalservices)


    #     list_providerservices = json.loads(filters.list_providerservices)
    #     if len(list_providerservices) > 0 :
    #         print(list_providerservices)

    #         # qs_temp = F2Medicalservices.objects.using("phis_data").filter(productitemid__in=lst_products)
    #         # ['Acupuncture','AntenatalPostnatal','Audiology','ChineseHerbalMedicine','Chiropractic','DentalGeneral',
    #         #  'DentalMajor','Dietetics','Endodontic','ExercisePhysiology','GlucoseMonitor','HealthManagement','HearingAids',
    #         #  'HomeNursing','NonPBS','OccupationalTherapy','Optical','Orthodontic','Orthoptics','Orthotics',
    #         #  'Osteopathy','Physiotherapy','Podiatry','Psychology','RemedialMassage','SpeechTherapy','Vaccinations']
            
    #         # di_Medicalservices = {"Acupuncture":qs_temp.filter(Acupuncture=True),  
    #         #             "AntenatalPostnatal":qs_temp.filter(student=True), 
    #         #             "Audiology":qs_temp.filter(nonstudent=True),
    #         #             "ChineseHerbalMedicine":qs_temp.filter(conditionalnonstudent=True), 
    #         #             "Chiropractic":qs_temp.filter(disability=True), 
    #         #             "DentalGeneral":qs_temp.filter(nonclassified=True),
    #         #             "DentalMajor":qs_temp.filter(nonclassified=True),
    #         #             "Dietetics":qs_temp.filter(nonclassified=True),
    #         #             "Endodontic":qs_temp.filter(nonclassified=True),
    #         #             "ExercisePhysiology":qs_temp.filter(nonclassified=True),
    #         #             "GlucoseMonitor":qs_temp.filter(nonclassified=True),
    #         #             "HealthManagement":qs_temp.filter(nonclassified=True),
    #         #             "HearingAids":qs_temp.filter(nonclassified=True),
    #         #             "HomeNursing":qs_temp.filter(nonclassified=True),
    #         #             "NonPBS":qs_temp.filter(nonclassified=True),
    #         #             "OccupationalTherapy":qs_temp.filter(nonclassified=True),
    #         #             "Optical":qs_temp.filter(nonclassified=True),
    #         #             "Orthodontic":qs_temp.filter(nonclassified=True),
    #         #             "Orthoptics":qs_temp.filter(nonclassified=True),
    #         #             "Orthotics":qs_temp.filter(nonclassified=True),
    #         #             "Osteopathy":qs_temp.filter(nonclassified=True),
    #         #             "Physiotherapy":qs_temp.filter(nonclassified=True),
    #         #             "Podiatry":qs_temp.filter(nonclassified=True),
    #         #             "Psychology":qs_temp.filter(nonclassified=True),
    #         #             "RemedialMassage":qs_temp.filter(nonclassified=True),
    #         #             "SpeechTherapy":qs_temp.filter(nonclassified=True),
    #         #             "Vaccinations":qs_temp.filter(nonclassified=True)}
        
    #         # for service in list_medicalservices:
    #         #     qs_temp = qs_temp.filter(service='Covered')

    #     list_generalhealthservices = json.loads(filters.list_generalhealthservices)
    #     if len(list_generalhealthservices) > 0 :
    #         print(list_generalhealthservices)
    #         qs_temp = PhiSummarygeneralservice.objects.using("phis_data")

    #         di_GeneralService = {'DentalGeneral':qs_temp.filter(DentalGeneral=True),
    #                     'DentalMajor':qs_temp.filter(DentalMajor=True),
    #                     'Optical':qs_temp.filter(Optical=True),
    #                     'Physiotherapy':qs_temp.filter(Physiotherapy=True),
    #                     'Chiropractic':qs_temp.filter(Chiropractic=True),
    #                     'HealthManagement':qs_temp.filter(HealthManagement=True),
    #                     'Podiatry':qs_temp.filter(Podiatry=True),
    #                     'Acupuncture':qs_temp.filter(Acupuncture=True),
    #                     'HearingAids':qs_temp.filter(HearingAids=True),
    #                     'Psychology':qs_temp.filter(Psychology=True),
    #                     'Orthodontic':qs_temp.filter(Orthodontic=True),
    #                     'GlucoseMonitor':qs_temp.filter(GlucoseMonitor=True),
    #                     'Dietetics':qs_temp.filter(Dietetics=True),
    #                     'Orthotics':qs_temp.filter(Orthotics=True),
    #                     'AntenatalPostnatal':qs_temp.filter(AntenatalPostnatal=True),
    #                     'Orthoptics':qs_temp.filter(Orthoptics=True),
    #                     'SpeechTherapy':qs_temp.filter(SpeechTherapy=True),
    #                     'RemedialMassage':qs_temp.filter(RemedialMassage=True),
    #                     'Audiology':qs_temp.filter(Audiology=True),
    #                     'OccupationalTherapy':qs_temp.filter(OccupationalTherapy=True),
    #                     'Vaccinations':qs_temp.filter(Vaccinations=True),
    #                     'Endodontic':qs_temp.filter(Endodontic=True),
    #                     'ExercisePhysiology':qs_temp.filter(ExercisePhysiology=True),
    #                     'Osteopathy':qs_temp.filter(Osteopathy=True),
    #                     'ChineseHerbalMedicine':qs_temp.filter(ChineseHerbalMedicine=True),
    #                     'NonPBS':qs_temp.filter(NonPBS=True)}
            
    #         for GeneralService in list_generalhealthservices:
    #             qs_temp = di_GeneralService[GeneralService]
    #         lst_products = list(set(qs_temp.values_list('productitemid', flat=True)))
    #         qs = qs.filter(productitemid__in=lst_products)


    company_id =  filters.company1 if step == 2 else filters.company2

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

#### Save product that are select

def UpdateFilterProducts(user_id, lst_productitem):

    lst_productitem_save = set(FilterProducts.objects.filter(user_id=user_id).values_list('productItem', flat=True))

    qs = PhiSummary.objects.using("phis_data").filter(productitemid__in=lst_productitem ).values('productitemid','name','fundname','funditemid','premiumnorebate',)

    for var in qs:
        if var['productitemid'] not in lst_productitem_save:
            FilterProducts.objects.create(user_id=user_id, fundItem=var['funditemid'], fundName=var['fundname'], productItem=var['productitemid'], productName=var['name'], premiumNoRebate= var['premiumnorebate'])


#### 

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
                premiumNoRebate = e[4]
                lst_temp.append({'productItem':productItem,'productName':productName, 'premiumNoRebate':premiumNoRebate}) 
        data.append({'fundItem':fundItem,'fundName':fundName,'covers':lst_temp})
    
    return data


def CreateWhoiscovered(lst_products):

    list_Whoiscovered= []
    tuple_temp = B1Whoiscovered.objects.using("phis_data").filter(productitemid__in=lst_products)
    tuple_temp = tuple_temp.values_list('child','student','nonstudent','conditionalnonstudent','disability','nonclassified')

    vchild = True
    vstudent = True
    vnonstudent = True
    vconditionalnonstudent = True
    vdisability = True
    vnonclassified = True

    if len(tuple_temp) > 0:

        for var in tuple_temp:
            if (var[0] == 1) & (vchild):
                vchild = False
                list_Whoiscovered.append('Child')
            if (var[1] == 1) & (vstudent):
                vstudent = False
                list_Whoiscovered.append('Student')
            if (var[2] == 1) & (vnonstudent):
                vnonstudent = False
                list_Whoiscovered.append('NonStudent')
            if (var[3] == 1) & (vconditionalnonstudent):
                vconditionalnonstudent = False
                list_Whoiscovered.append('ConditionalNonStudent')
            if (var[4] == 1) & (vdisability):
                vdisability = False
                list_Whoiscovered.append('Disability')
            if (var[5] == 1) & (vnonclassified):
                vnonclassified = False
                list_Whoiscovered.append('NonClassified')


    return list_Whoiscovered 

def CreateMedicalServices(lst_products):
    
    list_medicalservices = []
    data = F2Medicalservices.objects.using("phis_data").filter(productitemid__in=lst_products).values()

    df = pd.DataFrame(data)

    df = df.T
    
    # print(df.columns)
    
    lst_temp = []
    for index in df.index:
        for col in df.columns:
            if df[col][index] =='Covered':
                lst_temp.append(index)

    lst_temp = list(set(lst_temp))

    if len(lst_temp)>0:

        list_medicalservices = [var for var in list_medicalServices_title if var.lower() in lst_temp]
    
    return list_medicalservices 

def CreateProviderServices(lst_products, state):

    list_providerservices = []
    tuple_providerservices = G2Productpreferred.objects.using("phis_data").filter(productitemid__in=lst_products, state=state).values_list('dental', 'optical')
    
    vdental = True
    voptical= True

    if len(tuple_providerservices) > 0:

        for var in tuple_providerservices:
            if (var[0] == 1) & (vdental):
                vdental = False
                list_providerservices.append('Dental')
            if (var[1] == 1) & (voptical):
                voptical = False
                list_providerservices.append('Optical')           

    return list_providerservices 

def CreateGeneralHealthServices(lst_products):
    
    list_generalhealthservices = []
    data = PhiSummarygeneralservice.objects.using("phis_data").filter(productitemid__in=lst_products).values()

    df = pd.DataFrame(data)

    df = df.T
    
    lst_temp = []
    for index in df.index:
        for col in df.columns:
            if df[col][index] ==1:
                lst_temp.append(index)

    lst_temp = list(set(lst_temp))

    if len(lst_temp)>0:

        list_generalhealthservices = [var for var in list_generalhealthservices_title if var.lower() in lst_temp]
    
    return list_generalhealthservices 


####

def PolizySummary(keep_productitem):
    qs = PhiSummary.objects.using("phis_data").filter(productitemid__in=keep_productitem)
    data = list(qs.values())
    df = pd.DataFrame(data)
    df['link'] = np.where(df['availableurl']=='Link Available', df['producturl'], df['website'])

    list_funds = df['fundname'].to_list()
    list_url = [{'availableurl':df['availableurl'][index], 'link':df['link'][index]} for index in df.index]

    df = df[['name','premiumnorebate','premiumhospitalcomponent','productgroupcode','productstatus']]
    df = df.T.reset_index()
    df.columns = [ 'Description' if str(col) == 'index' else 'Company_'+ str(col) for col in df.columns ]
    record = df.to_dict('records')
    return record, list_url, list_funds

def whoiscover(keep_productitem):
    qs = B1Whoiscovered.objects.using("phis_data").filter(productitemid__in=keep_productitem)
    data = list(qs.values())
    df = pd.DataFrame(data)
    cols = ['onlyoneperson','numberofadults','child','conditionalnonstudent','disability','nonclassified','nonstudent','student']
    try:
        df = df[cols]
    except:
        pass
    df = df.T.reset_index()
    df.columns = [ 'Description' if str(col) == 'index' else 'Company_'+ str(col) for col in df.columns ]
    record = df.to_dict('records')

    return record

def Covertype(keep_productitem):
    qs = B2Covertype.objects.using("phis_data").filter(productitemid__in=keep_productitem)
    data = list(qs.values())
    df = pd.DataFrame(data)
    # print(df.colums)
    # cols = ['onlyoneperson','numberofadults','child','conditionalnonstudent','disability','nonclassified','nonstudent','student']
    # try:
    #     df = df[cols]
    # except:
    #     pass
    df = df.T.reset_index()
    df.columns = [ 'Description' if str(col) == 'index' else 'Company_'+ str(col) for col in df.columns ]
    record = df.to_dict('records')

    return record

def Excesses(keep_productitem):
    qs = C1Excesses.objects.using("phis_data").filter(productitemid__in=keep_productitem)
    data = list(qs.values())
    df = pd.DataFrame(data)
    # print(df.colums)
    # cols = ['onlyoneperson','numberofadults','child','conditionalnonstudent','disability','nonclassified','nonstudent','student']
    # try:
    #     df = df[cols]
    # except:
    #     pass
    df = df.T.reset_index()
    df.columns = [ 'Description' if str(col) == 'index' else 'Company_'+ str(col) for col in df.columns ]
    record = df.to_dict('records')

    return record

def Copayments(keep_productitem):
    qs = D1Copayments.objects.using("phis_data").filter(productitemid__in=keep_productitem)
    data = list(qs.values())
    df = pd.DataFrame(data)
    # print(df.colums)
    # cols = ['onlyoneperson','numberofadults','child','conditionalnonstudent','disability','nonclassified','nonstudent','student']
    # try:
    #     df = df[cols]
    # except:
    #     pass
    df = df.T.reset_index()
    df.columns = [ 'Description' if str(col) == 'index' else 'Company_'+ str(col) for col in df.columns ]
    record = df.to_dict('records')

    return record

def Addons(keep_productitem):
    qs = E1Addons.objects.using("phis_data").filter(productitemid__in=keep_productitem)
    data = list(qs.values())
    df = pd.DataFrame(data)
    # print(df.colums)
    # cols = ['onlyoneperson','numberofadults','child','conditionalnonstudent','disability','nonclassified','nonstudent','student']
    # try:
    #     df = df[cols]
    # except:
    #     pass
    df = df.T.reset_index()
    df.columns = [ 'Description' if str(col) == 'index' else 'Company_'+ str(col) for col in df.columns ]
    record = df.to_dict('records')

    return record


####

def Hospitalcover(keep_productitem):
    qs = F1Hospitalcover.objects.using("phis_data").filter(productitemid__in=keep_productitem)
    data = list(qs.values())
    df = pd.DataFrame(data)

    list_productfeatures = [{'otherproductfeatures':df['otherproductfeatures'][index]} for index in df.index]

    cols = ['hospitaltier','limithospitaldays','traveloraccommodationbenefits','hospitalpercent','accommodation','accommodationtext', 
            'accidentcover','agebaseddiscount', 'agebaseddiscountfortransferee', 'knowngapcover']
    try:
        df = df[cols]
    except:
        pass
    df = df.T.reset_index()
    df.columns = [ 'Description' if str(col) == 'index' else 'Company_'+ str(col) for col in df.columns ]
    record = df.to_dict('records')

    return record, list_productfeatures

def Medicalservices(keep_productitem):
    qs = F2Medicalservices.objects.using("phis_data").filter(productitemid__in=keep_productitem)
    data = list(qs.values())
    df = pd.DataFrame(data)
    # print(df.columns)

    cols = ['assistedreproductive','painmanagementwithdevice','jointreconstructions', 'jointreplacements', 'kidneybladder','lungchest','malereproductive',
            'miscarriageterminationofpregnancy','painmanagement','palliativecare','backneckspine','plasticreconstructivesurgery','podiatricsurgery','pregnancybirth',
            'rehabilitation','skin','sleepstudies','tonsilsadenoidsgrommets','insulinpumps','implantationhearingdevices','hospitalpsychiatric','herniaappendix','blood',
            'bonejointmuscle','brainnervoussystem','breastsurgery','cataracts','chemotherapyradiotherapyimmunotherapy','dentalsurgery','diabetes','dialysis','digestivesystem',
            'earnosethroat','eye','gastrointestinalendoscopy','gynaecology','heartvascular','weightlosssurgery']
    
    try:
        df = df[cols]
    except:
        pass
    df = df.T.reset_index()
    df.columns = [ 'Description' if str(col) == 'index' else 'Company_'+ str(col) for col in df.columns ]
    record = df.to_dict('records')
    return record

def Waitingperiods(keep_productitem):
    qs = F3Waitingperiods.objects.using("phis_data").filter(productitemid__in=keep_productitem)
    data = list(qs.values())
    df = pd.DataFrame(data)
    # print(df.columns)
    
    cols = ['subacute', 'preexisting', 'other', 'pregnancybirth']
    
    try:
        df = df[cols]
    except:
        pass
    df = df.T.reset_index()
    df.columns = [ 'Description' if str(col) == 'index' else 'Company_'+ str(col) for col in df.columns ]
    record = df.to_dict('records')
    return record


#####

def Generalhealthcover(keep_productitem):
    qs = G1Generalhealthcover.objects.using("phis_data").filter(productitemid__in=keep_productitem)
    data = list(qs.values())
    df = pd.DataFrame(data)
    # print(df.columns)

    ['specialfeatures', 'otherproductfeatures','otherservices']
    
    cols = ['allstateshavesamebenefits','optionalservicesproduct','maxservicescovered','nolimitonpreventativedental','productpreferredproviderservices']
    
    try:
        df = df[cols]
    except:
        pass
    df = df.T.reset_index()
    df.columns = [ 'Description' if str(col) == 'index' else 'Company_'+ str(col) for col in df.columns ]
    Generalhealthcover_record = df.to_dict('records')

    return Generalhealthcover_record


def Productpreferred(keep_productitem):
    
    qs = G2Productpreferred.objects.using("phis_data").filter(productitemid__in=keep_productitem)
    data = list(qs.values())
    df = pd.DataFrame(data)
    # print(df.columns)

    [ 'freetext']
    
    cols = ['state','dental', 'optical']
    
    try:
        df = df[cols]
    except:
        pass
    df = df.T.reset_index()
    df.columns = [ 'Description' if str(col) == 'index' else 'Company_'+ str(col) for col in df.columns ]
    Productpreferred_record = df.to_dict('records')

    return Productpreferred_record


def GeneralService(keep_productitem):
    qs = PhiSummarygeneralservice.objects.using("phis_data").filter(productitemid__in=keep_productitem)
    data = list(qs.values())
    df = pd.DataFrame(data)
    
    cols = ['dentalgeneral', 'dentalmajor', 'optical', 'physiotherapy', 'chiropractic', 'healthmanagement', 'podiatry', 'acupuncture', 'hearingaids', 'psychology', 'orthodontic',
    'glucosemonitor', 'dietetics', 'homenursing', 'orthotics','antenatalpostnatal', 'orthoptics', 'speechtherapy', 'remedialmassage','audiology', 'occupationaltherapy', 
    'vaccinations', 'endodontic', 'exercisephysiology', 'osteopathy', 'chineseherbalmedicine', 'nonpbs']
    
    try:
        df = df[cols]
    except:
        pass
    df = df.T.reset_index()
    df.columns = [ 'Description' if str(col) == 'index' else 'Company_'+ str(col) for col in df.columns ]
    Generalservice_record = df.to_dict('records')

    return Generalservice_record

def DentalGeneralRecord(keep_productitem):

    lst_string =  "', '".join(keep_productitem)
    lst_string = "'"+lst_string+"'"

    query = """
    SELECT B.*,C.*,D.*,E.*
    FROM PHI_Summary AS A 
    LEFT JOIN G3_BenefitLimits_DentalGeneral AS B
    ON A.ProductItemID = B.ProductItemID
    LEFT JOIN G3_GeneralHealthServices_DentalGeneral AS C
    ON A.ProductItemID = C.ProductItemID
    LEFT JOIN G3_ServiceCountLimit_DentalGeneral AS D 
    ON A.ProductItemID = D.ProductItemID 
    LEFT JOIN G3_ServicesCombined_DentalGeneral AS E
    ON A.ProductItemID = E.ProductItemID 
    WHERE A.ProductItemID IN ({})
    """.format(lst_string)

    # qs = get_raw_query_results(query)


    qs = PhiSummary.objects.using("phis_data").raw(query)

    # print(qs[0].key)

    # # data = list(qs.values())

    data = [ {'Title': obj.Title, 
              'FreeTextLimit': obj.FreeTextLimit,
              'LifetimeLimit': obj.LifetimeLimit,
              'LimitPerPerson': obj.LimitPerPerson,
              'AnnualLimit': obj.AnnualLimit,
              'LimitPerPolicy': obj.LimitPerPolicy,
              'LimitPerService': obj.LimitPerService,

              'Title': obj.Title,
              'Covered': obj.Covered,
              'HasSpecialFeatures': obj.HasSpecialFeatures,
              'WaitingPeriod': obj.WaitingPeriod,
            #   'State': obj.State,
              'DentalGeneral012PeriodicExam': obj.DentalGeneral012PeriodicExam,
              'DentalGeneral114ScaleClean': obj.DentalGeneral114ScaleClean,
              'DentalGeneral121Fluoride': obj.DentalGeneral121Fluoride,
              'DentalGeneral322Extraction': obj.DentalGeneral322Extraction,

              'ServiceCountYears': obj.ServiceCountYears,
              'ServiceLimitType': obj.ServiceLimitType,
              'ServiceCount': obj.ServiceCount,

              'IncludesOtherUnlisted': obj.IncludesOtherUnlisted,
              'DentalGeneral': obj.DentalGeneral,
              'Endodontic': obj.Endodontic,
              'DentalMajor': obj.DentalMajor,
              'Orthodontic': obj.Orthodontic,
              'Physiotherapy': obj.Physiotherapy,
              'Chiropractic': obj.Chiropractic,
              'Osteopathy': obj.Osteopathy,
              'RemedialMassage': obj.RemedialMassage,
              'Acupuncture': obj.Acupuncture,
              'ChineseHerbalMedicine': obj.ChineseHerbalMedicine,
              'Psychology': obj.Psychology,
              'Dietetics': obj.Dietetics,
              'ExercisePhysiology': obj.ExercisePhysiology,
              'NonPBS': obj.NonPBS,
              'HealthManagement': obj.HealthManagement,
              'Vaccinations': obj.Vaccinations,
              'Podiatry': obj.Podiatry,
              'SpeechTherapy': obj.SpeechTherapy,
              'Orthotics': obj.Orthotics,
              'OccupationalTherapy': obj.OccupationalTherapy,
              'GlucoseMonitor': obj.GlucoseMonitor,
              'Optical': obj.Optical,
              'AntenatalPostnatal': obj.AntenatalPostnatal,
              'Orthoptics': obj.Orthoptics,
              'HearingAids': obj.HearingAids,} for obj in qs]
    
    df = pd.DataFrame(data)

    df = df.T.reset_index()
    df.columns = [ 'Description' if str(col) == 'index' else 'Company_'+ str(col) for col in df.columns ]
    record = df.to_dict('records')
    
    return record 

def DentalMajorRecord(keep_productitem):

    lst_string =  "', '".join(keep_productitem)
    lst_string = "'"+lst_string+"'"

    query = """
    SELECT B.*,C.*,D.*,E.*
    FROM PHI_Summary AS A 
    LEFT JOIN G4_BenefitLimits_DentalMajor AS B
    ON A.ProductItemID = B.ProductItemID
    LEFT JOIN G4_GeneralHealthServices_DentalMajor AS C
    ON A.ProductItemID = C.ProductItemID
    LEFT JOIN G4_ServiceCountLimit_DentalMajor AS D 
    ON A.ProductItemID = D.ProductItemID 
    LEFT JOIN G4_ServicesCombined_DentalMajor AS E
    ON A.ProductItemID = E.ProductItemID 
    WHERE A.ProductItemID IN ({})
    """.format(lst_string)

    qs = PhiSummary.objects.using("phis_data").raw(query)
    
    data = [ {'Title': obj.Title, 
              'FreeTextLimit': obj.FreeTextLimit,
              'LifetimeLimit': obj.LifetimeLimit,
            #   'LimitPerPerson': obj.LimitPerPerson,
            #   'AnnualLimit': obj.AnnualLimit,
            #   'LimitPerPolicy': obj.LimitPerPolicy,
            #   'LimitPerService': obj.LimitPerService,

            #   'Title': obj.Title,
            #   'Covered': obj.Covered,
            #   'HasSpecialFeatures': obj.HasSpecialFeatures,
            #   'WaitingPeriod': obj.WaitingPeriod,
            # #   'State': obj.State,
            #   'DentalGeneral012PeriodicExam': obj.DentalGeneral012PeriodicExam,
            #   'DentalGeneral114ScaleClean': obj.DentalGeneral114ScaleClean,
            #   'DentalGeneral121Fluoride': obj.DentalGeneral121Fluoride,
            #   'DentalGeneral322Extraction': obj.DentalGeneral322Extraction,

            #   'ServiceCountYears': obj.ServiceCountYears,
            #   'ServiceLimitType': obj.ServiceLimitType,
            #   'ServiceCount': obj.ServiceCount,

            #   'IncludesOtherUnlisted': obj.IncludesOtherUnlisted,
            #   'DentalGeneral': obj.DentalGeneral,
            #   'Endodontic': obj.Endodontic,
            #   'DentalMajor': obj.DentalMajor,
            #   'Orthodontic': obj.Orthodontic,
            #   'Physiotherapy': obj.Physiotherapy,
            #   'Chiropractic': obj.Chiropractic,
            #   'Osteopathy': obj.Osteopathy,
            #   'RemedialMassage': obj.RemedialMassage,
            #   'Acupuncture': obj.Acupuncture,
            #   'ChineseHerbalMedicine': obj.ChineseHerbalMedicine,
            #   'Psychology': obj.Psychology,
            #   'Dietetics': obj.Dietetics,
            #   'ExercisePhysiology': obj.ExercisePhysiology,
            #   'NonPBS': obj.NonPBS,
            #   'HealthManagement': obj.HealthManagement,
            #   'Vaccinations': obj.Vaccinations,
            #   'Podiatry': obj.Podiatry,
            #   'SpeechTherapy': obj.SpeechTherapy,
            #   'Orthotics': obj.Orthotics,
            #   'OccupationalTherapy': obj.OccupationalTherapy,
            #   'GlucoseMonitor': obj.GlucoseMonitor,
            #   'Optical': obj.Optical,
            #   'AntenatalPostnatal': obj.AntenatalPostnatal,
            #   'Orthoptics': obj.Orthoptics,
            #   'HearingAids': obj.HearingAids,
            } for obj in qs]
    
    df = pd.DataFrame(data)
    df = df.T.reset_index()
    df.columns = [ 'Description' if str(col) == 'index' else 'Company_'+ str(col) for col in df.columns ]
    record = df.to_dict('records')

    return record 

def OpticalRecord(keep_productitem):

    lst_string =  "', '".join(keep_productitem)
    lst_string = "'"+lst_string+"'"

    query = """
    SELECT B.*,C.*,D.*,E.*
    FROM PHI_Summary AS A 
    LEFT JOIN G5_BenefitLimits_Optical AS B
    ON A.ProductItemID = B.ProductItemID
    LEFT JOIN G5_GeneralHealthServices_Optical AS C
    ON A.ProductItemID = C.ProductItemID
    LEFT JOIN G5_ServiceCountLimit_Optical AS D 
    ON A.ProductItemID = D.ProductItemID 
    LEFT JOIN G5_ServicesCombined_Optical AS E
    ON A.ProductItemID = E.ProductItemID 
    WHERE A.ProductItemID IN ({})
    """.format(lst_string)

    qs = PhiSummary.objects.using("phis_data").raw(query)
    
    data = [ {'Title': obj.Title, 
              'FreeTextLimit': obj.FreeTextLimit,
              'LifetimeLimit': obj.LifetimeLimit,
            #   'LimitPerPerson': obj.LimitPerPerson,
            #   'AnnualLimit': obj.AnnualLimit,
            #   'LimitPerPolicy': obj.LimitPerPolicy,
            #   'LimitPerService': obj.LimitPerService,

            #   'Title': obj.Title,
            #   'Covered': obj.Covered,
            #   'HasSpecialFeatures': obj.HasSpecialFeatures,
            #   'WaitingPeriod': obj.WaitingPeriod,
            # #   'State': obj.State,
            #   'DentalGeneral012PeriodicExam': obj.DentalGeneral012PeriodicExam,
            #   'DentalGeneral114ScaleClean': obj.DentalGeneral114ScaleClean,
            #   'DentalGeneral121Fluoride': obj.DentalGeneral121Fluoride,
            #   'DentalGeneral322Extraction': obj.DentalGeneral322Extraction,

            #   'ServiceCountYears': obj.ServiceCountYears,
            #   'ServiceLimitType': obj.ServiceLimitType,
            #   'ServiceCount': obj.ServiceCount,

            #   'IncludesOtherUnlisted': obj.IncludesOtherUnlisted,
            #   'DentalGeneral': obj.DentalGeneral,
            #   'Endodontic': obj.Endodontic,
            #   'DentalMajor': obj.DentalMajor,
            #   'Orthodontic': obj.Orthodontic,
            #   'Physiotherapy': obj.Physiotherapy,
            #   'Chiropractic': obj.Chiropractic,
            #   'Osteopathy': obj.Osteopathy,
            #   'RemedialMassage': obj.RemedialMassage,
            #   'Acupuncture': obj.Acupuncture,
            #   'ChineseHerbalMedicine': obj.ChineseHerbalMedicine,
            #   'Psychology': obj.Psychology,
            #   'Dietetics': obj.Dietetics,
            #   'ExercisePhysiology': obj.ExercisePhysiology,
            #   'NonPBS': obj.NonPBS,
            #   'HealthManagement': obj.HealthManagement,
            #   'Vaccinations': obj.Vaccinations,
            #   'Podiatry': obj.Podiatry,
            #   'SpeechTherapy': obj.SpeechTherapy,
            #   'Orthotics': obj.Orthotics,
            #   'OccupationalTherapy': obj.OccupationalTherapy,
            #   'GlucoseMonitor': obj.GlucoseMonitor,
            #   'Optical': obj.Optical,
            #   'AntenatalPostnatal': obj.AntenatalPostnatal,
            #   'Orthoptics': obj.Orthoptics,
            #   'HearingAids': obj.HearingAids,
            } for obj in qs]
    
    df = pd.DataFrame(data)
    df = df.T.reset_index()
    df.columns = [ 'Description' if str(col) == 'index' else 'Company_'+ str(col) for col in df.columns ]
    record = df.to_dict('records')

    return record 


#####

def AmbulanceWaitingperiod(keep_productitem):
    qs = H1AmbulanceWaitingperiod.objects.using("phis_data").filter(productitemid__in=keep_productitem)
    data = list(qs.values())
    df = pd.DataFrame(data)
    # print(df.columns)
    cols = ['calloutfees', 'cover', 'waitingperiodemergency','waitingperiodnonemergency', 'waitingperiodpreexisting']
    try:
        df = df[cols]
    except:
        pass
    df = df.T.reset_index()
    df.columns = [ 'Description' if str(col) == 'index' else 'Company_'+ str(col) for col in df.columns ]
    record = df.to_dict('records')

    return record


def Ambulanceservicelimit(keep_productitem):
    qs = H2AmbulanceAmbulanceservicelimitemergency.objects.using("phis_data").filter(productitemid__in=keep_productitem)
    data = list(qs.values())
    df = pd.DataFrame(data)

    # print(df.columns)
    cols = ['limitperperson', 'limitperpolicy','servicecountlimit']
    try:
        df = df[cols]
    except:
        pass
    df = df.T.reset_index()
    df.columns = [ 'Description' if str(col) == 'index' else 'Company_'+ str(col) for col in df.columns ]
    record = df.to_dict('records')

    return record


def AmbulanceAmbulanceservicelimitnon(keep_productitem):
    qs = H3AmbulanceAmbulanceservicelimitnonemergency.objects.using("phis_data").filter(productitemid__in=keep_productitem)
    data = list(qs.values())
    df = pd.DataFrame(data)

    # print(df.columns)
    cols = ['limitperperson', 'limitperpolicy','servicecountlimit']
    try:
        df = df[cols]
    except:
        pass
    df = df.T.reset_index()
    df.columns = [ 'Description' if str(col) == 'index' else 'Company_'+ str(col) for col in df.columns ]
    record = df.to_dict('records')

    return record


def AmbulanceAmbulanceother(keep_productitem):
    qs = H4AmbulanceAmbulanceotherproviderbenefit.objects.using("phis_data").filter(productitemid__in=keep_productitem)
    data = list(qs.values())
    df = pd.DataFrame(data)

    # print(df.columns)
    cols = ['all', 'nsw', 'vic', 'qld', 'tas', 'nt', 'sa', 'wa']
    try:
        df = df[cols]
    except:
        pass
    df = df.T.reset_index()
    df.columns = [ 'Description' if str(col) == 'index' else 'Company_'+ str(col) for col in df.columns ]
    record = df.to_dict('records')

    return record



def CreateContextReport(filters, keep_productitem):

    productType = filters.product
    print(productType)

    main_record, list_url, list_funds = PolizySummary(keep_productitem)
    whoiscover_record = whoiscover(keep_productitem)
    Covertype_record = Covertype(keep_productitem)
    Excesses_record = Excesses(keep_productitem)
    Copayments_record = Copayments(keep_productitem)
    Addons_record = Addons(keep_productitem)

    ### hospital

    if productType != 'GeneralHealth':
        
        Hospitalcover_record, list_productfeatures = Hospitalcover(keep_productitem)
        Medicalservices_record = Medicalservices(keep_productitem)
        Waitingperiods_record = Waitingperiods(keep_productitem)

    else:

        list_productfeatures = []
        Hospitalcover_record = []
        Medicalservices_record = []
        Waitingperiods_record = []

    ### general

    if productType != 'Hospital':

        Generalhealthcover_record = Generalhealthcover(keep_productitem)
        Productpreferred_record = Productpreferred(keep_productitem)
        Generalservice_record = GeneralService(keep_productitem)
        DentalGeneral_record = DentalGeneralRecord(keep_productitem)
        DentalMajor_record = DentalMajorRecord(keep_productitem)
        Optical_record = OpticalRecord(keep_productitem)

    else:

        Generalhealthcover_record = []
        Productpreferred_record = []
        Generalservice_record = []
        DentalGeneral_record = []
        DentalMajor_record = []
        Optical_record= []


    ### Ambulance

    AmbulanceWaitingperiod_record = AmbulanceWaitingperiod(keep_productitem)
    Ambulanceservicelimit_record = Ambulanceservicelimit(keep_productitem)
    AmbulanceAmbulanceservicelimitnon_record = AmbulanceAmbulanceservicelimitnon(keep_productitem)
    AmbulanceAmbulanceother_record = AmbulanceAmbulanceother(keep_productitem)


    context = {

            'filters':filters,

            'list_funds':list_funds,
            'main_record': main_record, 
            'list_url':list_url,

            'whoiscover_record':whoiscover_record,
            'Covertype_record':Covertype_record,
            'Excesses_record':Excesses_record,
            'Copayments_record':Copayments_record,
            'Addons_record':Addons_record,

            'Hospitalcover_record':Hospitalcover_record,
            'list_productfeatures':list_productfeatures,
            'Medicalservices_record':Medicalservices_record,
            'Waitingperiods_record':Waitingperiods_record,
            
            'Generalhealthcover_record':Generalhealthcover_record,
            'Productpreferred_record':Productpreferred_record,

            'Generalservice_record':Generalservice_record,
            'DentalGeneral_record':DentalGeneral_record,
            'DentalMajor_record':DentalMajor_record,
            'Optical_record':Optical_record,


            'AmbulanceWaitingperiod_record':AmbulanceWaitingperiod_record,
            'Ambulanceservicelimit_record':Ambulanceservicelimit_record,
            'AmbulanceAmbulanceservicelimitnon_record':AmbulanceAmbulanceservicelimitnon_record,
            'AmbulanceAmbulanceother_record':AmbulanceAmbulanceother_record,

               }

    return context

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

        filters.num_rows = 10
        
        filters.save()

    if not optional.first():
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

    if int(step) == 1:

        context = {}
        context['filters'] = filters
        context['lst_ProductType'] = lst_ProductType
        context['lst_Covertypes'] = lst_Covertypes
        context['lst_State'] = lst_State
        context['progress'] = int(step)

    if int(step) == 2:

        grouped_qs, hosp_paginator, extr_paginator, comb_paginator = CreateTables(filters, int(step))

        context = {}
        context['filters'] = filters
        context['qs_funds'] = grouped_qs
        context['hosp_paginator'] = hosp_paginator
        context['extr_paginator'] = extr_paginator
        context['comb_paginator'] = comb_paginator
        context['progress'] = int(step)

    if int(step) == 3:

        model = OptionalSection.objects.get(user_id=user_id)

        list_groupcode = json.loads( model.groupcode)
        list_whoiscovered = json.loads( model.whoiscovered)

        list_hospitaltier = json.loads( model.hospitaltier)
        list_medicalservices = json.loads( model.medicalservice)

        list_providerservices = json.loads( model.providerservice)
        list_generalhealthservices = json.loads( model.generalhealthservice)


        context = {}
        context['filters'] = filters
        context['groupcode'] = list_groupcode
        context['whoiscovered'] = list_whoiscovered
        context['hospitaltier'] = list_hospitaltier
        context['medicalservices'] = list_medicalservices
        context['providerservices'] = list_providerservices
        context['generalhealthservices'] = list_generalhealthservices
        context['progress'] = int(step)

    if int(step) == 4:
        context = {}
        context['filters'] = filters
        context['lst_ProductType'] = lst_ProductType
        context['lst_Covertypes'] = lst_Covertypes
        context['lst_State'] = lst_State
        context['progress'] = int(step)

    if int(step) == 5:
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

            grouped_qs, hosp_paginator, extr_paginator, comb_paginator = CreateTables2(filters, step)

            # grouped_qs, hosp_paginator, extr_paginator, comb_paginator = CreateTables(filters, step)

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
            
            company = form.get('select-company')
            lst_productitem = form.getlist('lst-productitem')
            UpdateFilterProducts(user_id, lst_productitem)

            filters = Filter.objects.get(user_id=user_id)
            filters.company1 = company
            filters.save()

            lst_products = set(FilterProducts.objects.filter(user_id=user_id).values_list('productItem', flat=True))
            state = filters.coverState.upper()

            if len(lst_products) > 0:

                model = OptionalSection.objects.get(user_id=user_id)

                list_groupcode = list(set(PhiSummary.objects.using("phis_data").filter(productitemid__in=lst_products).values_list('productgroupcode', flat=True)))
                serialized_list = json.dumps(list_groupcode)
                model.groupcode = serialized_list  

                list_whoiscovered = CreateWhoiscovered(lst_products)
                serialized_list = json.dumps(list_whoiscovered)
                model.whoiscovered = serialized_list  

                list_hospitaltier = list(set(F1Hospitalcover.objects.using("phis_data").filter(productitemid__in=lst_products).values_list('hospitaltier', flat=True)))
                serialized_list = json.dumps(list_hospitaltier)
                model.hospitaltier = serialized_list  
                
                list_medicalservices = CreateMedicalServices(lst_products)
                serialized_list = json.dumps(list_medicalservices)
                model.medicalservice = serialized_list  

                
                list_providerservices = CreateProviderServices(lst_products, state)
                serialized_list = json.dumps(list_providerservices)
                model.providerservice = serialized_list  

                list_generalhealthservices = CreateGeneralHealthServices(lst_products)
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

            

            filters = Filter.objects.filter(user_id=user_id).first()

            context = {}
            context['filters'] = filters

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
            serialized_list = json.dumps(form.getlist('medicalservices'))
            filters.list_medicalservices = serialized_list

            serialized_list = json.dumps(form.getlist('providerservices'))
            filters.list_providerservices = serialized_list
            serialized_list = json.dumps(form.getlist('healthservices'))
            filters.list_generalhealthservices = serialized_list

            filters.save()
            
            filters = Filter.objects.filter(user_id=user_id).first()
            lst_productitem = set(FilterProducts.objects.filter(user_id=user_id).values_list('productItem', flat=True))

            grouped_qs, hosp_paginator, extr_paginator, comb_paginator = CreateTables2(filters, step)

            # grouped_qs, hosp_paginator, extr_paginator, comb_paginator = CreateTables(filters, step)
            
            context = {}
            context['filters'] = filters
            context['lst_productitem'] = lst_productitem
            context['qs_funds'] = grouped_qs
            context['hosp_paginator'] = hosp_paginator
            context['extr_paginator'] = extr_paginator
            context['comb_paginator'] = comb_paginator
            context['progress'] = step

            return render(request, 'phis/steps.html',context)

        elif 'jumpstep5' in request.POST:

            step = 5

            form = request.POST

            company = form.get('select-company')
            lst_productitem = form.getlist('lst-productitem')
            UpdateFilterProducts(user_id, lst_productitem)

            filters = Filter.objects.get(user_id=user_id)
            filters.company2 = company
            filters.save()

            lst_products = FilterProducts.objects.filter(user_id=user_id).values_list('fundItem','fundName','productItem','productName','premiumNoRebate')

            data = CreateDataSection5(lst_products)

            print(len(data))
            print('&&&&&&&&')
            print(data)

            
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
                filters.company1 = company
                filters.save()
            elif step ==4 :
                company = form.get('select-company')
                lst_productitem = form.getlist('lst-productitem')
                UpdateFilterProducts(user_id, lst_productitem)

                filters = Filter.objects.get(user_id=user_id)
                filters.company2 = company
                filters.save()

            filters = Filter.objects.filter(user_id=user_id).first()

            lst_productitem = set(FilterProducts.objects.filter(user_id=user_id).values_list('productItem', flat=True))

            grouped_qs, hosp_paginator, extr_paginator, comb_paginator = CreateTables2(filters, step)

            # grouped_qs, hosp_paginator, extr_paginator, comb_paginator = CreateTables(filters, step)
            
            context = {}
            context['filters'] = filters
            context['lst_productitem'] = lst_productitem

            context['qs_funds'] = grouped_qs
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
        v_extr = form.get('page_gen')
        v_comb = form.get('page_comb')

        lst_productitem = form.getlist('lst-productitem')

        if step == 2:

            if v_hosp  != None:
                v_hosp = int(v_hosp)
                filters.page_hosp1 = v_hosp
                qs_funds, hosp_paginator, extr_paginator, comb_paginator = CreateTables(filters, step)
            elif v_extr!= None:
                v_extr = int(v_extr)
                filters.page_extr1 = v_extr
                qs_funds, hosp_paginator, extr_paginator, comb_paginator = CreateTables(filters, step)
            elif v_comb != None:
                v_comb = int(v_comb)
                filters.page_comb1 = v_comb
                qs_funds, hosp_paginator, extr_paginator, comb_paginator = CreateTables(filters, step)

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
        
        elif step == 4:

            if v_hosp  != None:
                v_hosp = int(v_hosp)
                filters.page_hosp2 = v_hosp
                qs_funds, hosp_paginator, extr_paginator, comb_paginator = CreateTables(filters, step)
            elif v_extr!= None:
                v_extr = int(v_extr)
                filters.page_extr2 = v_extr
                qs_funds, hosp_paginator, extr_paginator, comb_paginator = CreateTables(filters, step)
            elif v_comb != None:
                v_comb = int(v_comb)
                filters.page_comb2 = v_comb
                qs_funds, hosp_paginator, extr_paginator, comb_paginator = CreateTables(filters, step)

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


@login_required
def report(request):
    
    user_id = request.user.id
    filters = Filter.objects.get(user_id=user_id)

    form = request.POST

    keep_productitem = form.getlist('lst-productitem')
    context = CreateContextReport(filters, keep_productitem)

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



