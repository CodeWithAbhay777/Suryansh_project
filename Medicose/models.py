from django.db import models
from django.core.validators import RegexValidator
from django.contrib.auth.models import User
class Detail(models.Model):
 # Basic Details
    name = models.CharField(max_length=255)
    husband_name = models.CharField(max_length=255)
    phone = models.CharField(max_length=15)
    alt_phone = models.CharField(max_length=15, blank=True, null=True)
    email = models.EmailField(unique=True)

    # Medical Information
    medical_conditions = models.TextField(blank=True, null=True)
    preferred_hospital = models.CharField(max_length=255, blank=True, null=True)
    
    DELIVERY_CHOICES = [
        ('natural', 'Natural Birth'),
        ('c-section', 'C-Section'),
        ('not_sure', 'Not Sure'),
    ]
    delivery_preference = models.CharField(max_length=20, choices=DELIVERY_CHOICES, default='not_sure')

    allergies = models.TextField(blank=True, null=True)
    no_of_childs = models.CharField(max_length=3,default="0")
    surgury_choices=[('yes',"YES"),
                     ('no',"NO")]
    surgury = models.CharField(max_length=5,choices=surgury_choices, default="")
    height = models.CharField(max_length=6,default="0")
    age = models.CharField(max_length=2,default="0")
    # Timestamp
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name  


from django.db import models

class records(models.Model):
    # Basic Pregnancy Details
    bloodGroup = models.CharField(max_length=10)
    lmp = models.DateField()  # Last Menstrual Period
    edd = models.DateField(blank=True, null=True)  # Estimated Due Date

    # Sugar levels for three trimesters
    sugar1 = models.CharField(max_length=10, blank=True, null=True)
    sugar2 = models.CharField(max_length=10, blank=True, null=True)
    sugar3 = models.CharField(max_length=10, blank=True, null=True)

    # Blood pressure levels
    bp1 = models.CharField(max_length=10, blank=True, null=True)
    bp2 = models.CharField(max_length=10, blank=True, null=True)
    bp3 = models.CharField(max_length=10, blank=True, null=True)

    # Hemoglobin levels
    hb1 = models.CharField(max_length=10, blank=True, null=True)
    hb2 = models.CharField(max_length=10, blank=True, null=True)
    hb3 = models.CharField(max_length=10, blank=True, null=True)

    # Weight tracking
    weight1 = models.CharField(max_length=7,blank=True, null=True)
    weight2 = models.CharField(max_length=7,blank=True, null=True)
    weight3 = models.CharField(max_length=7,blank=True, null=True)

    # TFT levels
    tft1 = models.CharField(max_length=10, blank=True, null=True)
    tft2 = models.CharField(max_length=10, blank=True, null=True)
    tft3 = models.CharField(max_length=10, blank=True, null=True)

    # Vaccinations
    tt_vaccine = models.BooleanField(default=False)
    influenza_vaccine = models.BooleanField(default=False)
    tdap_vaccine = models.BooleanField(default=False)

    # UTR Files (File Uploads)
    utr1 = models.FileField(upload_to="utr_reports/", blank=True, null=True)
    utr2 = models.FileField(upload_to="utr_reports/", blank=True, null=True)
    utr3 = models.FileField(upload_to="utr_reports/", blank=True, null=True)

    # Sonography reports (File Uploads)
    sonography1 = models.FileField(upload_to="sonography_reports/", blank=True, null=True)
    sonography2 = models.FileField(upload_to="sonography_reports/", blank=True, null=True)
    sonography3 = models.FileField(upload_to="sonography_reports/", blank=True, null=True)
    sonography4 = models.FileField(upload_to="sonography_reports/", blank=True, null=True)

    # Infection Details
    infection = models.TextField(blank=True, null=True)

    # Timestamp
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Pregnancy Record"
    



#doctors____________
class doctor(models.Model):
    name= models.CharField(max_length=200)
    hospital= models.CharField(max_length=300)
    email= models.EmailField(max_length=300)
    phone= models.CharField(max_length=20)
    available_days = models.CharField(max_length=100)
    available_time = models.CharField(max_length=100)
    specialty = models.CharField(max_length=100)
    image = models.ImageField(upload_to='doctor_images/')

    def __str__(self):
        return super().__str__()
    

    
class profile(models.Model):
    first_name= models.CharField(max_length=155)
    last_name = models.CharField(max_length=155)
    phone = models.CharField(max_length=15)
    address = models.TextField()
    photo = models.ImageField(upload_to='profile_photos/', blank=True, null=True)

    LANGUAGE_CHOICES = [
        ('en', 'English'),
        ('hi', 'Hindi'),
        ('es', 'Spanish'),
        ('fr', 'French'),
    ]
    language = models.CharField(max_length=10, choices=LANGUAGE_CHOICES, default='en')

    def __str__(self):
        return f"{self.first_name}'s Profile"
    