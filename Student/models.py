from django.db import models

# Create your models here.

class Student(models.Model):
    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)
    number_student_id = models.CharField(max_length=15, unique=True)
    email = models.EmailField(unique=True)
    library_card = models.OneToOneField("LibraryCard", on_delete=models.CASCADE, null=True, blank=True, related_name="student")


    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.number_student_id})"
    
class Group(models.Model):
    name = models.CharField(max_length=50)
    students = models.ManyToManyField(Student, related_name='groups')

    def __str__(self):
        return self.name

class LibraryCard(models.Model):
    id = models.AutoField(primary_key=True)
    card_number = models.CharField(max_length=50, unique=True) 
    issued_date = models.DateField()
    expiry_date = models.DateField(null=True, blank=True)
    price = models.FloatField(default=0.0)

    def __str__(self):
        return f"LibraryCard {self.card_number}"
    

class Literature(models.Model):
    id = models.AutoField(primary_key=True)
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    published_date = models.DateField()

    def __str__(self):
        return self.title

class GetBook(models.Model):
    id = models.AutoField(primary_key=True)
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='borrowed_books')
    literature = models.ForeignKey(Literature, on_delete=models.CASCADE)
    give_date = models.DateField(auto_now_add=True)
    return_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"{self.student} взяв {self.literature.title} коли {self.give_date}"