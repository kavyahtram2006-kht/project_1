from django.contrib import admin
from .models import Crop, Farmer, Sale

@admin.register(Crop)
class CropAdmin(admin.ModelAdmin):
    list_display = ('name', 'season', 'months')
    search_fields = ('name', 'season')

@admin.register(Farmer)
class FarmerAdmin(admin.ModelAdmin):
    list_display = ('get_name', 'phone', 'rtc', 'created_at')
    search_fields = ('user__first_name', 'phone', 'rtc')

    def get_name(self, obj):
        return obj.user.first_name
    get_name.short_description = 'Name'

@admin.register(Sale)
class SaleAdmin(admin.ModelAdmin):
    list_display = ('crop', 'quantity', 'location', 'created_at')
    list_filter = ('crop', 'created_at')
    search_fields = ('crop', 'location')
