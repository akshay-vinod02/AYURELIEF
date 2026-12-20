from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class Disease(models.Model):
    name = models.CharField(max_length=255, unique=True)
    description = models.TextField()
    symptoms = models.TextField()

    def __str__(self):
        return self.name

class Remedy(models.Model):
    disease = models.ForeignKey(Disease, on_delete=models.CASCADE, related_name='remedies', null=True)
    remedy_name = models.CharField(max_length=255, null=True)
    ingredients = models.TextField(null=True)
    instructions = models.TextField(null=True)
    image_url = models.URLField(max_length=500, blank=True, null=True)

    def __str__(self):
        return self.remedy_name or f"Unnamed Remedy (#{self.pk})"

class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Message from {self.name} at {self.created_at.strftime('%Y-%m-%d %H:%M')}"

class DoshaTest(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    vata_score = models.IntegerField(default=0)
    pitta_score = models.IntegerField(default=0)
    kapha_score = models.IntegerField(default=0)
    result = models.CharField(max_length=10, blank=True, null=True)
    last_updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.username}'s Dosha Test Result: {self.result}"
class DoshaQuestion(models.Model):
    question_text = models.TextField()
    order = models.PositiveIntegerField(default=0)  # <-- add this


    def __str__(self):
        return self.question_text

class DoshaOption(models.Model):
    question = models.ForeignKey(DoshaQuestion, related_name='choices', on_delete=models.CASCADE)
    option_text = models.CharField(max_length=255)
    dosha = models.CharField(
        max_length=10,
        choices=[('vata', 'Vata'), ('pitta', 'Pitta'), ('kapha', 'Kapha')]
    )

    def __str__(self):
        return self.option_text

class Feedback(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    rating = models.IntegerField()
    comments = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Feedback from {self.name}"

class UserActivityLog(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    activity_type = models.CharField(max_length=50)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.activity_type} at {self.timestamp}"

