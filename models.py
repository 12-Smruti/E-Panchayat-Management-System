from django.db import models


class Member(models.Model):
    mobile = models.TextField(primary_key=True)
    name = models.TextField()
    designation = models.TextField()
    email = models.TextField()
    password = models.TextField()

    class Meta:
        db_table = 'tblMember'


class Villager(models.Model):
    mobile = models.TextField(primary_key=True)
    name = models.TextField()
    address = models.TextField()
    password = models.TextField()

    class Meta:
        db_table = 'tblVillager'


class Complaint(models.Model):
    id = models.TextField(primary_key=True)
    mobile = models.TextField()
    name = models.TextField()
    address = models.TextField()
    complaints = models.TextField()
    feedback = models.TextField()
    mmobile = models.TextField()
    mname = models.TextField()

    class Meta:
        db_table = 'tblComplaint'


class BirthCertificate(models.Model):
    id = models.TextField(primary_key=True)
    mobile = models.TextField()
    name = models.TextField()
    address = models.TextField()
    bname = models.TextField()
    bdate = models.TextField()
    bgender = models.TextField()
    mname = models.TextField()
    fname = models.TextField()
    bplace = models.TextField()
    bstatus = models.PositiveSmallIntegerField()

    class Meta:
        db_table = 'tblBirthCertificate'


class DeathCertificate(models.Model):
    id = models.TextField(primary_key=True)
    mobile = models.TextField()
    name = models.TextField()
    address = models.TextField()
    dname = models.TextField()
    ddate = models.TextField()
    dgender = models.TextField()
    dage = models.PositiveSmallIntegerField()
    dplace = models.TextField()
    dcause = models.TextField()
    dstatus = models.PositiveSmallIntegerField()

    class Meta:
        db_table = 'tblDeathCertificate'
