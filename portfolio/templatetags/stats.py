from django import template
from portfolio.models import Project,Skill,Message
register=template.Library()
@register.simple_tag
def studio_counts():
    return {'Published projects':Project.objects.filter(published=True).count(),'Published skills':Skill.objects.filter(published=True).count(),'Unread messages':Message.objects.filter(read=False).count()}
