from django.db import models

class CourseManager(models.Manager):
    def basic_validator(self, postData):
        errors = {}
        if len(postData['name']) <= 5:
            errors['name'] = 'name should be at least 5 charcters'
        if len(postData['text']) < 15:
            errors['text'] = 'description at least should be 15 charcters'
        return errors


class Course(models.Model):
    Name = models.CharField(max_length=100)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    objects = CourseManager()
    
def get_all_courses():
    return Course.objects.all()

def create_course(name, desc):
    return Course.objects.create(Name = name, description = desc)

def remove(course_id):
    return Course.objects.delete(id = course_id)


def getcours(course_id):
    return Course.objects.get(id=course_id)
    