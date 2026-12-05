from django.contrib import admin
from .models import Drug, DrugInteraction
from django.template.defaultfilters import truncatechars
# Register your models here.


@admin.register(Drug)
class DrugAdmin(admin.ModelAdmin):
    list_display = ('ddinter_id', 'name')
    search_fields = ('ddinter_id', 'name')

@admin.register(DrugInteraction)
class DrugInteractionAdmin(admin.ModelAdmin):
    list_display = ('drug_a', 'drug_b', 'short_level')
    search_fields = ('drug_a', 'drug_b')

    @admin.display(description='Interaction Level')
    def short_level(self, obj):
        text = obj.level.split('|')[-1].strip() if obj.level else ''
        return truncatechars(text, 60)
