from rest_framework.generics import get_object_or_404
from rest_framework.views import APIView
from rest_framework.request import Request
from rest_framework.response import Response
from .serializers import CourseSerializer, StudentSerializer
from .models import Course,Student
from rest_framework import status
from rest_framework.generics import ListCreateAPIView,RetrieveUpdateDestroyAPIView


class CourseAPIView(APIView):
    def get(self, request: Request, pk: int = None):
        if not pk:
            courses = Student.objects.all()
            return Response(StudentSerializer(courses, many=True).data)
        else:
            course = get_object_or_404(Student, pk=pk)
            return Response(StudentSerializer(course).data)

    def post(self, request: Request, pk: int=None):
        if pk:
            return Response({'message': 'Method Not Post Allowed'}, status=405)
        serializer= StudentSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        course = Student.objects.create(
            **serializer.validated_data.get,
        )
        return Response(StudentSerializer(course).data)

    def put(self, request: Request, pk: int=None):
        if pk:
            course =get_object_or_404(Student, pk=pk)
            serializer = StudentSerializer(instance=course, data=request.data)
            serializer.is_valid(raise_exception=True)

            course.name = serializer.validated_data.get('name', course.name)
            course.save()
            return Response(StudentSerializer(course).data)
        else:
            return Response({'message': 'Method Not Post Allowed'}, status=status.HTTP_405_METHOD_NOT_ALLOWED)

    def delete(self, request: Request, pk: int=None):
        if  not pk:
            return Response({'message': 'Method Not Post Allowed'}, status=status.HTTP_405_METHOD_NOT_ALLOWED)
        if pk:
            course = get_object_or_404(Student, pk=pk)
            course.delete()
            return Response({'message': "Student delete succesfull"}, status=status.HTTP_204_NO_CONTENT)


class StudentAPIView(ListCreateAPIView):
    # queryset = Student.objects.all()
    # serializer_class = StudentSerializer

    def get_queryset(self):
        course_id=self.kwargs.get("course_id")
        if course_id:
            return Student.objects.filter(course_id=course_id)
        return Student.objects.all()

    def get_serializer_class(self):
        if self.request.user.is_staff:
            return StudentSerializer
        return StudentSerializer



class StudentRetrieveAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    lookup_field = 'pk'
    lookup_url_kwarg =None
