from rest_framework import serializers
from .models import Course,Student


class CourseSerializer(serializers.Serializer):
    id=serializers.IntegerField(read_only=True)
    name=serializers.CharField(max_length=255,required=True)


class StudentSerializer(serializers.ModelSerializer):
    course_write=serializers.ChoiceField(choices=Course.objects.all(),write_only=True)

    class Meta:
        model=Student
        fields='__all__'
        depth=1

    def create(self, validated_data):
        course_write=validated_data.pop("course_write")
        student=Student.objects.create(course=course_write,**validated_data)
        student.save()
        return student

    def update(self, instance, validated_data):
        instance.course=validated_data.pop("course_write") or instance.course
        for attr,value in validated_data.items():
            setattr(instance,attr,value)
        instance.save()
        return instance


