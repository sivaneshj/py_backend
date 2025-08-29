
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import mall_users
from .serializer import UserSerializer
# Create your views here.

@api_view(['GET'])
def get_users(req):
    users = mall_users.objects.all()
    serialzedData = UserSerializer(users, many=True).data
    return Response(serialzedData)

@api_view(['POST'])
def create_user(req):
    data = req.data
    if mall_users.objects.filter(userName = data.get('userName')).exists():
        return Response("User already Exist...",status=status.HTTP_409_CONFLICT)
    
    serializer = UserSerializer(data=data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data,status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status = status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
def user_login(req):
    try:
        user = mall_users.objects.get(userName = req.data.get('userName'))
        if(user.password == req.data.get('password')):
            serializer = UserSerializer(user).data
            return Response(serializer,status=status.HTTP_200_OK)
        else:
            return Response("Invalid userName or password",status=status.HTTP_401_UNAUTHORIZED)
    except mall_users.DoesNotExist:
        return Response("User not exist",status=status.HTTP_404_NOT_FOUND)

@api_view(['PUT','DELETE'])
def user_detail(req, name):
    try:
        user = mall_users.objects.get(userName=name)
    except mall_users.DoesNotExist:
        return Response("User Not Exist",status=status.HTTP_404_NOT_FOUND)
    if req.method == 'DELETE':
        user.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    elif req.method == 'PUT':
        data = req.data
        serializer = UserSerializer(user,data=data,partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)