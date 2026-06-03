from django.urls import path

from .views import CourseAPIView,StudentAPIView,StudentRetrieveAPIView

urlpatterns=[
    path('courses/',CourseAPIView.as_view()),
    path('courses/<int:pk>/',CourseAPIView.as_view()),

    path('students/',StudentAPIView.as_view()),
    path('students/course<int:course_id>/',StudentAPIView.as_view()),

    path('students/<int:pk>/',StudentRetrieveAPIView.as_view()),

]