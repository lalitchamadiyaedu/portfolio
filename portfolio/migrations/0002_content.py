from django.db import migrations

def seed(apps, schema_editor):
    get=lambda name: apps.get_model('portfolio',name).objects.using(schema_editor.connection.alias)
    get('Profile').create(name="Lalit Chamadiya",role="Python & Django Developer",introduction="I build web apps for schools, libraries and student housing in Gujarat, India.",bio="I’m an MCA student at Noble University, where I completed my BCA in 2025. I work on Django APIs, MySQL queries and responsive interfaces.",location="Gujarat, India",email="lalitchamadiya9@gmail.com",phone="+91 93274 31562",github="https://github.com/lalitchamadiya",linkedin="https://www.linkedin.com/in/lalit-chamadiya-652310307/",articles="https://lalitchamadiya.dev/#articles")
    for name in ["Python","Django","REST APIs","MySQL","HTML","CSS","JavaScript","Bootstrap","Figma","Git","GitHub"]:
        get("Skill").create(title=name)
    for title,years in [("Master of Computer Applications","2025–present"),("Bachelor of Computer Applications","2022–2025")]:
        get('Education').create(title=title,institution="Noble University",years=years)
    get('Certificate').create(title='Introduction to SQL',year='2024')
    samples=[None, ['views.py', 'from django.http import JsonResponse\n\ndef room_detail(request, number):\n    room = Room.objects.get(\n        number=number\n    )\n    return JsonResponse({\n        "room": room.number,\n        "beds": room.free_beds\n    })', 'GET /rooms/204/\n\nHTTP 200 OK\nContent-Type: application/json\n\n{\n    "room": 204,\n    "beds": 2\n}'], ['library.sql', 'SELECT title, author\nFROM books\nWHERE available = TRUE\nORDER BY title\nLIMIT 3;', 'Available books\n\nClean Code\n    Robert C. Martin\nFluent Python\n    Luciano Ramalho\nLearning SQL\n    Alan Beaulieu'], ['school.html', '<main>\n  <h1>New Best &amp; Navkar</h1>\n  <nav>\n    <a href="#programs">Programs</a>\n    <a href="#campus">Campus</a>\n  </nav>\n</main>', 'New Best & Navkar\nPrograms   Campus'], ['profile.py', 'class Developer:\n    name = "Lalit Chamadiya"\n    location = "Gujarat, India"\n    stack = [\n        "Python", "Django",\n        "MySQL", "JavaScript"\n    ]\n\nprint(Developer.name)', 'Lalit Chamadiya']]
    for index,(title,label,description) in enumerate([
        ("Hostel Management","Hostel","From assigning a room to checking a fee payment, hostel staff can manage a student’s stay in one place."),
        ("Library Management","Library","Library staff can look up a book, see who borrowed it and update its availability when it comes back."),
        ("New Best & Navkar School","School","A responsive website where families can explore academic programs, campus facilities and activities from their phones.")],1):
        filename,code,output=samples[index]
        get('Project').create(title=title,key_label=label,position=index,technologies="Python · Django · MySQL" if index<3 else "HTML · CSS · JavaScript · Bootstrap",description=description,live_url='https://noblehostel.vercel.app' if index==1 else '',filename=filename,code=code,output=output)

class Migration(migrations.Migration):
    dependencies=[('portfolio','0001_initial')]
    operations=[migrations.RunPython(seed,migrations.RunPython.noop)]
