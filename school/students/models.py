from django.db import models

DOG_IMAGE_CHOICES = [
    ('Dog (1).jpg', 'Dog 1'),
    ('Dog (2).jpg', 'Dog 2'),
    ('Dog (3).jpg', 'Dog 3'),
    ('Dog (4).jpg', 'Dog 4'),
]

VACCINATION_STATUS_CHOICES = [
    ('up_to_date', 'Up to Date'),
    ('due', 'Due'),
    ('unknown', 'Unknown'),
]

ADOPTION_STATUS_CHOICES = [
    ('available', 'Available'),
    ('adopted', 'Adopted'),
    ('pending', 'Pending'),
]

SEX_CHOICES = [
    ('male', 'Male'),
    ('female', 'Female'),
    ('unknown', 'Unknown'),
]

class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    breed = models.CharField(max_length=80, blank=True)
    description = models.TextField(blank=True)
    vaccination_status = models.CharField(max_length=20, choices=VACCINATION_STATUS_CHOICES, default='unknown')
    adoption_status = models.CharField(max_length=20, choices=ADOPTION_STATUS_CHOICES, default='available')
    sex = models.CharField(max_length=10, choices=SEX_CHOICES, default='unknown')
    photo = models.CharField(max_length=255, choices=DOG_IMAGE_CHOICES, default='Dog (1).jpg')
    custom_photo = models.ImageField(upload_to='dog_photos/', blank=True, null=True)

    def __str__(self):
        return self.name

    @property
    def photo_url(self):
        if self.custom_photo:
            return self.custom_photo.url
        if self.photo:
            return f"/static/{self.photo}"
        return ''
