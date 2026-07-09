from rest_framework import generics
from .stabilizer import (
        BookListSerialize,
        RegisterSerializer
    )
from django.db.models import Q
from .models import BookList
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import (
        IsAuthenticated,
        AllowAny
    )
from rest_framework.pagination import PageNumberPagination
# Create your views here.
 
class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]

class BooksView(APIView):
    def get_permissions(self):
        if self.request.method == "GET":
            return [AllowAny()]
        elif self.request.method == "POST":
            return [IsAuthenticated()]
        return [IsAuthenticated()]
    
    def get(self, request):
        params = request.query_params
        author = params.get('author')
        search = params.get('title')
        ordering = params.get('order')
        book = BookList.objects.all()
        if author:
            try:
                book = BookList.objects.filter(Q(author__icontains=author))
                stabilizer = BookListSerialize(book, many=True)
                return Response(stabilizer.data, status=status.HTTP_200_OK)
            except Exception as e:
                return Response(status=status.HTTP_400_BAD_REQUEST)
        elif search:
            try:
                book = BookList.objects.filter(Q(title__icontains=search))
                stabilizer = BookListSerialize(book, many=True)
                return Response(stabilizer.data, status=status.HTTP_200_OK)
            except Exception as e:
                return Response(status=status.HTTP_400_BAD_REQUEST)
        elif ordering:
            try:
                book = BookList.objects.all().order_by(ordering)
                stabilizer = BookListSerialize(book, many=True)
                return Response(stabilizer.data, status=status.HTTP_200_OK)
            except Exception as e:
                return Response(status=status.HTTP_400_BAD_REQUEST)
        else:
            try:
                paginator = PageNumberPagination()
                paginator.page_size = 20
                page = paginator.paginate_queryset(book, request=request)
                stabilizer = BookListSerialize(page, many=True)
                return paginator.get_paginated_response(stabilizer.data)
            except Exception as e:
                return Response(stabilizer.errors, status=status.HTTP_400_BAD_REQUEST)
    def post(self, request):
        try:
            stabilizer = BookListSerialize(data=request.data)
            if stabilizer.is_valid():
                stabilizer.save()
                return Response(stabilizer.data, status=status.HTTP_201_CREATED)
            return Response(stabilizer.errors, status=status.HTTP_400_BAD_REQUEST)
        
        except Exception as e:
            return Response({'message':'Hello World!'}, stabilizer.errors, status=status.HTTP_400_BAD_REQUEST)

class BookUpdateDelete(APIView):
    permission_classes = [IsAuthenticated]
    def put(self, request, pk):
        try:
            book = BookList.objects.get(pk=pk)
            stabilizer = BookListSerialize(book, data = request.data)
            if stabilizer.is_valid():
                stabilizer.save()
                return Response(stabilizer.data, status=status.HTTP_200_OK)
            return Response(stabilizer.errors, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response(stabilizer.errors, status=status.HTTP_204_NO_CONTENT)
    
    def get(self, request, pk):
        try:
            book = BookList.objects.get(pk=pk)
            stabilizer = BookListSerialize(book)
            return Response(stabilizer.data, status=status.HTTP_200_OK)
        except Exception as e:
            return Response(stabilizer.errors, status=status.HTTP_404_NOT_FOUND)
    
    def patch(self, request, pk):
        try:
            book = BookList.objects.get(pk=pk)
            stabilizer = BookListSerialize(book, data = request.data, partial=True)
            if stabilizer.is_valid():
                stabilizer.save()
                return Response(stabilizer.data, status=status.HTTP_200_OK)
            return Response(stabilizer.errors, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response(stabilizer.errors, status=status.HTTP_204_NO_CONTENT)
    
    def delete(self, request, pk):
        try:
            book = BookList.objects.get(pk=pk)
            book.delete()
            return Response({"message":"Book Deleted Successfuly."})
        except Exception as e:
            return Response({"message":"Data Is Not Found."},status=status.HTTP_404_NOT_FOUND)
        
