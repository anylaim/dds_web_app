from django.shortcuts import render

# Create your views here.

from django.shortcuts import render, redirect, get_object_or_404
from .models import CashFlowRecord, Category, Subcategory
from .forms import CashFlowForm
from .filters import CashFlowFilter
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import CategorySerializer, SubcategorySerializer

def index(request):
    records = CashFlowRecord.objects.all().order_by('-date')
    f = CashFlowFilter(request.GET, queryset=records)
    return render(request, 'cashflow/index.html', {'filter': f})

def record_create(request):
    form = CashFlowForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('index')
    return render(request, 'cashflow/form.html', {'form': form})

def record_update(request, pk):
    record = get_object_or_404(CashFlowRecord, pk=pk)
    form = CashFlowForm(request.POST or None, instance=record)
    if form.is_valid():
        form.save()
        return redirect('index')
    return render(request, 'cashflow/form.html', {'form': form})

def record_delete(request, pk):
    record = get_object_or_404(CashFlowRecord, pk=pk)
    if request.method == 'POST':
        record.delete()
        return redirect('index')
    return render(request, 'cashflow/record_confirm_delete.html', {'record': record})

@api_view(['GET'])
def load_categories(request):
    type_id = request.GET.get('type_id')
    categories = Category.objects.filter(transaction_type_id=type_id)
    serializer = CategorySerializer(categories, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def load_subcategories(request):
    category_id = request.GET.get('category_id')
    subcategories = Subcategory.objects.filter(category_id=category_id)
    serializer = SubcategorySerializer(subcategories, many=True)
    return Response(serializer.data)