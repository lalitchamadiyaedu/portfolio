from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse, HttpResponse
from django.views.decorators.http import require_POST
from django.core.mail import send_mail
from django.conf import settings
from .models import Profile, Education, Skill, Project, Achievement, ContactMessage, Article

def get_base_profile():
    profile = Profile.objects.first()
    if not profile:
        profile = Profile(
            full_name="Lalit Chamadiya",
            tagline="MCA Scholar & Python/Django Web Developer",
            email="lalitchamadiya9@gmail.com",
            phone="+91 93274 31562",
            location="Chuda (Sorath), Ta-Bhesan, Dist-Junagadh, Gujarat",
            github_url="https://github.com/lalitchamadiya",
            linkedin_url="https://www.linkedin.com/in/lalit-chamadiya-652310307/",
        )
    return profile

def index(request):
    profile = get_base_profile()
    educations = Education.objects.all()
    skills = Skill.objects.all()
    projects = Project.objects.all()
    achievements = Achievement.objects.all()
    latest_articles = Article.objects.filter(is_published=True)[:3]

    skills_by_category = {
        'backend': skills.filter(category='backend'),
        'frontend': skills.filter(category='frontend'),
        'database': skills.filter(category='database'),
        'tools': skills.filter(category='tools'),
    }

    context = {
        'profile': profile,
        'educations': educations,
        'skills': skills,
        'skills_by_category': skills_by_category,
        'projects': projects,
        'achievements': achievements,
        'latest_articles': latest_articles,
    }
    return render(request, 'portfolio/index.html', context)


def project_detail(request, slug):
    profile = get_base_profile()
    project = get_object_or_404(Project, slug=slug)
    other_projects = Project.objects.exclude(id=project.id)[:3]

    context = {
        'profile': profile,
        'project': project,
        'other_projects': other_projects,
    }
    return render(request, 'portfolio/project_detail.html', context)


def articles_index(request):
    profile = get_base_profile()
    articles = Article.objects.filter(is_published=True)

    context = {
        'profile': profile,
        'articles': articles,
    }
    return render(request, 'portfolio/articles_index.html', context)


def article_detail(request, slug):
    profile = get_base_profile()
    article = get_object_or_404(Article, slug=slug, is_published=True)
    related_articles = Article.objects.filter(is_published=True).exclude(id=article.id)[:3]
    related_projects = Project.objects.all()[:2]

    context = {
        'profile': profile,
        'article': article,
        'related_articles': related_articles,
        'related_projects': related_projects,
    }
    return render(request, 'portfolio/article_detail.html', context)


@require_POST
def contact_ajax(request):
    name = request.POST.get('name', '').strip()
    email = request.POST.get('email', '').strip()
    subject = request.POST.get('subject', '').strip()
    message = request.POST.get('message', '').strip()

    if not name or not email or not message:
        return JsonResponse({
            'success': False,
            'error': 'Please fill in all required fields (Name, Email, Message).'
        }, status=400)

    contact_msg = ContactMessage.objects.create(
        name=name,
        email=email,
        subject=subject or 'General Inquiry',
        message=message
    )

    profile = Profile.objects.first()
    recipient_email = profile.email if profile and profile.email else 'lalitchamadiya9@gmail.com'

    email_subject = f"[Portfolio Contact] {contact_msg.subject} from {name}"
    email_body = (
        f"You have received a new contact message from your portfolio website!\n\n"
        f"Sender Name: {name}\n"
        f"Sender Email: {email}\n"
        f"Subject: {contact_msg.subject}\n\n"
        f"Message:\n{message}\n\n"
        f"----------------------------------------\n"
        f"Submitted at: {contact_msg.submitted_at.strftime('%Y-%m-%d %H:%M:%S')}"
    )

    try:
        send_mail(
            subject=email_subject,
            message=email_body,
            from_email=getattr(settings, 'DEFAULT_FROM_EMAIL', 'lalitchamadiya9@gmail.com'),
            recipient_list=[recipient_email],
            fail_silently=False,
        )
        print(f"[SUCCESS] Email dispatched to {recipient_email}")
    except Exception as e:
        print("[EMAIL ERROR] Could not send email:", e)

    return JsonResponse({
        'success': True,
        'message': 'Thank you! Your message has been sent to Lalit\'s email and saved successfully.'
    })


def about_view(request):
    profile = get_base_profile()
    educations = Education.objects.all()
    skills = Skill.objects.all()
    achievements = Achievement.objects.all()
    featured_projects = Project.objects.filter(is_featured=True)[:3]

    context = {
        'profile': profile,
        'educations': educations,
        'skills': skills,
        'achievements': achievements,
        'featured_projects': featured_projects,
    }
    return render(request, 'portfolio/about.html', context)


def contact_view(request):
    profile = get_base_profile()

    context = {
        'profile': profile,
    }
    return render(request, 'portfolio/contact.html', context)


def sitemap_xml(request):
    host = request.get_host()
    scheme = request.scheme
    canonical_base = f"{scheme}://{host}"
    if 'lalitchamadiya.dev' in host:
        canonical_base = "https://www.lalitchamadiya.dev"

    urls = [
        {'loc': f"{canonical_base}/", 'changefreq': 'daily', 'priority': '1.0'},
        {'loc': f"{canonical_base}/about/", 'changefreq': 'weekly', 'priority': '0.90'},
        {'loc': f"{canonical_base}/contact/", 'changefreq': 'weekly', 'priority': '0.80'},
        {'loc': f"{canonical_base}/articles/", 'changefreq': 'weekly', 'priority': '0.85'},
    ]


    for p in Project.objects.all():
        if p.slug:
            urls.append({
                'loc': f"{canonical_base}/projects/{p.slug}/",
                'changefreq': 'weekly',
                'priority': '0.90',
                'lastmod': p.created_at.strftime('%Y-%m-%d')
            })

    for a in Article.objects.filter(is_published=True):
        if a.slug:
            urls.append({
                'loc': f"{canonical_base}/articles/{a.slug}/",
                'changefreq': 'weekly',
                'priority': '0.85',
                'lastmod': a.published_at.strftime('%Y-%m-%d')
            })

    xml_lines = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for url in urls:
        xml_lines.append('  <url>')
        xml_lines.append(f'    <loc>{url["loc"]}</loc>')
        if 'lastmod' in url:
            xml_lines.append(f'    <lastmod>{url["lastmod"]}</lastmod>')
        xml_lines.append(f'    <changefreq>{url["changefreq"]}</changefreq>')
        xml_lines.append(f'    <priority>{url["priority"]}</priority>')
        xml_lines.append('  </url>')
    xml_lines.append('</urlset>')

    return HttpResponse('\n'.join(xml_lines), content_type="application/xml")


def robots_txt(request):
    host = request.get_host()
    scheme = request.scheme
    canonical_base = f"{scheme}://{host}"
    if 'lalitchamadiya.dev' in host:
        canonical_base = "https://www.lalitchamadiya.dev"

    content = f"""User-agent: *
Allow: /
Disallow: /admin/

Sitemap: {canonical_base}/sitemap.xml
"""
    return HttpResponse(content, content_type="text/plain")


def custom_404_view(request, exception=None):
    profile = get_base_profile()
    projects = Project.objects.all()[:3]
    return render(request, 'portfolio/404.html', {'profile': profile, 'projects': projects}, status=404)



