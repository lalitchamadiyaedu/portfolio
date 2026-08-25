from django.core.management.base import BaseCommand
from portfolio.models import Profile, Education, Skill, Project, Achievement, Article

class Command(BaseCommand):
    help = "Seeds initial portfolio data for Lalit Chamadiya from resume"

    def handle(self, *args, **kwargs):
        self.stdout.write(self.style.WARNING("Seeding portfolio data..."))

        # Profile
        Profile.objects.all().delete()
        profile = Profile.objects.create(
            full_name="Lalit Chamadiya",
            tagline="MCA Scholar & Python/Django Web Developer",
            bio=(
                "Motivated and detail-oriented MCA (Master of Computer Applications) student with a strong foundation "
                "in Python, Django, web development, database management, and software development. Skilled in "
                "problem-solving and developing practical, user-focused applications. Passionate about learning emerging "
                "technologies and applying technical knowledge to real-world projects. Seeking an opportunity to contribute "
                "to an innovative IT organization while continuously enhancing my technical and professional skills."
            ),
            email="lalitchamadiya9@gmail.com",
            phone="+91 93274 31562",
            location="Chuda (Sorath), Ta-Bhesan, Dist-Junagadh, Gujarat",
            github_url="https://github.com/lalitchamadiya",
            linkedin_url="https://www.linkedin.com/in/lalit-chamadiya-652310307/",
            profile_image="profile/avatar.png",
        )
        self.stdout.write(self.style.SUCCESS("[OK] Profile created"))

        # Education
        Education.objects.all().delete()
        educations = [
            {
                "year": "2025 - Present",
                "degree": "MCA (Pursuing)",
                "institution": "Noble University",
                "description": "Master of Computer Applications focusing on advanced software engineering, cloud architecture, backend systems with Python & Django, and database optimizations.",
                "order": 1,
            },
            {
                "year": "2022 - 2025",
                "degree": "BCA",
                "institution": "Noble University",
                "description": "Bachelor of Computer Applications. Built core foundations in Computer Science, Data Structures, Web Development, Object-Oriented Programming with Python, and SQL databases.",
                "order": 2,
            },
            {
                "year": "2022",
                "degree": "HSC",
                "institution": "A.B.U. Doshi High Secondary School",
                "description": "Higher Secondary Certificate with focus on General & Technical Science disciplines.",
                "order": 3,
            },
            {
                "year": "2020",
                "degree": "SSC",
                "institution": "A.B.U. Doshi High Secondary School",
                "description": "Secondary School Certificate with strong academic performance in mathematics and fundamentals.",
                "order": 4,
            },
        ]
        for item in educations:
            Education.objects.create(**item)
        self.stdout.write(self.style.SUCCESS("[OK] Education records created"))

        # Skills
        Skill.objects.all().delete()
        skills = [
            {"name": "Python", "category": "backend", "proficiency": 92, "icon_class": "fab fa-python", "order": 1},
            {"name": "Django", "category": "backend", "proficiency": 88, "icon_class": "fas fa-cubes", "order": 2},
            {"name": "MySQL", "category": "database", "proficiency": 85, "icon_class": "fas fa-database", "order": 3},
            {"name": "HTML5 / CSS3", "category": "frontend", "proficiency": 90, "icon_class": "fab fa-html5", "order": 4},
            {"name": "Bootstrap", "category": "frontend", "proficiency": 85, "icon_class": "fab fa-bootstrap", "order": 6},
            {"name": "Figma", "category": "tools", "proficiency": 78, "icon_class": "fab fa-figma", "order": 7},
            {"name": "Git & GitHub", "category": "tools", "proficiency": 85, "icon_class": "fab fa-git-alt", "order": 8},
        ]
        for item in skills:
            Skill.objects.create(**item)
        self.stdout.write(self.style.SUCCESS("[OK] Skills created"))

        # Projects
        Project.objects.all().delete()
        projects = [
            {
                "title": "Hostel Management System",
                "slug": "hostel-management-system",
                "category": "web_app",
                "short_description": "Comprehensive digital hostel operations platform with room allotment, fee management, student records, and real-time alerts.",
                "full_description": "Design and development of Hostel Management Operations. The system managed Room allotment, student record management, fee management, and attendance reports. Built an automated alarm notification system and report generation engine with direct access to real-time information.",
                "tech_stack": "Python, Django, HTML, CSS, JavaScript, MySQL",
                "is_featured": True,
                "order": 1,
                "meta_title": "Hostel Management System Django | Lalit Chamadiya",
                "meta_description": "Full-stack Hostel Management System built with Python, Django, and MySQL by Lalit Chamadiya. Automates room allotment, student records, fee collection, and alerts.",
                "problem_statement": "Managing physical records, room allotments, fee dues, and student safety logs in student hostels manually is error-prone and time-consuming. Hostel administrators need a secure, centralized web software to automate record tracking, fee status notifications, and real-time attendance.",
                "key_features": (
                    "Automated Room Allotment Engine with capacity checking and block management\n"
                    "Comprehensive Student Profile Management & Guardian Contact Directory\n"
                    "Fee Tracking System with payment receipts, pending dues reports, and status badges\n"
                    "Automated Alert Notification Engine for fee reminders and emergency logs\n"
                    "Attendance & Gate-pass Log System with daily reporting\n"
                    "Role-Based Access Control (RBAC) for Admins, Wardens, and Students"
                ),
                "architecture_notes": "Built on Django Model-View-Template (MVT) architecture with a relational MySQL database. Uses custom Django ORM queries with select_related for optimized database hits and WhiteNoise for production static asset delivery.",
                "challenges_solved": "Optimized complex relational database queries across student records, room allocations, and payment logs to achieve sub-50ms response times. Engineered secure CSRF-protected AJAX forms for background updates.",
                "results_outcomes": "Streamlined daily hostel administrative operations, eliminated paper records, and reduced fee calculation errors by 100%.",
            },
            {
                "title": "Library Management System",
                "slug": "library-management-system",
                "category": "system",
                "short_description": "Web-based library operations platform for book indexing, member tracking, issue/return workflow, and availability management.",
                "full_description": "Designed and developed a web-based system to manage library operations, including book records, member information, book issue and return tracking, and availability management. Implemented an organized and user-friendly interface to simplify library tasks and improve data management.",
                "tech_stack": "Python, Django, HTML, CSS, JavaScript, MySQL",
                "is_featured": True,
                "order": 2,
                "meta_title": "Library Management System Django | Lalit Chamadiya",
                "meta_description": "Web-based Library Management System developed using Python, Django, and MySQL by Lalit Chamadiya. Features book indexing, issue/return tracking, and member management.",
                "problem_statement": "Educational institutions require an efficient digital catalog to manage thousands of books, track borrow/return transactions, prevent lost books, and calculate fine dues automatically.",
                "key_features": (
                    "Book Cataloging & Multi-Criteria Search (Title, Author, ISBN, Category)\n"
                    "Member Registration & Card Management for Students & Faculty\n"
                    "Automated Book Issue & Return Workflow with due date calculation\n"
                    "Overdue Fine Calculation & Return Tracker\n"
                    "Real-Time Book Availability Status Indicators\n"
                    "Admin Analytics Dashboard showing most borrowed books and active readers"
                ),
                "architecture_notes": "Designed using Django 5 and MySQL. Built modular views separating catalog management, user accounts, and circulation transactions for clean maintainability.",
                "challenges_solved": "Handled concurrency issues during simultaneous book issue requests by wrapping checkout transactions in database transaction atomic blocks.",
                "results_outcomes": "Reduced checkout processing time per student by 80% and improved inventory accuracy.",
            },
            {
                "title": "New Best & Navkar School Website",
                "slug": "new-best-navkar-school",
                "category": "static",
                "short_description": "Modern responsive static school web portal displaying institutional details, academic programs, facilities, and activities.",
                "full_description": "Designed and developed a responsive static school website to showcase school information, academic programs, facilities, activities, and contact details. Created a clean and user-friendly interface with interactive elements and mobile-responsive layouts using HTML, CSS, and JavaScript.",
                "tech_stack": "HTML, CSS, JavaScript, Bootstrap",
                "is_featured": True,
                "order": 3,
                "meta_title": "New Best & Navkar School Website | Lalit Chamadiya",
                "meta_description": "Modern, responsive educational portal created by Lalit Chamadiya using HTML5, CSS3, JavaScript, and Bootstrap. Optimized for speed, mobile devices, and SEO.",
                "problem_statement": "School administration required a modern, highly responsive web portal to communicate academic curriculum, facilities, admission criteria, and school news effectively to parents and prospective students.",
                "key_features": (
                    "Responsive Mobile-First UI Layout tailored for mobile, tablet, and desktop\n"
                    "Interactive Facility & Campus Photo Showcase\n"
                    "Academic Programs & Admission Guidance Section\n"
                    "Fast-Loading Lightweight CSS & JavaScript Architecture\n"
                    "Contact Form & Google Maps Integration"
                ),
                "architecture_notes": "Engineered with semantic HTML5 elements, CSS flexbox/grid layout, and Bootstrap 5 components. Optimized for fast First Contentful Paint (FCP) and zero cumulative layout shift (CLS).",
                "challenges_solved": "Achieved perfect mobile responsiveness and cross-browser visual consistency while maintaining crisp typography and high contrast accessibility.",
                "results_outcomes": "Delivered a 100% mobile-friendly web portal that elevated the school's digital presence and parent engagement.",
            },
        ]
        for item in projects:
            Project.objects.create(**item)
        self.stdout.write(self.style.SUCCESS("[OK] Projects created"))

        # Achievements
        Achievement.objects.all().delete()
        achievements = [
            {
                "title": "Introduction to SQL - Certificate",
                "issuer": "Online Certification",
                "date_or_year": "2024",
                "description": "Successfully completed a course demonstrating theoretical and practical understanding of relational database management, data query optimization, complex joins, and SQL schema design.",
                "order": 1,
            },
            {
                "title": "Code Solver - Certificate of Participation",
                "issuer": "TechNoble'24 - National Level Techno Fest (Noble University)",
                "date_or_year": "2024",
                "description": "Certificate of Participation in Code Solver at TechNoble'24, a National Level Techno Fest organized by the Faculty of Computer Application, Noble University.",
                "order": 2,
            },
        ]
        for item in achievements:
            Achievement.objects.create(**item)
        self.stdout.write(self.style.SUCCESS("[OK] Achievements created"))

        # Technical Articles for Content Strategy & SEO Authority
        Article.objects.all().delete()
        articles = [
            {
                "title": "Building a Production-Grade Hostel Management System in Django",
                "slug": "building-hostel-management-system-django",
                "meta_title": "Building a Hostel Management System with Django & MySQL | Lalit Chamadiya",
                "meta_description": "Learn how to architect a Hostel Management System in Django and MySQL. Covers room allotment algorithms, fee transaction logs, and role-based access control.",
                "summary": "An in-depth architectural guide on designing a multi-role hostel operations system in Django, handling automated room allocations, payment logs, and alerts.",
                "content": (
                    "Managing student hostels involves complex operational workflows including room allotment logic, capacity verification, "
                    "guardian directory tracking, fee dues status, and gate-pass attendance logging.\n\n"
                    "### Core Database Design\n"
                    "In Django, we structure the core entities into relational models: Student, Room, Allocation, FeePayment, and GatePass. "
                    "By leveraging Django's ORM relationship helpers (ForeignKey, OneToOneField) alongside select_related and prefetch_related, "
                    "we minimize query overhead even under heavy admin dashboard usage.\n\n"
                    "### Automated Allotment Logic\n"
                    "When a student is registered, the system validates room availability in real-time within an atomic transaction. "
                    "This prevents race conditions during high-volume admission periods.\n\n"
                    "### Security and Access Controls\n"
                    "Implementing Role-Based Access Control (RBAC) ensures students only view their respective fee dues and gate passes, "
                    "while wardens and administrators hold elevated privileges to generate reports and send notification alerts."
                ),
                "category": "Django Web Systems",
                "reading_time_minutes": 6,
                "tech_tags": "Python, Django, MySQL, Web Architecture, Systems Design",
                "is_published": True,
            },
            {
                "title": "Optimizing Django ORM Database Queries for High Performance",
                "slug": "optimizing-django-orm-database-queries",
                "meta_title": "Optimizing Django ORM Queries & Database Indexes | Lalit Chamadiya",
                "meta_description": "Technical insights on eliminating N+1 query bottlenecks in Django ORM using select_related, prefetch_related, indexing, and query profiling.",
                "summary": "Practical techniques for reducing database response times in Django applications through query profiling, indexing, and ORM optimization.",
                "content": (
                    "Django's Object-Relational Mapper (ORM) provides an intuitive pythonic interface to SQL databases. However, without "
                    "careful optimization, developers frequently hit N+1 query traps.\n\n"
                    "### 1. Eliminating N+1 Query Problems\n"
                    "Use `select_related` for single-valued relationships (foreign keys, one-to-one) to perform SQL JOINs. Use `prefetch_related` "
                    "for multi-valued relationships (many-to-many, reverse foreign keys).\n\n"
                    "### 2. Database Indexing Strategy\n"
                    "Add `db_index=True` or `indexes` in Meta for fields frequently used in filtering (`filter()`, `order_by()`, `exclude()`).\n\n"
                    "### 3. Measuring Query Performance\n"
                    "Utilize Django Debug Toolbar or `django.db.connection.queries` during development to audit executed SQL queries and latency."
                ),
                "category": "Database & Performance",
                "reading_time_minutes": 5,
                "tech_tags": "Django, ORM, MySQL, SQL Optimization, Python",
                "is_published": True,
            },
            {
                "title": "Essential Security Best Practices for Django Web Applications",
                "slug": "essential-security-best-practices-django",
                "meta_title": "Django Web Application Security Best Practices | Lalit Chamadiya",
                "meta_description": "Guide to hardening Django applications: CSRF protection, SQL injection prevention, XSS mitigation, secure cookies, and HTTP security headers.",
                "summary": "A comprehensive security checklist for Django developers covering CSRF protection, SQL injection defense, security headers, and secret management.",
                "content": (
                    "Django is built with a security-first philosophy, but ensuring production application security requires proper middleware setup "
                    "and developer awareness.\n\n"
                    "### 1. CSRF and XSS Defense\n"
                    "Django's built-in `CsrfViewMiddleware` requires CSRF tokens on all POST requests. For XSS defense, template auto-escaping is enabled by default.\n\n"
                    "### 2. HTTP Security Headers\n"
                    "Configure security headers in `settings.py`:\n"
                    "- `SECURE_BROWSER_XSS_FILTER = True`\n"
                    "- `SECURE_CONTENT_TYPE_NOSNIFF = True`\n"
                    "- `X_FRAME_OPTIONS = 'DENY'`\n"
                    "- `REFERRER_POLICY = 'strict-origin-when-cross-origin'`\n\n"
                    "### 3. Environment Variable Security\n"
                    "Never hardcode `SECRET_KEY` or database credentials in public repositories. Use environment variables via `os.environ` or `python-dotenv`."
                ),
                "category": "Web Security",
                "reading_time_minutes": 4,
                "tech_tags": "Django, Web Security, Python, CSRF, Security Headers",
                "is_published": True,
            },
        ]
        for item in articles:
            Article.objects.create(**item)
        self.stdout.write(self.style.SUCCESS("[OK] Technical articles created"))

        self.stdout.write(self.style.SUCCESS("All portfolio data, projects, and technical articles seeded successfully!"))


