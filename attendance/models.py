from django.db import models

class Campus(models.Model):
    name = models.CharField(max_length=120)
    timezone = models.CharField(max_length=64, default='Africa/Lagos')
    latitude = models.DecimalField(max_digits=9, decimal_places=6)
    longitude = models.DecimalField(max_digits=9, decimal_places=6)
    radius_m = models.PositiveIntegerField(default=300)

class StudentProfile(models.Model):
    user = models.OneToOneField('auth.User', on_delete=models.CASCADE)
    campus = models.ForeignKey(Campus, on_delete=models.PROTECT)

class AttendanceRecord(models.Model):
    class Status(models.TextChoices):
        PRESENT = 'present', 'Present'
        LATE = 'late', 'Late'
        ABSENT = 'absent', 'Absent'
    class Session(models.TextChoices):
        MORNING = 'morning', 'Morning'
        AFTERNOON = 'afternoon', 'Afternoon'
        EVENING = 'evening', 'Evening'
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE)
    campus = models.ForeignKey(Campus, on_delete=models.PROTECT)
    session_type = models.CharField(max_length=20, choices=Session.choices)
    attendance_date = models.DateField()
    scanned_at = models.DateTimeField()
    status = models.CharField(max_length=20, choices=Status.choices)
    attendance_action = models.CharField(max_length=20)
    latitude = models.DecimalField(max_digits=9, decimal_places=6)
    longitude = models.DecimalField(max_digits=9, decimal_places=6)
    accuracy = models.FloatField()

    class Meta:
        constraints = [models.UniqueConstraint(fields=['student', 'attendance_date', 'session_type'], name='unique_student_checkpoint_day')]
