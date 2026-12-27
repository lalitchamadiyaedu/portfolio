from django.test import TestCase,Client,override_settings
from django.contrib.auth import get_user_model
from django.core.files.uploadedfile import SimpleUploadedFile
from django.core.cache import cache
from django.urls import reverse
from pathlib import Path
import tempfile
from .models import Project,Skill,Message,Profile,Certificate

class PortfolioTests(TestCase):
    def setUp(self):
        cache.clear()
        self.owner=get_user_model().objects.create_superuser(username='testadmin',password='unpublished-local-test-only')
    def test_admin(self):
        self.assertEqual(self.client.get('/admin/').status_code,302)
        self.client.force_login(self.owner)
        self.assertContains(self.client.get('/admin/'),'Published projects')
        for name in ['project','skill','profile','certificate','education','message']:
            self.assertEqual(self.client.get('/admin/portfolio/'+name+'/').status_code,200)
    def test_admin_publish_and_unpublish(self):
        self.client.force_login(self.owner)
        form=dict(title='New showcase',key_label='Demo',technologies='Python',description='Test example',published='on',position=4,code='</script><script>alert(0)</script>')
        result=self.client.post('/admin/portfolio/project/add/',form)
        self.assertEqual(result.status_code,302)
        project=Project.objects.get(title=form['title'])
        response=self.client.get('/')
        self.assertEqual(len(response.context['projects']),4)
        self.assertContains(response,'New showcase')
        self.assertNotContains(response,'<script>alert(0)</script>')
        form.pop('published')
        self.assertEqual(self.client.post(f'/admin/portfolio/project/{project.pk}/change/',form).status_code,302)
        self.assertNotContains(self.client.get('/'),'New showcase')
    def test_skills(self):
        self.client.force_login(self.owner)
        url='/admin/portfolio/skill/add/'
        data=dict(title='Redis',published='on',position=1,proficiency=101)
        self.assertEqual(self.client.post(url,data).status_code,200)
        data['proficiency']=87
        self.assertEqual(self.client.post(url,data).status_code,302)
        page=self.client.get('/')
        self.assertContains(page,'Redis')
        self.assertContains(page,'87%')
    def test_empty(self):
        Project.objects.all().delete()
        self.assertContains(self.client.get('/'),'Explore skills')
    def test_message(self):
        data=dict(name='Visitor',email='visitor@example.com',message='Private enquiry')
        self.assertEqual(Client(enforce_csrf_checks=True).post('/message/',data).status_code,403)
        self.assertEqual(self.client.post('/message/',{}).status_code,400)
        self.assertTrue(self.client.post('/message/',data).json()['ok'])
        self.assertNotContains(self.client.get('/'),'Private enquiry')
        self.assertFalse(Message.objects.get().read)
        self.client.force_login(self.owner)
        self.assertContains(self.client.get('/admin/portfolio/message/'),'Visitor')
    def test_upload(self):
        with tempfile.TemporaryDirectory() as root,override_settings(MEDIA_ROOT=root):
            self.client.force_login(self.owner)
            file=SimpleUploadedFile('certificate.pdf',b'%PDF-1.7 test','application/pdf')
            response=self.client.post('/admin/portfolio/certificate/add/',dict(title='SQL',file=file,position=1,published='on'))
            self.assertEqual(response.status_code,302)
            cert=Certificate.objects.get(title='SQL')
            result=self.client.get(cert.file.url)
            self.assertEqual(result.status_code,200)
            self.assertTrue(b''.join(result.streaming_content).startswith(b'%PDF-'))
            cert.published=False
            cert.save()
            self.assertEqual(self.client.get(cert.file.url).status_code,404)
