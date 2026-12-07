from django.contrib import admin
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Area


class AdminRegistrationTests(APITestCase):
    """Garante que os models estão registrados no Django Admin."""

    def test_models_registered_in_admin(self):
        for model in (Area,):
            self.assertIn(model, admin.site._registry)


class AreaCRUDTests(APITestCase):
    """Valida o CRUD completo e validações de Area (#15)."""

    def setUp(self):
        self.list_url = reverse("area-list")

    def test_create_list_retrieve_update_delete_area(self):
        res = self.client.post(self.list_url, {"area": "Tecnologia"}, format="json")
        self.assertEqual(res.status_code, status.HTTP_201_CREATED)
        area_id = res.data["id"]
        self.assertEqual(str(Area.objects.get(id=area_id)), "Tecnologia")

        res = self.client.get(self.list_url)
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.assertEqual(len(res.data), 1)

        detail_url = reverse("area-detail", args=[area_id])
        res = self.client.get(detail_url)
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.assertEqual(res.data["area"], "Tecnologia")

        res = self.client.put(detail_url, {"area": "Computação"}, format="json")
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.assertEqual(res.data["area"], "Computação")

        res = self.client.patch(detail_url, {"area": "Informática"}, format="json")
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.assertEqual(res.data["area"], "Informática")

        res = self.client.delete(detail_url)
        self.assertEqual(res.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Area.objects.count(), 0)

    def test_area_validation_errors(self):
        res = self.client.post(self.list_url, {}, format="json")
        self.assertEqual(res.status_code, status.HTTP_400_BAD_REQUEST)

        res = self.client.post(self.list_url, {"area": "a" * 46}, format="json")
        self.assertEqual(res.status_code, status.HTTP_400_BAD_REQUEST)

        res = self.client.get(reverse("area-detail", args=[9999]))
        self.assertEqual(res.status_code, status.HTTP_404_NOT_FOUND)
