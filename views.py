from django.shortcuts import render
from .models import Gadget
from .serializers import GadgetSerializer
from rest_framework.decorators import api_view
from rest_framework.response import Response


# Create your views here.

@api_view(['GET'])
def gadgets_list(request):
    gadgets = Gadget.objects.all()
    serializer = GadgetSerializer(gadgets, many=True) 
    return Response(serializer.data)



@api_view(['GET'])
def gadgets_detail(request, pk):
    gadget = Gadget.objects.get(pk=pk)
    serializer = GadgetSerializer(gadget)
    return Response(serializer.data)


@api_view(['POST'])
def gadgets_create(request):
    gadget = GadgetSerializer(data=request.data)
    if gadget.is_valid():
        gadget.save()
        return Response(gadget.data)
    return Response(gadget.errors, status={'massage': 'malumot kiritishda hatolik yuz berdi'})

@api_view(['POST'])
def gadgets_update(request, pk):
    gadget = Gadget.objects.get(pk=pk)
    serializer = GadgetSerializer(gadget, data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response({'massage': 'malumot kiritishda hatolik yuz berdi'})

@api_view(['DELETE'])
def gadgets_delete(request, pk):
    gadget = Gadget.objects.get(pk=pk)
    gadget.delete()
    return Response({'massage': 'malumot o`chirildi'})



@api_view(['GET', 'POST','PUT','PATCH','DELETE'])
def Gadget_List_Create_Update_Delete(request,pk):
    if request.method == 'GET':
        gadgets = Gadget.objects.all()
        serializer = GadgetSerializer(gadgets, many=True)
        return Response(serializer.data)
    elif request.method == 'GET':
        gadget=Gadget.objects.get(pk=pk)
        serializer = GadgetSerializer(gadget)
        return Response(serializer.data)
    elif request.method == 'POST':
        serializer = GadgetSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=400)
    elif request.method == 'PUT':
        gadget = Gadget.objects.get(pk=pk)
        serializer = GadgetSerializer(gadget, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=400)
    elif request.method == 'PATCH':
        gadget = Gadget.objects.get(pk=pk)
        serializer = GadgetSerializer(gadget, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=400)
    elif request.method == 'DELETE':
        gadget = Gadget.objects.get(pk=pk)
        gadget.delete()
        return Response({'message': 'Gadget deleted successfully.'})