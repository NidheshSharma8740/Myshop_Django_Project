
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.generics import RetrieveAPIView
from .models import OrderItem
from .serializers import OrderItemSerializer

class OrderAmountAPI(RetrieveAPIView):
    queryset = OrderItem.objects.select_related('product').all()
    serializer_class = OrderItemSerializer
