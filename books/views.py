from django.shortcuts import render,redirect
from django.http import HttpResponse
# Create your views here.

from books.forms import BookForm
# def Home(request):
#
#     return HttpResponse("Home Page")
#
# def Addbooks(request):
#
#     return HttpResponse("Books Added")
#
# def Viewbooks(request):
#
#     return HttpResponse("Books Viewed")


# def Home(request):
#      # #arun,22
#      # context={'name':'Arun','age':22}
#      return render(request,'home.html')
from django.views import View
class Home(View):
    def get(self,request):
        return render(request,"home.html")

from books.models import Book
# def Addbooks (request):
#     if (request.method == 'GET'):
#         form_instance =BookForm()
#         context = {'form': form_instance}
#         return render(request, 'Addbooks.html', context)
#     if (request.method == "POST"):
#         print(request.POST)
#         print(request.FILES)
#         form_instance = BookForm(request.POST, request.FILES)
#         if form_instance.is_valid():
#          # data = form_instance.cleaned_data
#          # b=Book.objects.create(**data)
#          # b.save()
#          form_instance.save() #for making the code simpler
#          return redirect('books:Viewbooks')
class Addbooks(View):
    def get(self,request):
        form_instance = BookForm()
        context = {'form': form_instance}
        return render(request, 'Addbooks.html', context)
    def post(self,request):
        form_instance = BookForm(request.POST, request.FILES)
        if form_instance.is_valid():
            # data = form_instance.cleaned_data
            # b=Book.objects.create(**data)
            # b.save()
            form_instance.save() #for making the code simpler
            return redirect('books:Viewbooks')


# def Viewbooks(request):
#     b=Book.objects.all() #return sequence of db records/objects
#     print(b)
#     context={'books': b}
#     return render(request, 'Viewbooks.html', context)
class Viewbooks(View):
    def get(self,request):
        b = Book.objects.all()  # return sequence of db records/objects
        print(b)
        context={'books': b}
        return render(request, 'Viewbooks.html', context)




# def detail(request,i):
#      if(request.method=="GET"):
#        b=Book.objects.get(id=i)#retuen a single db object/a book record matching with id=1
#        context={'books': b}
#        return render(request, "detail.html", context)
#
class Detail(View):
    def get(self,request,i):
       b=Book.objects.get(id=i)#retuen a single db object/a book record matching with id=1
       context={'books': b}
       return render(request, "detail.html", context)








# def delete(request, i):
#     if (request.method == "GET"):
#         b=Book.objects.get(id=i)  # retuen a single db object/a book record matching with id=1
#         b.delete()
#         return redirect('books:Viewbooks')

class Delete(View):
     def get(self,request,i):
         b = Book.objects.get(id=i)  # retuen a single db object/a book record matching with id=1
         b.delete()
         return redirect('books:Viewbooks')




# def edit(request, i):
#     if (request.method == "GET"):
#         b=Book.objects.get(id=i)
#         form_instance=BookForm(instance=b)  # retuen a single db object/a book record matching with id=1
#         context={'form':form_instance}
#         return render(request, "edit.html", context)
#     if (request.method == "POST"):
#         b = Book.objects.get(id=i)
#         form_instance = BookForm(request.POST,request.FILES,instance=b) # retuen a single db object/a book record matching with id=1
#         if form_instance.is_valid():
#            form_instance.save()
#            return redirect( 'books:Viewbooks' )
class Edit(View):
    def get(self,request,i):
        b = Book.objects.get(id=i)
        form_instance=BookForm(instance=b)  # return a single db object/a book record matching with id=1
        context={'form':form_instance}
        return render(request, "edit.html", context)
    def post(self,request,i):
        b = Book.objects.get(id=i)
        form_instance = BookForm(request.POST,request.FILES,instance=b) # retuen a single db object/a book record matching with id=1
        if form_instance.is_valid():
            form_instance.save()
            return redirect( 'books:Viewbooks' )







from django.db.models import Q
# def search(request):
#     if(request.method=="GET"):
#       query=request.GET['q']
#       print(query)
#       if query:
#           b=Book.objects.filter(Q(title__icontains=query)|                        #filters,djangolookups,Qobject
#                               Q(author__icontains=query)|
#                               Q(price__icontains=query)|
#                               Q(language__icontains=query))
#           context={'books': b}
#           return render(request,"search.html", context)
class Search(View):
    def get(self,request):
        query = request.GET['q']
        print(query)
        if query:
            b=Book.objects.filter(Q(title__icontains=query)|                        #filters,djangolookups,Qobject
                                  Q(author__icontains=query)|
                                  Q(price__icontains=query)|
                                  Q(language__icontains=query))
            context={'books': b}
            return render(request,"search.html", context)