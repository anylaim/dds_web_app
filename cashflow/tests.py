from django.test import TestCase

# Create your tests here.

from django.test import TestCase
from .models import Status, TransactionType, Category, Subcategory, CashFlowRecord
from django.utils import timezone

class CashFlowLogicTest(TestCase):
    def setUp(self):
        self.status = Status.objects.create(name="Бизнес")
        self.t_type = TransactionType.objects.create(name="Списание")
        self.category = Category.objects.create(
            transaction_type=self.t_type,
            name="Маркетинг"
        )
        self.subcategory = Subcategory.objects.create(
            category=self.category,
            name="Яндекс"
        )

    def test_model_creation(self):
        """Проверка корректности создания моделей и их имен (__str__)"""
        self.assertEqual(str(self.status), "Бизнес")
        self.assertEqual(str(self.category), "Списание | Маркетинг")

    def test_record_creation(self):
        """Проверка создания записи ДДС"""
        record = CashFlowRecord.objects.create(
            date=timezone.now().date(),
            status=self.status,
            transaction_type=self.t_type,
            category=self.category,
            subcategory=self.subcategory,
            amount=1500.00
        )
        self.assertEqual(record.amount, 1500.00)
        self.assertEqual(CashFlowRecord.objects.count(), 1)

    def test_category_type_relation(self):
        """Проверка связи Категории с Типом"""
        self.assertEqual(self.category.transaction_type.name, "Списание")

    def test_subcategory_category_relation(self):
        """Проверка связи Подкатегории с Категорией"""
        self.assertEqual(self.subcategory.category.name, "Маркетинг")