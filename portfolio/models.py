from django.db import models
from django.core.validators import MaxValueValidator, FileExtensionValidator
from django.core.exceptions import ValidationError

def size_limit(file):
    if file.size > 5 * 1024**2:
        raise ValidationError("Maximum file size is 5 MB.")

def document(file):
    size_limit(file)
    if file.name.lower().endswith('.pdf'):
        file.open()
        ok = file.read(5) == b'%PDF-'
        file.seek(0)
        if not ok:
            raise ValidationError('Choose a valid PDF.')

images=[size_limit,FileExtensionValidator(['jpg','jpeg','webp','png'])]
pdf=[document,FileExtensionValidator(['pdf'])]

class Profile(models.Model):
    name=models.CharField(max_length=65)
    role=models.CharField(max_length=75)
    introduction=models.CharField(max_length=220)
    bio=models.TextField(max_length=1200)
    location=models.CharField(max_length=80)
    email=models.EmailField()
    phone=models.CharField(max_length=30,blank=True)
    github=models.URLField(blank=True)
    linkedin=models.URLField(blank=True)
    articles=models.URLField(blank=True)
    photo=models.ImageField(upload_to='portraits/',blank=True,validators=images)
    resume=models.FileField(upload_to='resumes/',blank=True,validators=pdf)
    def __str__(self): return self.name

class Ordered(models.Model):
    position=models.PositiveIntegerField(default=10, help_text='Lower numbers appear first.')
    published=models.BooleanField(default=True)
    class Meta:
        abstract=True
        ordering=['position','pk']
    def __str__(self): return self.title

class Project(Ordered):
    title=models.CharField(max_length=110)
    key_label=models.CharField(max_length=8,blank=True,help_text='Optional short label for the 3D key.')
    description=models.TextField(max_length=1800)
    technologies=models.CharField(max_length=180)
    image=models.ImageField(upload_to='projects/',blank=True,validators=images)
    live_url=models.URLField(blank=True)
    github_url=models.URLField(blank=True)
    filename=models.CharField(max_length=70,blank=True)
    code=models.TextField(blank=True,help_text='Public example only. Never include secrets.')
    output=models.TextField(blank=True)

class Skill(Ordered):
    title=models.CharField(max_length=60)
    proficiency=models.PositiveSmallIntegerField(null=True,blank=True,validators=[MaxValueValidator(100)],help_text='Optional percentage from 0 to 100.')

class Education(Ordered):
    title=models.CharField(max_length=120)
    institution=models.CharField(max_length=100)
    years=models.CharField(max_length=40)
    class Meta(Ordered.Meta):
        verbose_name_plural='Education'

class Certificate(Ordered):
    title=models.CharField(max_length=130)
    issuer=models.CharField(max_length=120,blank=True)
    year=models.CharField(max_length=20,blank=True)
    file=models.FileField(upload_to='certificates/',blank=True,validators=[document,FileExtensionValidator(['pdf','png','jpg','jpeg'])])
    url=models.URLField(blank=True)

class Message(models.Model):
    name=models.CharField(max_length=90)
    email=models.EmailField()
    message=models.TextField(max_length=3000)
    received=models.DateTimeField(auto_now_add=True)
    read=models.BooleanField(default=False)
    class Meta:
        ordering=['-received']
    def __str__(self): return self.name
