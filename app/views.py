from django.shortcuts import render
from .models import Contact
from core.models import Article,GalleryImage,Faq
from django.core.mail import send_mail
from django.core.mail import EmailMultiAlternatives
import requests


def contact_mail(email_Id):
    subject,from_email,to="Thanks for Message", "samridhisachdeva66@gmail.com",email_Id
    html_content="<p>Dear User<br> Thanks for contacting us.Our team will respond you soon.<br>With Regards,<br>Team Sachdeva Gallery</p>"
    msg=EmailMultiAlternatives(subject,html_content,from_email,[to])
    msg.attach_alternative(html_content,"text/html")
    msg.send()

# Create your views here.
def home(request):
    articles=Article.objects.all().order_by('-id')[0:3];
    images=GalleryImage.objects.all().order_by('-id')[0:6]
    return render(request,'home.html',{'articles':articles,'images':images})

def about(request):
    return render(request,'about.html',{})

def contact(request):
    res=''
    status=''
    try:
        if request.method=='POST':
            name=request.POST.get('nm')
            email_Id=request.POST.get('em')
            phone_no=request.POST.get('ph')
            message=request.POST.get('msg')
            if name=='' or email_Id=='' or phone_no=='':
                res="Enter required Values"
                status="warning"
                return render(request,'contact.html',{'res':res, 'status':status})
            Contact(name=name,email_Id=email_Id,phone_no=phone_no,message=message).save()
            res='Thanks for Message'
            status='success'
            contact_mail(email_Id)
    except:
        res='oops! Something went wrong'
        status='danger'
    return render(request,'contact.html',{'res':res, 'status':status})

def blog(request):
    articles=Article.objects.all();
    return render(request,'blog.html',{'articles':articles})

def article(request,id):
    article=Article.objects.get(id=id);
    return render(request,'article.html',{'article':article})

def faq(request):
    questions=Faq.objects.all()
    return render(request,'faq.html',{'questions':questions})

def news(request):
    q="Business"
    apikey="3799f7de4d88415ba8f087292159a19b"
    url="https://newsapi.org/v2/everything?q="+q+"&apiKey="+apikey
    data=requests.get(url)
    data=data.json()
    articles=data['articles']
    return render(request,'news.html',{'articles':articles})

def gallery(request):
    images=GalleryImage.objects.all()
    return render(request,'gallery.html',{'images':images})
