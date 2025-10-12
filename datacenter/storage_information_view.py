from datacenter.models import Visit
from django.shortcuts import render
from django.utils.timezone import localtime


def storage_information_view(request):
    visits = Visit.objects.filter(leaved_at=None)
    for visit in visits:
        non_closed_visits = [
            {
                'who_entered': visit.passcard,
                'entered_at': localtime(visit.entered_at),
                'duration': visit.get_duration(),
            }
        ]
    context = {
        'non_closed_visits': non_closed_visits,
    }
    return render(request, 'storage_information.html', context)
