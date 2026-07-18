from .models import Gadget
from rest_framework import serializers

class GadgetSerializer(serializers.ModelSerializer):
    class Meta:
        model = Gadget
        fields = [ 'id', 'name', 'description', 'price', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']