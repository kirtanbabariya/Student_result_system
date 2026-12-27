from django.db import models


class Student(models.Model):
    CLASS_CHOICES = [
        ("6", "Class 6"),
        ("7", "Class 7"),
        ("8", "Class 8"),
        ("9", "Class 9"),
        ("10", "Class 10"),
        ("11", "Class 11"),
        ("12", "Class 12"),
    ]

    roll_no = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=100)
    student_class = models.CharField(max_length=5, choices=CLASS_CHOICES, default="10")

    # Marks are stored out of 100 for each subject, matching the
    # typical "5 subject" student-result-system layout.
    english = models.PositiveSmallIntegerField(default=0)
    maths = models.PositiveSmallIntegerField(default=0)
    science = models.PositiveSmallIntegerField(default=0)
    social_science = models.PositiveSmallIntegerField(default=0)
    computer = models.PositiveSmallIntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["roll_no"]

    def __str__(self):
        return f"{self.roll_no} - {self.name}"

    @property
    def total(self):
        return self.english + self.maths + self.science + self.social_science + self.computer

    @property
    def max_total(self):
        return 500

    @property
    def percentage(self):
        return round((self.total / self.max_total) * 100, 2)

    @property
    def grade(self):
        pct = self.percentage
        if pct >= 90:
            return "A+"
        elif pct >= 80:
            return "A"
        elif pct >= 70:
            return "B"
        elif pct >= 60:
            return "C"
        elif pct >= 50:
            return "D"
        elif pct >= 33:
            return "E"
        return "F"

    @property
    def result_status(self):
        subjects = [self.english, self.maths, self.science, self.social_science, self.computer]
        return "PASS" if all(mark >= 33 for mark in subjects) else "FAIL"
