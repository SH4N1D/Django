from django.contrib import admin
from .models import Prediction


@admin.register(Prediction)
class PredictionAdmin(admin.ModelAdmin):
    list_display = ('customer_id', 'result', 'probability', 'contract', 'created_at')
    list_filter = ('result', 'contract', 'internet_service', 'created_at')
    search_fields = ('customer_id',)
    readonly_fields = ('created_at',)
