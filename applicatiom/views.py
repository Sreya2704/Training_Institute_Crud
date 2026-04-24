from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from applicatiom.models import Lead
from applicatiom.serializers import LeadSerializer

class LeadListCreateView(APIView):
    def get(self,request,*args,**kwrgs):
        qs=Lead.objects.all()
        serializer_instance=LeadSerializer(qs,many=True)
        return Response(serializer_instance.data)
    
    def post(self,request,*args,**kwargs):
        form_data=request.data
        serializer_instance=LeadSerializer(data=form_data)
        if serializer_instance.is_valid():
            serializer_instance.save()
            return Response(data=serializer_instance.data)
        else:
            return Response(data=serializer_instance.errors)

class LeadRetrieveUpdateDelete(APIView):
    def get(self,request,*rgs,**kwargs):
        id=kwargs.get("pk")
        qs=Lead.objects.get(id=id)
        serializer_instance=LeadSerializer(qs)
        return Response(serializer_instance.data)
    
    def put(self,request,*args,**kwargs):
        id=kwargs.get("pk")
        form_data=request.data
        lead_object=Lead.objects.get(id=id)
        serializer_instance=LeadSerializer(data=form_data,instance=lead_object)
        if serializer_instance.is_valid():
            serializer_instance.save()
            return Response(data=serializer_instance.data)
        else:
            return Response(data=serializer_instance.errors)
    
    def delete(self,request,*args,**kwargs):
        id=kwargs.get("pk")
        Lead.objects.filter(id=id).delete()
        return Response({"message":"deleted"})