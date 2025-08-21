import logging

from django.db.models import Avg
from django.shortcuts import render, redirect
from django.views.decorators.cache import cache_page, never_cache
from django.core.cache import cache
from Book.models import Booking
from Object.forms import CreateObjForm
from Object.models import CreateObject, Review


def create_object(request):
    if request.method == 'POST':
        form = CreateObjForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('main')
    else:
        form = CreateObjForm()
    return render(request, 'create_obj.html', {'form': form})


def main(request):
    objectt = CreateObject.objects.all()
    ratings = (Review.objects.values('object_name').annotate(avg_rating=Avg('rating')))
    ratings = {item['object_name']: item['avg_rating'] or 0 for item in ratings}
    for obj in objectt:
        obj.avg_rating = round(ratings.get(obj.id))
    print(request.user)

    return render(request, 'main.html', {'object': objectt})


def about(request):
    return render(request, 'about.html')


def contact(request):
    return render(request, 'contact.html')


def search_objects(request):
    query = request.GET.get('q')
    objects = CreateObject.objects.filter(name__contains=query.capitalize())
    ratings = (Review.objects.values('object_name').annotate(avg_rating=Avg('rating')))
    ratings = {item['object_name']: item['avg_rating'] or 0 for item in ratings}
    for obj in objects:
        obj.avg_rating = round(ratings.get(obj.id))
    return render(request, 'search_objects.html', {'objects': objects if len(objects) != 0 else 'No objects found',
                                                   'query': query})


@never_cache
def user_profile(request):
    user = request.user
    bookings = len(Booking.objects.filter(user=user))
    return render(request, 'user_profile.html', {'user': user, 'bookings': bookings})


def filter_objects(request):
    object_type = request.GET.get('type')
    objects = CreateObject.objects.filter(settlement_type=object_type)
    ratings = (Review.objects.values('object_name').annotate(avg_rating=Avg('rating')))
    ratings = {item['object_name']: item['avg_rating'] or 0 for item in ratings}
    for obj in objects:
        obj.avg_rating = round(ratings.get(obj.id))
    return render(request, 'filter_objects.html', {'object': objects if objects else 'No objects found'})
