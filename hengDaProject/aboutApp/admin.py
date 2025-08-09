from django.contrib import admin
from .models import Award


class AwardAdmin(admin.ModelAdmin):
    style_fields = {'description', 'photo'}


admin.site.register(Award, AwardAdmin)
