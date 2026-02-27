import logging
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from django.template.loader import render_to_string
from .models import Room, Booking, Service, ContactMessage
from .forms import BookingForm, ContactForm

logger = logging.getLogger(__name__)

DESTINATIONS = [
    'Gorilla Trekking', 'Lake Kivu', 'Kigali City',
    'Nyungwe Forest', 'Akagera Park', 'Volcanoes N.P',
]


def _notify_admin(subject, template, context):
    """Send email notification to admin. Silently logs errors."""
    try:
        body = render_to_string(template, context)
        send_mail(subject, body, settings.DEFAULT_FROM_EMAIL,
                  [settings.ADMIN_NOTIFICATION_EMAIL], fail_silently=False)
    except Exception as e:
        logger.error(f"Admin email failed: {e}")


# ─── PAGES ───────────────────────────────────────────────────────────────────

def home(request):
    return render(request, 'hotel/home.html', {
        'rooms': Room.objects.filter(is_available=True)[:3],
        'services': Service.objects.all(),
        'destinations': DESTINATIONS,
        'default_icons': ['map-marked-alt', 'car', 'person-hiking'],
    })


def rooms_list(request):
    return render(request, 'hotel/rooms.html', {
        'rooms': Room.objects.filter(is_available=True),
    })


def room_detail(request, pk):
    room = get_object_or_404(Room, pk=pk)
    return render(request, 'hotel/room_detail.html', {'room': room})


def book_room(request, pk):
    room = get_object_or_404(Room, pk=pk, is_available=True)
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.room = room
            booking.save()
            _notify_admin(
                f'🏨 New Booking – {booking.guest_name}',
                'hotel/emails/booking_notification.txt',
                {'booking': booking},
            )
            try:
                guest_body = render_to_string(
                    'hotel/emails/booking_confirmation.txt', {'booking': booking})
                send_mail('Booking Confirmed – Volcano View Hotel',
                          guest_body, settings.DEFAULT_FROM_EMAIL,
                          [booking.guest_email], fail_silently=True)
            except Exception:
                pass
            messages.success(request, 'Booking received! We will contact you shortly.')
            return redirect('booking_success', pk=booking.pk)
    else:
        form = BookingForm()
    return render(request, 'hotel/book_room.html', {'room': room, 'form': form})


def booking_success(request, pk):
    booking = get_object_or_404(Booking, pk=pk)
    return render(request, 'hotel/booking_success.html', {'booking': booking})


def services_page(request):
    return render(request, 'hotel/services.html', {
        'services': Service.objects.all(),
    })


def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            msg = form.save()
            _notify_admin(
                f'📩 New Message – {msg.name}',
                'hotel/emails/contact_notification.txt',
                {'msg': msg},
            )
            messages.success(request, 'Message sent! We will get back to you soon.')
            return redirect('contact')
    else:
        form = ContactForm()
    return render(request, 'hotel/contact.html', {'form': form})


def about(request):
    return render(request, 'hotel/about.html')
