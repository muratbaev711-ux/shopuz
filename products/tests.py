from django.contrib.auth import get_user_model
from django.core.files.uploadedfile import SimpleUploadedFile
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Category, Product

User = get_user_model()


class ProductTests(APITestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username="testuser",
            password="test12345"
        )

        self.category = Category.objects.create(
            name="Telefonlar",
            slug="telefonlar"
        )

        self.client.force_authenticate(user=self.user)

    def test_create_product(self):
        url = reverse("product-list")

        image = SimpleUploadedFile(
            name="test.png",
            content=b"test image content",
            content_type="image/png"
        )

        data = {
            "category": self.category.id,
            "name": "Redmi Note 13",
            "image": image,
            "description": "Yangi telefon",
            "price": "2500000",
            "stock_quantity": 10,
            "is_active": True
        }

        response = self.client.post(
            url,
            data,
            format="multipart"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_201_CREATED
        )

    def test_delete_product(self):
        product = Product.objects.create(
            category=self.category,
            name="Redmi",
            description="Test telefon",
            price="2000000",
            stock_quantity=5,
            is_active=True,
            created_by=self.user
        )

        url = reverse(
            "product-detail",
            kwargs={"pk": product.id}
        )

        response = self.client.delete(url)

        self.assertEqual(
            response.status_code,
            status.HTTP_204_NO_CONTENT
        )

        self.assertFalse(
            Product.objects.filter(id=product.id).exists()
        )
