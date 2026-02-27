from django.urls import path
from . import views, dashboard_views

urlpatterns = [
    # ── Public Website ────────────────────────────────────────────────────────
    path('', views.home, name='home'),
    path('rooms/', views.rooms_list, name='rooms'),
    path('rooms/<int:pk>/', views.room_detail, name='room_detail'),
    path('rooms/<int:pk>/book/', views.book_room, name='book_room'),
    path('booking/<int:pk>/success/', views.booking_success, name='booking_success'),
    path('services/', views.services_page, name='services'),
    path('contact/', views.contact, name='contact'),
    path('about/', views.about, name='about'),

    # ── Dashboard Auth ────────────────────────────────────────────────────────
    path('login/', dashboard_views.dashboard_login, name='dashboard_login'),
    path('logout/', dashboard_views.dashboard_logout, name='dashboard_logout'),

    # ── Dashboard Pages ───────────────────────────────────────────────────────
    path('dashboard/', dashboard_views.dashboard_home, name='dashboard_home'),

    path('dashboard/bookings/', dashboard_views.dashboard_bookings, name='dashboard_bookings'),
    path('dashboard/bookings/<int:pk>/status/', dashboard_views.dashboard_booking_status, name='dashboard_booking_status'),
    path('dashboard/bookings/<int:pk>/delete/', dashboard_views.dashboard_booking_delete, name='dashboard_booking_delete'),

    path('dashboard/messages/', dashboard_views.dashboard_messages, name='dashboard_messages'),
    path('dashboard/messages/read-all/', dashboard_views.dashboard_messages_read_all, name='dashboard_messages_read_all'),
    path('dashboard/messages/<int:pk>/', dashboard_views.dashboard_message_detail, name='dashboard_message_detail'),
    path('dashboard/messages/<int:pk>/delete/', dashboard_views.dashboard_message_delete, name='dashboard_message_delete'),

    path('dashboard/rooms/', dashboard_views.dashboard_rooms, name='dashboard_rooms'),
    path('dashboard/rooms/add/', dashboard_views.dashboard_room_add, name='dashboard_room_add'),
    path('dashboard/rooms/<int:pk>/edit/', dashboard_views.dashboard_room_edit, name='dashboard_room_edit'),
    path('dashboard/rooms/<int:pk>/toggle/', dashboard_views.dashboard_room_toggle, name='dashboard_room_toggle'),
    path('dashboard/rooms/<int:pk>/delete/', dashboard_views.dashboard_room_delete, name='dashboard_room_delete'),

    path('dashboard/services/', dashboard_views.dashboard_services, name='dashboard_services'),
    path('dashboard/services/add/', dashboard_views.dashboard_service_add, name='dashboard_service_add'),
    path('dashboard/services/<int:pk>/edit/', dashboard_views.dashboard_service_edit, name='dashboard_service_edit'),
    path('dashboard/services/<int:pk>/delete/', dashboard_views.dashboard_service_delete, name='dashboard_service_delete'),
]
