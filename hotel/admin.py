from django.contrib import admin
from django.utils.html import format_html
from .models import Room, Booking, Service, ContactMessage


@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'price_per_night', 'capacity', 'is_available']
    list_editable = ['is_available']
    list_filter = ['category', 'is_available']


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ['guest_name', 'room', 'check_in', 'check_out', 'status', 'created_at']
    list_editable = ['status']
    list_filter = ['status']
    ordering = ['-created_at']


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ['title', 'icon', 'order']
    list_editable = ['order']


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ['name', 'subject', 'is_read', 'created_at']
    list_filter = ['is_read']
    ordering = ['-created_at']


admin.site.site_header = '🏨 Volcano View Hotel'
