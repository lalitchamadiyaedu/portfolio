from django.contrib import admin
from .models import Profile, Project, Skill, Education, Certificate, Message

admin.site.site_header='Lalit Studio · Portfolio'
admin.site.site_title='Portfolio'
admin.site.index_title='Dashboard'
@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    def has_add_permission(self,request):
        return not Profile.objects.exists() and super().has_add_permission(request)
    def has_delete_permission(self,request,obj=None): return False

@admin.register(Project,Skill,Education,Certificate)
class ContentAdmin(admin.ModelAdmin):
    list_display=['title','position','published']
    list_editable=['position','published']
    list_filter=['published']
    search_fields=['title']
    save_on_top=True
    def get_list_display(self,request):
        return ['title','proficiency','position','published'] if self.model==Skill else self.list_display

@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display=['name','email','received','read']
    list_editable=['read']
    readonly_fields=['name','email','received','message']
    list_filter=['read','received']
    search_fields=['name','email','message']
    def has_add_permission(self,request): return False
