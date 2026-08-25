from django.test import TestCase, Client
from django.urls import reverse
from portfolio.models import Profile, Project, Article, Skill, Education

class TechnicalSEOTestCase(TestCase):
    def setUp(self):
        self.client = Client()
        
        Profile.objects.all().delete()
        Project.objects.all().delete()
        Article.objects.all().delete()
        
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
        
        self.article = Article.objects.create(
            title="Building a Production-Grade Hostel Management System in Django",
            slug="building-hostel-management-system-django",
            meta_title="Building a Hostel Management System with Django & MySQL | Lalit Chamadiya",
            meta_description="Learn how to architect a Hostel Management System in Django and MySQL.",
            summary="An in-depth architectural guide on designing a multi-role hostel operations system.",
            content="Detailed technical article content on Django architecture and database design.",
            category="Django Web Systems",
            reading_time_minutes=6,
            tech_tags="Python, Django, MySQL",
            is_published=True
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
        self.assertContains(response, self.project.get_absolute_url())

    def test_about_page_seo(self):
        response = self.client.get(reverse('portfolio:about'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "About Lalit Chamadiya | Python &amp; Django Developer")
        self.assertContains(response, "About Lalit Chamadiya")
        self.assertContains(response, "Official Website of Lalit Chamadiya")

    def test_contact_page_seo(self):
        response = self.client.get(reverse('portfolio:contact'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Contact Lalit Chamadiya | Python &amp; Django Developer")
        self.assertContains(response, "Contact Lalit Chamadiya")
        self.assertContains(response, "lalitchamadiya9@gmail.com")

    def test_project_detail_seo_and_schema(self):
        url = reverse('portfolio:project_detail', kwargs={'slug': self.project.slug})
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Hostel Management System Django | Lalit Chamadiya")
        self.assertContains(response, "SoftwareApplication")
        self.assertContains(response, "BreadcrumbList")

    def test_articles_index_and_detail(self):
        index_res = self.client.get(reverse('portfolio:articles_index'))
        self.assertEqual(index_res.status_code, 200)
        self.assertContains(index_res, self.article.title)

        detail_res = self.client.get(reverse('portfolio:article_detail', kwargs={'slug': self.article.slug}))
        self.assertEqual(detail_res.status_code, 200)
        self.assertContains(detail_res, "TechArticle")
        self.assertContains(detail_res, self.article.title)

    def test_dynamic_sitemap_xml(self):
        response = self.client.get(reverse('portfolio:sitemap_xml'))
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response['Content-Type'].startswith('application/xml'))
        self.assertContains(response, '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">')
        self.assertContains(response, '/about/')
        self.assertContains(response, '/contact/')
        self.assertContains(response, '/projects/hostel-management-system/')
        self.assertContains(response, '/articles/building-hostel-management-system-django/')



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


