from rest_framework import serializers

from applicatiom.models import Lead

class LeadSerializer(serializers.ModelSerializer):
    class Meta:
        model=Lead
        fields="__all__"
        read_only_fields=["id","status","assigned_counselor","priority","created_at","updated_at"]