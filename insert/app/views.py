from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
from app.models import *
def insert_topic(request):
    if request.method=='POST':
        topic=request.POST['topic']
        TTO=Topic.objects.get_or_create(topic_name=topic)
        if TTO[1]:
            return HttpResponse('object is created')
        else:
            return HttpResponse('object is already created')
    return render(request,'insert_topic.html')
def indertweb(request):
    QLTO=Topic.objects.all()
    d={'QLTO':QLTO}
    if request.method=='POST':
        tn=request.POST['topic']
        to=Topic.objects.get(topic_name=tn)
        na=request.POST['name']
        ur=request.POST['url']
        Two=Webpage.objects.get_or_create(topic_name=to,name=na,url=ur)
        if Two[1]:
            return HttpResponse('object is created')
        else:
            return HttpResponse('object is already is created')
    return render(request,'indertweb.html',d)    
def insertmultiple(request):
    QLTO=Topic.objects.all()
    d={'QLTO':QLTO}
    if request.method=='POST':
        LST=request.POST.getlist('Topic')
        print(LST)
        EWQ=Webpage.objects.none()
        for st in LST:
            EWQ=EWQ|Webpage.objects.filter(topic_name=st)
        d1={'EWQ':EWQ}
        return render(request,'insertmultiple.html',d1)
    return render(request,'indertweb.html',d) 
    