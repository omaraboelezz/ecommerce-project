from rest_framework import viewsets
from .models import Product
from .serializers import ProductSerializer

# ده الـ ViewSet اللي بيتعامل مع الـ API
class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
