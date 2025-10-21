from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger

import numpy as np

import math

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
    num_items = paginator.count

    try:
        page_obj = paginator.get_page(page_number)  # returns the desired page object
    except PageNotAnInteger:
        page_number = 1
        page_obj = paginator.page(page_number)
    except EmptyPage:
        page_number = paginator.num_pages
        page_obj = paginator.page(page_number)

    if not page_number:
        page_number = 1

    start = int(page_number)*row_size - row_size-1
    end = num_items if start + row_size-1 > num_items else start + row_size-1

    page_state = str(start) + ' - ' + str(end)
    list_page = range(1,math.ceil(int(num_items) / row_size)+1)

    return page_obj, num_items, page_state, list_page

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


def GenerateRawQuery(filters):
    list_filters = []
    if filters.product in ['Hospital','GeneralHealth']:
        var = f" ProductType = '{filters.product}' "
        list_filters.append(var)

    if filters.is_open:
        var = " ProductStatus = 'Open' "
        list_filters.append(var)

    if filters.exclude_corporate:
        var = " Corporate_IsCorporate = 0 "
        list_filters.append(var)

    var = f" State ='{filters.coverState}' "
    list_filters.append(var)

    # if filters.coverType == 'Single':
    #     if filters.numberadults == 1:
    #         var = " WhoIsCovered_OnlyOnePerson = 1 "
    #         list_filters.append(var)
    #     elif filters.numberadults == 0:
    #         var = " WhoIsCovered_Coverage_NumberOfAdults = 0 "
    #         list_filters.append(var)
    # else:
    #     var = f" WhoIsCovered_Coverage_NumberOfAdults = {filters.numberadults} "
    #     list_filters.append(var)

    if (filters.product == 'Hospital') and (filters.hospTier != 'NoValue'):
        var = f" ProductItemID IN (SELECT ProductItemID FROM PHI_HospitalCover WHERE HospitalTier = '{filters.hospTier}' ) "
        list_filters.append(var)

    filter_1 = 'WHERE'+'AND'.join(list_filters)


    query_1 = """
    SELECT A.*, B.Num_Products
    FROM Funds_Main_1A AS A 
    INNER JOIN (SELECT FundItemID, COUNT(ProductItemID) AS 'Num_Products'
                FROM (SELECT FundItemID, ProductItemID FROM PHI_Main_1A {}) AS X
                GROUP BY FundItemID) AS B 
    ON A.FundItemID = B.FundItemID
    ORDER BY (CASE WHEN A.FundItemID = '{}' THEN 1 ELSE 2 END), Num_Products DESC
    """.format(filter_1, filters.companyItem)

    var = f" FundItemID ='{filters.companyItem}' "
    list_filters.append(var)

    filter_2 = 'WHERE'+'AND'.join(list_filters)


    query_2 ="SELECT * FROM PHI_Main_1A {} ".format(filter_2)


    return query_1, query_2


