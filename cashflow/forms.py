from django import forms
from .models import CashFlowRecord, Category, Subcategory


class CashFlowForm(forms.ModelForm):
    class Meta:
        model = CashFlowRecord
        fields = ['date', 'status', 'transaction_type', 'category', 'subcategory', 'amount', 'comment']
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'comment': forms.Textarea(attrs={'rows': 3, 'class': 'form-control'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({'class': 'form-control'})

        if 'transaction_type' in self.data:
            try:
                type_id = int(self.data.get('transaction_type'))
                self.fields['category'].queryset = Category.objects.filter(transaction_type_id=type_id)
            except (ValueError, TypeError):
                pass

    def clean(self):
        cleaned_data = super().clean()
        category = cleaned_data.get('category')
        subcategory = cleaned_data.get('subcategory')
        transaction_type = cleaned_data.get('transaction_type')

        if category and transaction_type and category.transaction_type != transaction_type:
            raise forms.ValidationError("Выбранная категория не соответствует типу операции.")

        if subcategory and category and subcategory.category != category:
            raise forms.ValidationError("Выбранная подкатегория не принадлежит этой категории.")

        return cleaned_data