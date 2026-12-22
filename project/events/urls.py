from django.urls import path
from . import views
urlpatterns = [
    path('events/', views.event_list, name='event_list'),
    path('events/create/',views.event_create,name='event_create'),
    path('events/<int:event_id>/',views.event_detail,name='event_detail'),
    path('events/<int:event_id>/register/',views.registration_form,name='registration_form'),
    path('events/<int:event_id>/attendees/',views.attendee_list,name='attendee_list'),
    path('registrations/<int:registration_id>/check-in/',views.attendance,name='attendance'),
    path('mockups/events/',views.event_list_mockup,name='event_list_mockup'),
    path('mockups/events/filter/',views.event_filter_mockup,name='event_filter_mockup'), 

]