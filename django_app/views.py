from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.http import JsonResponse,HttpResponse
import json
import base64
from django.shortcuts import render
import string
import os
from django.shortcuts import redirect
import datetime
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from .models import *


@api_view(['GET'])
def api_check(request):
    return Response({"message": "API is working"}, status=status.HTTP_200_OK)

@api_view(['GET', 'POST'])
def test_api(request):
    if request.method == 'POST':
        print("Post request received")
        return Response({"message": "POST request received"}, status=status.HTTP_200_OK)
    
    if request.method == 'GET':
        print("Get request received")
        return Response({"message": "GET request received"}, status=status.HTTP_200_OK)
        
    return Response({"message": "Please provide a token"}, status=status.HTTP_400_BAD_REQUEST)
