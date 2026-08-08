from django.core.management.base import BaseCommand
from portfolio.models import Profile, Education, Skill, Project, Achievement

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

        self.stdout.write(self.style.SUCCESS("All initial resume portfolio data seeded successfully!"))

