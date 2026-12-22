from django.shortcuts import render
from .models import Event, Category
def event_list(request):
    events = Event.objects.all().order_by('date')
    categories = Category.objects.all()
    category = request.GET.get('category', '')
    if category.isdigit():
        events = events.filter(category_id=int(category))
    context = {'events': events,'categories': categories,'selected_category': category}
    return render(request, 'events/event_list.html', context)
def event_detail(request, event_id):
    return render(request, 'events/event_detail.html')
def registration_form(request, event_id):
    return render(request, 'events/registration_form.html')
def event_create(request):
    return render(request, 'events/event_create.html')
def attendee_list(request, event_id):
    return render(request, 'events/attendee_list.html')
def attendance(request, registration_id):
    return render(request, 'events/attendance.html')
def event_list_mockup(request):
    return render(request, 'events/event_list_mockup.html')
def event_filter_mockup(request):
    return render(request, 'events/event_filter_mockup.html')       

