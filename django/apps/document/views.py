from django.shortcuts import redirect, render
from .models import Document
from .forms import DocumentForm, DocumentEditForm
from django.contrib.auth.decorators import login_required

# document list
@login_required
def all(request):
    documents = Document.objects.all()
    try:
        count_documents = len(documents)
    except:
        count_documents = 0
    return render(request, 'document/list.html',{'documents':documents,'count_documents':count_documents})

# new document
@login_required
def create(request):
    
    return render(request, 'document/create.html')

# insert document
@login_required
def store(request):
    if request.method == 'POST':
        document = DocumentForm(request.POST, request.FILES)

        # file_doc = request.file_doc

        # print(file_doc)

        print(document)
        
        if document.is_valid():
            document.save()
            
            return redirect('/document/list')            
        else:           
            return render(request, 'document/create.html', {'form': document})

# show document by id
@login_required
def show(request, id):
    document = Document.objects.get(id=id)
    return render(request, 'document/edit.html',{'document':document})

# update document
@login_required
def update(request, id):
    document = Document.objects.get(id=id)
    if request.method == 'POST':
        documentForm = DocumentEditForm(request.POST, instance=document)
        if documentForm.is_valid():
            documentForm.save()
            return redirect('/document/list')
        else:            
            return render(request, 'document/edit.html',{'document':document, 'form': documentForm})

# delete customer
@login_required
def destroy(request, id):
    document = Document.objects.get(id=id)
    document.delete()
    return redirect('/document/list')