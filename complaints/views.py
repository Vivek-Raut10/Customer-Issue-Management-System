
from rest_framework import viewsets, permissions
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.decorators import action
from django.contrib.auth.models import User
from .models import Complaint, ComplaintSource
from .serializers import ComplaintSerializer, RegisterSerializer, ComplaintSourceSerializer

class RegisterView(APIView):
    permission_classes=[permissions.AllowAny]
    def post(self,request):
        s=RegisterSerializer(data=request.data)
        s.is_valid(raise_exception=True)
        s.save()
        return Response({'message':'User registered'})

class ComplaintSourceViewSet(viewsets.ModelViewSet):
    queryset = ComplaintSource.objects.all()
    serializer_class = ComplaintSourceSerializer
    permission_classes=[permissions.IsAdminUser]

class ComplaintViewSet(viewsets.ModelViewSet):
    serializer_class = ComplaintSerializer

    def get_queryset(self):
        user = self.request.user
        if user.is_staff:
            return Complaint.objects.all()
        return Complaint.objects.filter(customer=user) | Complaint.objects.filter(assigned_to=user)

    def perform_create(self, serializer):
        serializer.save(customer=self.request.user)

    @action(detail=True, methods=['patch'], permission_classes=[permissions.IsAdminUser])
    def assign(self, request, pk=None):
        complaint = self.get_object()
        agent_id = request.data.get('agent_id')
        agent = User.objects.get(id=agent_id)
        complaint.assigned_to = agent
        complaint.status = 'IN_PROGRESS'
        complaint.save()
        return Response({'message':'Complaint assigned to agent'})
