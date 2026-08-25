from django.test import TestCase, Client
from django.urls import reverse
from portfolio.models import Profile, Project, Skill, Education

class TechnicalSEOTestCase(TestCase):
    def setUp(self):
        self.client = Client()
        
        Profile.objects.all().delete()
        Project.objects.all().delete()
        
        self.profile = Profile.objects.create(
            full_name="Lalit Chamadiya",
            tagline="Python & Django Web Developer",
            bio="Motivated MCA Scholar and Full-Stack Python Web Developer in Gujarat, India.",
            email="lalitchamadiya9@gmail.com",
            phone="+91 93274 31562",
            location="Junagadh, Gujarat, India"
        )
        
        self.project = Project.objects.create(
            title="Hostel Management System",
            slug="hostel-management-system",
            category="web_app",
            short_description="Comprehensive digital hostel operations platform.",
            full_description="Detailed hostel management description.",
            tech_stack="Python, Django, MySQL",
            meta_title="Hostel Management System Django | Lalit Chamadiya",
            meta_description="Full-stack Hostel Management System built with Python, Django, and MySQL by Lalit Chamadiya.",
            problem_statement="Automating hostel record management and fee tracking.",
            key_features="Room Allotment, Fee Tracker, Gate Pass Logs",
            is_featured=True
        )

    def test_homepage_seo_signals(self):
        response = self.client.get(reverse('portfolio:index'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "<title>Lalit Chamadiya | Python &amp; Django Developer</title>")
        self.assertContains(response, "Lalit Chamadiya")
        self.assertContains(response, "Python &amp; Django Developer")
        self.assertContains(response, "https://schema.org")
        self.assertContains(response, "Person")
        self.assertContains(response, "WebSite")
        self.assertContains(response, "#home")
        self.assertContains(response, "#about")
        self.assertContains(response, "#projects")
        self.assertContains(response, "#contact")

    def test_contact_ajax_submission(self):
        response = self.client.post(reverse('portfolio:contact_ajax'), {
            'name': 'Test Recruiter',
            'email': 'recruiter@example.com',
            'subject': 'Job Opportunity',
            'message': 'Hello Lalit, we would like to offer you a Python Django role.'
        })
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()['success'], True)

    def test_dynamic_sitemap_xml(self):
        response = self.client.get(reverse('portfolio:sitemap_xml'))
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response['Content-Type'].startswith('application/xml'))
        self.assertContains(response, '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">')

    def test_dynamic_robots_txt(self):
        response = self.client.get(reverse('portfolio:robots_txt'))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response['Content-Type'], 'text/plain')
        self.assertContains(response, 'User-agent: *')
        self.assertContains(response, '/sitemap.xml')

    def test_custom_404_view(self):
        response = self.client.get('/non-existent-page-url/')
        self.assertEqual(response.status_code, 404)
        self.assertContains(response, 'Page Not Found', status_code=404)
