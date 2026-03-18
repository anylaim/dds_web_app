import django_filters
from .models import CashFlowRecord

class CashFlowFilter(django_filters.FilterSet):
    date = django_filters.DateFromToRangeFilter(
        field_name='date',
        label='Период дат',
        widget=django_filters.widgets.RangeWidget(attrs={'type': 'date', 'class': 'form-control'})
    )

    class Meta:
        model = CashFlowRecord
        fields = ['status', 'transaction_type', 'category', 'subcategory']