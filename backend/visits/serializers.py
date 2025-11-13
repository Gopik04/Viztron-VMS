"""
Serializers for visits app.
"""
from rest_framework import serializers
from .models import Visitor, Visit, VisitApproval
from accounts.serializers import UserSerializer


class VisitorSerializer(serializers.ModelSerializer):
    """Visitor serializer."""
    id_number = serializers.CharField(write_only=True, required=False, allow_blank=True)
    vehicle_number = serializers.CharField(write_only=True, required=False, allow_blank=True)
    
    class Meta:
        model = Visitor
        fields = ['id', 'first_name', 'last_name', 'email', 'phone',
                  'id_number', 'vehicle_number', 'photo', 'special_requirements',
                  'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']
    
    def create(self, validated_data):
        id_number = validated_data.pop('id_number', None)
        vehicle_number = validated_data.pop('vehicle_number', None)
        visitor = Visitor.objects.create(**validated_data)
        if id_number:
            visitor.set_id_number(id_number)
        if vehicle_number:
            visitor.set_vehicle_number(vehicle_number)
        visitor.save()
        return visitor
    
    def update(self, instance, validated_data):
        id_number = validated_data.pop('id_number', None)
        vehicle_number = validated_data.pop('vehicle_number', None)
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        if id_number is not None:
            instance.set_id_number(id_number)
        if vehicle_number is not None:
            instance.set_vehicle_number(vehicle_number)
        instance.save()
        return instance
    
    def to_representation(self, instance):
        data = super().to_representation(instance)
        # Only show encrypted fields if user has permission
        if self.context.get('show_pii', False):
            data['id_number'] = instance.get_id_number()
            data['vehicle_number'] = instance.get_vehicle_number()
        return data


class VisitApprovalSerializer(serializers.ModelSerializer):
    """Visit approval serializer."""
    approver = UserSerializer(read_only=True)
    
    class Meta:
        model = VisitApproval
        fields = ['id', 'visit', 'approver', 'approval_type', 'approved', 'reason', 'created_at']
        read_only_fields = ['id', 'approver', 'created_at']


class VisitSerializer(serializers.ModelSerializer):
    """Visit serializer."""
    visitor = VisitorSerializer()
    host = UserSerializer(read_only=True)
    checked_in_by = UserSerializer(read_only=True)
    checked_out_by = UserSerializer(read_only=True)
    approvals = VisitApprovalSerializer(many=True, read_only=True)
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    visit_type_display = serializers.CharField(source='get_visit_type_display', read_only=True)
    qr_code_url = serializers.SerializerMethodField()
    
    class Meta:
        model = Visit
        fields = ['id', 'visitor', 'host', 'visit_type', 'visit_type_display',
                  'status', 'status_display', 'purpose', 'expected_arrival',
                  'check_in_time', 'check_out_time', 'checked_in_by', 'checked_out_by',
                  'rejection_reason', 'qr_code_url', 'qr_token', 'visitor_card_issued',
                  'visitor_card_number', 'visitor_card_returned', 'approvals',
                  'created_at', 'updated_at']
        read_only_fields = ['id', 'status', 'check_in_time', 'check_out_time',
                           'checked_in_by', 'checked_out_by', 'qr_code', 'qr_token',
                           'created_at', 'updated_at']
    
    def get_qr_code_url(self, obj):
        if obj.qr_code:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.qr_code.url)
        return None
    
    def create(self, validated_data):
        visitor_data = validated_data.pop('visitor')
        visitor_serializer = VisitorSerializer(data=visitor_data)
        visitor_serializer.is_valid(raise_exception=True)
        visitor = visitor_serializer.save()
        
        visit = Visit.objects.create(visitor=visitor, **validated_data)
        visit.generate_qr_code()
        return visit


class VisitCreateSerializer(serializers.ModelSerializer):
    """Simplified serializer for creating visits."""
    visitor_id = serializers.UUIDField(required=False, allow_null=True)
    visitor_data = VisitorSerializer(required=False)
    id_number = serializers.CharField(write_only=True, required=False, allow_blank=True)
    vehicle_number = serializers.CharField(write_only=True, required=False, allow_blank=True)
    
    class Meta:
        model = Visit
        fields = ['visitor_id', 'visitor_data', 'host', 'visit_type', 'purpose',
                  'expected_arrival', 'id_number', 'vehicle_number']
        extra_kwargs = {
            'host': {'required': False},
            'purpose': {'required': True},
        }
    
    def create(self, validated_data):
        visitor_data = validated_data.pop('visitor_data', None)
        visitor_id = validated_data.pop('visitor_id', None)
        id_number = validated_data.pop('id_number', None)
        vehicle_number = validated_data.pop('vehicle_number', None)
        
        if visitor_id:
            visitor = Visitor.objects.get(id=visitor_id)
        elif visitor_data:
            visitor_serializer = VisitorSerializer(data=visitor_data)
            visitor_serializer.is_valid(raise_exception=True)
            visitor = visitor_serializer.save()
            if id_number:
                visitor.set_id_number(id_number)
            if vehicle_number:
                visitor.set_vehicle_number(vehicle_number)
            visitor.save()
        else:
            raise serializers.ValidationError("Either visitor_id or visitor_data required")
        
        visit = Visit.objects.create(visitor=visitor, **validated_data)
        visit.generate_qr_code()
        return visit

