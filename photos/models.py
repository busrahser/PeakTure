from django.db import models
from django.contrib.gis.db import models as gis_models

class Photo(models.Model):
    
    class LocationPrivacy(models.TextChoices):
        EXACT = "exact", "Tam Konum" 
        APPROXIMATE = "approximate", "Yaklaşık Konum"
        HIDDEN = "hidden", "Gizli"
    
    exact_location = gis_models.PointField(
        geography=True, 
        verbose_name ="Tam konum (gizli)",
    )
    
    public_location = gis_models.PointField(
        geography=True, 
        verbose_name ="Herkese açık konum",
    )

    location_privacy = models.CharField(
        max_length=20,
        choices=LocationPrivacy.choices,
        default=LocationPrivacy.APPROXIMATE,
    )

    image = models.ImageField(upload_to="photos/")
    title = models.CharField(max_length=200, blank=True)

    camera_make = models.CharField(max_length=100, blank=True)
    camera_model = models.CharField(max_length=100, blank=True)
    lens = models.CharField(max_length=100, blank=True)
    aperture = models.CharField(max_length=50, blank=True)
    shutter_speed = models.CharField(max_length=50, blank=True)
    iso = models.PositiveIntegerField(null=True, blank=True)

    taken_at = models.DateTimeField(null=True, blank=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title or f"Photo {self.pk}"

    
    