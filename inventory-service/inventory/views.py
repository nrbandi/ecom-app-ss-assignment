from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView
from django.db import transaction
from django.shortcuts import get_object_or_404
from .models import Inventory
from .serializers import InventorySerializer

class ListInventoryView(generics.ListAPIView):
    queryset = Inventory.objects.all().order_by('product_id')
    serializer_class = InventorySerializer

class GetStockView(generics.RetrieveAPIView):
    queryset = Inventory.objects.all()
    serializer_class = InventorySerializer
    lookup_field = 'product_id'

class SetStockView(generics.UpdateAPIView):
    queryset = Inventory.objects.all()
    serializer_class = InventorySerializer
    lookup_field = 'product_id'

class AdjustStockView(APIView):
    @transaction.atomic
    def post(self, request, product_id):
        delta = int(request.data.get("delta", 0))
        inv, _ = Inventory.objects.select_for_update().get_or_create(product_id=product_id)
        if inv.available + delta < 0:
            return Response({"error": "insufficient stock"}, status=409)
        inv.available += delta
        inv.save()
        return Response(InventorySerializer(inv).data, status=200)
        
class CreateInventoryView(generics.CreateAPIView):
    queryset = Inventory.objects.all()
    serializer_class = InventorySerializer
    
    def create(self, request, *args, **kwargs):
        product_id = request.data.get("product_id")
        if not product_id:
            return Response({"error": "product_id is required"}, status=status.HTTP_400_BAD_REQUEST)

        if Inventory.objects.filter(product_id=product_id).exists():
            return Response({"error": f"Inventory for product_id {product_id} already exists"},
                            status=status.HTTP_409_CONFLICT)

        return super().create(request, *args, **kwargs)
        
class DeleteInventoryView(APIView):

    def delete(self, request, product_id):
        inventory = get_object_or_404(Inventory, product_id=product_id)
        inventory.delete()
        return Response(
            {"message": f"Inventory for product_id '{product_id}' deleted successfully."},
            status=status.HTTP_204_NO_CONTENT
        )