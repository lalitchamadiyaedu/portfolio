from django.db import models
from django.urls import reverse

class Profile(models.Model):
    full_name = models.CharField(max_length=100, default="Lalit Chamadiya")
    tagline = models.CharField(max_length=200, default="MCA Student & Python/Django Web Developer")
    bio = models.TextField(help_text="Career Objective / Bio")
    email = models.EmailField(default="lalitchamadiya9@gmail.com")
    phone = models.CharField(max_length=20, default="+91 93274 31562")
    location = models.CharField(max_length=150, default="Chuda (Sorath), Ta-Bhesan, Dist-Junagadh, Gujarat")
    resume_file = models.FileField(upload_to="resume/", blank=True, null=True)
    github_url = models.URLField(blank=True, default="https://github.com/lalitchamadiya")
    linkedin_url = models.URLField(blank=True, default="https://www.linkedin.com/in/lalit-chamadiya-652310307/")
    profile_image = models.ImageField(upload_to="profile/", blank=True, null=True)

    class Meta:
        verbose_name = "Profile Information"
        verbose_name_plural = "Profile Information"

    def __str__(self):
        return self.full_name


class Education(models.Model):
    year = models.CharField(max_length=20, help_text="e.g. 2025 or 2022 - 2025")
    degree = models.CharField(max_length=100, help_text="e.g. MCA (Pursuing), BCA, HSC, SSC")
    institution = models.CharField(max_length=150, help_text="School or University Name")
    description = models.TextField(blank=True, help_text="Details about coursework or achievements")
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', '-id']
        verbose_name = "Education History"
        verbose_name_plural = "Education History"

    def __str__(self):
        return f"{self.degree} - {self.institution}"


class Skill(models.Model):
    CATEGORY_CHOICES = [
        ('backend', 'Backend Development'),
        ('frontend', 'Frontend Development'),
        ('database', 'Database & Management'),
        ('tools', 'Design & Tools'),
    ]

    name = models.CharField(max_length=50)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='backend')
    proficiency = models.PositiveIntegerField(default=85, help_text="Percentage 1 - 100")
    icon_class = models.CharField(max_length=50, default="fa-code", help_text="FontAwesome icon class e.g. fab fa-python")
    is_featured = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'name']

    def __str__(self):
        return f"{self.name} ({self.get_category_display()})"


class Project(models.Model):
    CATEGORY_CHOICES = [
        ('web_app', 'Django Web Applications'),
        ('system', 'Management Systems'),
        ('static', 'Responsive Websites'),
    ]

    title = models.CharField(max_length=150)
    slug = models.SlugField(unique=True, blank=True)
    short_description = models.CharField(max_length=300)
    full_description = models.TextField()
    tech_stack = models.CharField(max_length=200, help_text="Comma separated technologies e.g. Python, Django, HTML, CSS, JavaScript, MySQL")
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='web_app')
    image = models.ImageField(upload_to="projects/", blank=True, null=True)
    live_url = models.URLField(blank=True, null=True)
    github_url = models.URLField(blank=True, null=True)
    is_featured = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    # SEO & Rich Detail Content Fields
    meta_title = models.CharField(max_length=150, blank=True, help_text="SEO Title Tag for Project Page")
    meta_description = models.CharField(max_length=300, blank=True, help_text="SEO Meta Description")
    problem_statement = models.TextField(blank=True, help_text="Problem statement & requirements")
    key_features = models.TextField(blank=True, help_text="Key system features & functionalities")
    architecture_notes = models.TextField(blank=True, help_text="Architecture & database design notes")
    challenges_solved = models.TextField(blank=True, help_text="Engineering challenges solved")
    results_outcomes = models.TextField(blank=True, help_text="Results achieved & performance metrics")

    class Meta:
        ordering = ['order', '-created_at']

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        if self.slug:
            return reverse('portfolio:project_detail', kwargs={'slug': self.slug})
        return reverse('portfolio:index') + '#projects'

    def tech_list(self):
        return [t.strip() for t in self.tech_stack.split(',') if t.strip()]

    def features_as_list(self):
        if not self.key_features:
            return []
        return [f.strip() for f in self.key_features.split('\n') if f.strip()]



class Achievement(models.Model):
    title = models.CharField(max_length=150)
    issuer = models.CharField(max_length=150, help_text="Issuing body or event name")
    description = models.TextField()
    date_or_year = models.CharField(max_length=50, blank=True)
    certificate_link = models.URLField(blank=True, null=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', '-id']

    def __str__(self):
        return self.title


class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    submitted_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ['-submitted_at']

    def __str__(self):
        return f"Message from {self.name} - {self.subject}"


class Article(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True)
    meta_title = models.CharField(max_length=150, blank=True, help_text="SEO Title Tag")
    meta_description = models.CharField(max_length=300, blank=True, help_text="SEO Meta Description")
    summary = models.TextField(help_text="Short summary for article list")
    content = models.TextField(help_text="Full markdown or HTML article content")
    category = models.CharField(max_length=50, default="Python & Django")
    reading_time_minutes = models.PositiveIntegerField(default=5)
    tech_tags = models.CharField(max_length=200, help_text="Comma-separated tags e.g. Python, Django, Security, ORM")
    is_published = models.BooleanField(default=True)
    published_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-published_at']
        verbose_name = "Technical Article"
        verbose_name_plural = "Technical Articles"

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('portfolio:article_detail', kwargs={'slug': self.slug})

    def tags_list(self):
        return [t.strip() for t in self.tech_tags.split(',') if t.strip()]

