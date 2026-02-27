from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import Room, Booking, Service, ContactMessage
from .forms import RoomForm, ServiceForm


# ─── HELPERS ─────────────────────────────────────────────────────────────────

def _base_ctx():
    return {
        'pending_bookings_count': Booking.objects.filter(status='pending').count(),
        'unread_messages_count': ContactMessage.objects.filter(is_read=False).count(),
    }


LOGIN_URL = 'dashboard_login'


# ─── AUTH ─────────────────────────────────────────────────────────────────────

def dashboard_login(request):
    if request.user.is_authenticated:
        return redirect('dashboard_home')
    error = None
    if request.method == 'POST':
        user = authenticate(request,
                            username=request.POST.get('username', '').strip(),
                            password=request.POST.get('password', ''))
        if user is not None and user.is_staff:
            login(request, user)
            return redirect(request.GET.get('next', 'dashboard_home'))
        error = 'Invalid credentials or insufficient permissions.'
    return render(request, 'hotel/dashboard/login.html', {'error': error})


def dashboard_logout(request):
    logout(request)
    return redirect('dashboard_login')


# ─── OVERVIEW ─────────────────────────────────────────────────────────────────

@login_required(login_url=LOGIN_URL)
def dashboard_home(request):
    ctx = _base_ctx()
    ctx.update({
        'total_bookings': Booking.objects.count(),
        'pending_bookings': Booking.objects.filter(status='pending').count(),
        'confirmed_bookings': Booking.objects.filter(status='confirmed').count(),
        'unread_messages': ContactMessage.objects.filter(is_read=False).count(),
        'available_rooms': Room.objects.filter(is_available=True).count(),
        'total_rooms': Room.objects.count(),
        'recent_bookings': Booking.objects.select_related('room').order_by('-created_at')[:8],
        'recent_messages': ContactMessage.objects.order_by('-created_at')[:6],
    })
    return render(request, 'hotel/dashboard/home.html', ctx)


# ─── BOOKINGS ─────────────────────────────────────────────────────────────────

@login_required(login_url=LOGIN_URL)
def dashboard_bookings(request):
    qs = Booking.objects.select_related('room').order_by('-created_at')
    q = request.GET.get('q', '').strip()
    status_filter = request.GET.get('status', '')
    if q:
        qs = qs.filter(Q(guest_name__icontains=q) | Q(guest_email__icontains=q) | Q(guest_phone__icontains=q))
    if status_filter:
        qs = qs.filter(status=status_filter)
    ctx = _base_ctx()
    ctx.update({'bookings': qs, 'q': q, 'status_filter': status_filter})
    return render(request, 'hotel/dashboard/bookings.html', ctx)


@login_required(login_url=LOGIN_URL)
def dashboard_booking_status(request, pk):
    if request.method == 'POST':
        booking = get_object_or_404(Booking, pk=pk)
        new_status = request.POST.get('status')
        if new_status in dict(Booking.STATUS_CHOICES):
            booking.status = new_status
            booking.save()
            messages.success(request, f'Booking #{pk} marked as {booking.get_status_display()}.')
    return redirect('dashboard_bookings')


@login_required(login_url=LOGIN_URL)
def dashboard_booking_delete(request, pk):
    if request.method == 'POST':
        get_object_or_404(Booking, pk=pk).delete()
        messages.success(request, f'Booking #{pk} deleted.')
    return redirect('dashboard_bookings')


# ─── MESSAGES ─────────────────────────────────────────────────────────────────

@login_required(login_url=LOGIN_URL)
def dashboard_messages(request):
    msgs = ContactMessage.objects.order_by('-created_at')
    ctx = _base_ctx()
    ctx.update({'messages_list': msgs, 'unread_count': msgs.filter(is_read=False).count()})
    return render(request, 'hotel/dashboard/messages.html', ctx)


@login_required(login_url=LOGIN_URL)
def dashboard_message_detail(request, pk):
    msg = get_object_or_404(ContactMessage, pk=pk)
    if not msg.is_read:
        msg.is_read = True
        msg.save()
    ctx = _base_ctx()
    ctx['msg'] = msg
    return render(request, 'hotel/dashboard/message_detail.html', ctx)


@login_required(login_url=LOGIN_URL)
def dashboard_message_delete(request, pk):
    if request.method == 'POST':
        get_object_or_404(ContactMessage, pk=pk).delete()
        messages.success(request, 'Message deleted.')
    return redirect('dashboard_messages')


@login_required(login_url=LOGIN_URL)
def dashboard_messages_read_all(request):
    if request.method == 'POST':
        ContactMessage.objects.filter(is_read=False).update(is_read=True)
        messages.success(request, 'All messages marked as read.')
    return redirect('dashboard_messages')


# ─── ROOMS ────────────────────────────────────────────────────────────────────

@login_required(login_url=LOGIN_URL)
def dashboard_rooms(request):
    ctx = _base_ctx()
    ctx['rooms'] = Room.objects.prefetch_related('bookings').order_by('name')
    return render(request, 'hotel/dashboard/rooms.html', ctx)


@login_required(login_url=LOGIN_URL)
def dashboard_room_add(request):
    form = RoomForm(request.POST or None, request.FILES or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Room added successfully!')
        return redirect('dashboard_rooms')
    ctx = _base_ctx()
    ctx['form'] = form
    return render(request, 'hotel/dashboard/room_form.html', ctx)


@login_required(login_url=LOGIN_URL)
def dashboard_room_edit(request, pk):
    room = get_object_or_404(Room, pk=pk)
    form = RoomForm(request.POST or None, request.FILES or None, instance=room)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, f'{room.name} updated!')
        return redirect('dashboard_rooms')
    ctx = _base_ctx()
    ctx.update({'form': form, 'room': room})
    return render(request, 'hotel/dashboard/room_form.html', ctx)


@login_required(login_url=LOGIN_URL)
def dashboard_room_toggle(request, pk):
    if request.method == 'POST':
        room = get_object_or_404(Room, pk=pk)
        room.is_available = not room.is_available
        room.save()
        state = 'enabled' if room.is_available else 'disabled'
        messages.success(request, f'{room.name} {state}.')
    return redirect('dashboard_rooms')


@login_required(login_url=LOGIN_URL)
def dashboard_room_delete(request, pk):
    if request.method == 'POST':
        room = get_object_or_404(Room, pk=pk)
        name = room.name
        room.delete()
        messages.success(request, f'{name} deleted.')
    return redirect('dashboard_rooms')


# ─── SERVICES ─────────────────────────────────────────────────────────────────

@login_required(login_url=LOGIN_URL)
def dashboard_services(request):
    ctx = _base_ctx()
    ctx['services'] = Service.objects.order_by('order')
    return render(request, 'hotel/dashboard/services.html', ctx)


@login_required(login_url=LOGIN_URL)
def dashboard_service_add(request):
    form = ServiceForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Service added!')
        return redirect('dashboard_services')
    ctx = _base_ctx()
    ctx['form'] = form
    return render(request, 'hotel/dashboard/service_form.html', ctx)


@login_required(login_url=LOGIN_URL)
def dashboard_service_edit(request, pk):
    service = get_object_or_404(Service, pk=pk)
    form = ServiceForm(request.POST or None, instance=service)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Service updated!')
        return redirect('dashboard_services')
    ctx = _base_ctx()
    ctx.update({'form': form, 'service': service})
    return render(request, 'hotel/dashboard/service_form.html', ctx)


@login_required(login_url=LOGIN_URL)
def dashboard_service_delete(request, pk):
    if request.method == 'POST':
        get_object_or_404(Service, pk=pk).delete()
        messages.success(request, 'Service deleted.')
    return redirect('dashboard_services')
