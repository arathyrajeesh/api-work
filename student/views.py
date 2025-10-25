from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .serializers import StudentSerializer
from .models import Student

@api_view(['GET'])
def all_students(request):
    student = Student.objects.all()                  
    serializer = StudentSerializer(student, many=True) 
    return Response(serializer.data)

@api_view(['POST'])
def add_student(request):
    is_many = isinstance(request.data, list)
    serializer = StudentSerializer(data=request.data,many=is_many)  
    if serializer.is_valid():                            
        serializer.save()                                
        return Response(serializer.data)
    return Response(serializer.errors)


@api_view(['PUT'])
def update_student(request, id):
    try:
        student = Student.objects.get(id=id)
    except Student.DoesNotExist:
        return Response({'error': 'Student not found'})
    
    serializer = StudentSerializer(student, data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors)

@api_view(['DELETE'])
def delete_student(request, id):
    try:
        student = Student.objects.get(id=id)
    except Student.DoesNotExist:
        return Response({'error': 'Student not found'})
    
    student.delete()
    return Response({'message': 'Student deleted successfully'})
