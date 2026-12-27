from django.shortcuts import render
from django import forms
from django.http import JsonResponse,FileResponse,Http404
from django.views.decorators.http import require_POST
from django.core.cache import cache
from django.core.files.storage import default_storage
from .models import Profile,Project,Skill,Education,Certificate,Message

class Enquiry(forms.ModelForm):
    class Meta:
        model=Message
        fields=['name','email','message']

def home(request):
    profile=Profile.objects.first()
    if not profile:
        return render(request,'empty.html')
    projects=list(Project.objects.filter(published=True))
    return render(request,'index.html',dict(profile=profile,projects=projects,first=profile.name.partition(" ")[0],rest=profile.name.partition(" ")[2],
        skills=Skill.objects.filter(published=True),education=Education.objects.filter(published=True),
        certificates=Certificate.objects.filter(published=True),form=Enquiry(),
        samples=[None]+[[p.filename or 'Example',p.code,p.output] for p in projects]))

@require_POST
def contact(request):
    if request.POST.get('website'):
        return JsonResponse({'error':'Invalid submission'},status=400)
    form=Enquiry(request.POST)
    if not form.is_valid():
        return JsonResponse({'error':' '.join(str(e) for errors in form.errors.values() for e in errors)},status=400)
    key='contact:'+request.META.get('REMOTE_ADDR','local')
    if not cache.add(key,1,60) and cache.incr(key)>6:
        return JsonResponse({'error':'Please try again in a minute.'},status=429)
    form.save()
    return JsonResponse({'ok':True})

def media(request,name):
    public=(Profile.objects.filter(photo=name).exists() or Profile.objects.filter(resume=name).exists()
        or Project.objects.filter(image=name,published=True).exists() or Certificate.objects.filter(file=name,published=True).exists())
    if not name or not public or not default_storage.exists(name):
        raise Http404
    response=FileResponse(default_storage.open(name,'rb'),as_attachment=name.lower().endswith('.pdf'))
    response['Content-Security-Policy']="default-src 'none'; sandbox"
    return response
