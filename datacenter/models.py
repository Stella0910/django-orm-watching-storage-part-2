from django.db import models
from django.utils.timezone import localtime


class Passcard(models.Model):
    is_active = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now=True)
    passcode = models.CharField(max_length=200, unique=True)
    owner_name = models.CharField(max_length=255)

    def __str__(self):
        if self.is_active:
            return self.owner_name
        return f'{self.owner_name} (inactive)'


class Visit(models.Model):
    created_at = models.DateTimeField(auto_now=True)
    passcard = models.ForeignKey(Passcard, on_delete=models.CASCADE)
    entered_at = models.DateTimeField()
    leaved_at = models.DateTimeField(null=True)

    def __str__(self):
        return '{user} entered at {entered} {leaved}'.format(
            user=self.passcard.owner_name,
            entered=self.entered_at,
            leaved=(
                f'leaved at {self.leaved_at}'
                if self.leaved_at else 'not leaved'
            )
        )

    def get_duration(self):
        entry_time = self.entered_at
        if self.leaved_at==None:
            duration_with_milliseconds = localtime() - localtime(entry_time)
            duration_of_visit = str(duration_with_milliseconds).split('.')[0]
        else:
            exit_time = self.leaved_at
            duration_of_visit = exit_time - entry_time
        return duration_of_visit

    def is_long(self, minutes=60):
        seconds = minutes * 60
        duration_in_seconds = int(self.get_duration().total_seconds())
        if duration_in_seconds < seconds:
            return False
        else:
            return True
