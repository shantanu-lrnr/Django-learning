from django.shortcuts import render,redirect
from django.views import View
from .forms import ContactForm
from django.http import HttpResponse,HttpResponseRedirect
from django.contrib import messages

# Create your views here.


def homefun(request):
    return render(request,'school/home.html')


class HomeClassView(View):
    def get(self,request):
        return render(request,'school/home.html')


#######################################################

def aboutfun(request):
    context = {'msg':'welocome to geeky shows function based view'}
    return render(request,'school/about.html',context)


class AboutClassView(View):
    def get(self,request):
        context = {'msg':'welocome to geeky shows Class based view'}
        return render(request,'school/about.html',context)
    
##################################################################

def contactfun(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            print(form.cleaned_data['name'])
            messages.success(request,'your form submitted successfully')
            return HttpResponseRedirect('/contactfun/')
            # return redirect('contactfun')

            # return HttpResponse('Your form has been submitted successfully')

    else:
        form = ContactForm()
    return render(request,'school/contact.html',{'form':form})
            

class ContactClassView(View):
    def get(self,request):
        form = ContactForm()
        return render(request,'school/contact.html',{'form':form})
    def post(self,request):
        form = ContactForm(request.POST)
        if form.is_valid():
            print(form.cleaned_data['name'])
            # messages.success(request,'your form submitted successfully')
            # # return HttpResponseRedirect('/contactcl/')
            # return redirect('contact_cl')
        
            return HttpResponse('Your form has been submitted successfully')

#######################################################################################


# def newsfun(request):
#     template_name = "school/news.html"
#     context = {'info':'CBI Enquiry why shantanu is so rich'}
#     return render(request,template_name,context)

def newsfun(request,template_name):
    template_name = template_name
    context = {'info':'CBI Enquiry why shantanu is so rich'}
    return render(request,template_name,context)


class NewsClassView(View):
#     def get(self,request):
#         template_name = 'school/news.html'
#         context = {'info':'CBI Enquiry why shantanu is so rich'}
#         return render(request,template_name,context)
    template_name = ''
    def get(self,request):
        context = {'info':'CBI Enquiry why shantanu is so rich'}
        return render(request,self.template_name,context)


