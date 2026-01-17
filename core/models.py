from django.db import models

class Coach(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    img = models.ImageField(upload_to='coaches/', blank=True, null=True)

    def __str__(self):
        return self.name


class Team(models.Model):
    name = models.CharField(max_length=100)
    country = models.CharField(max_length=100)
    logo = models.ImageField(upload_to='logos/', blank=True, null=True)
    coach = models.OneToOneField(Coach, on_delete=models.CASCADE, related_name='team')

    def __str__(self):
        return self.name


class Player(models.Model):
    name = models.CharField(max_length=100)
    number = models.IntegerField()
    position = models.CharField(max_length=50)
    team = models.ForeignKey(Team, on_delete=models.CASCADE, related_name='players')

    def __str__(self):
        return self.name


class Match(models.Model):
    name = models.CharField(max_length=100)
    date = models.DateField()
    time = models.TimeField()
    teams = models.ManyToManyField(Team, related_name='matches')
    count = models.IntegerField()

    def __str__(self):
        return self.name