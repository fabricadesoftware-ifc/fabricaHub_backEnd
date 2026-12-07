from django.contrib import admin
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Area, Curso, Funcao, Label, Prioridade, Tecnologia


class AdminRegistrationTests(APITestCase):
    """Garante que os models estão registrados no Django Admin."""

    def test_models_registered_in_admin(self):
        for model in (Area, Curso, Funcao, Prioridade, Label, Tecnologia):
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


class CursoCRUDTests(APITestCase):
    """Valida o CRUD completo, FK nullable e SET_NULL de Curso (#16)."""

    def setUp(self):
        self.list_url = reverse("curso-list")
        self.area = Area.objects.create(area="Informática")

    def test_create_with_and_without_area_and_crud(self):
        res = self.client.post(
            self.list_url,
            {"nome": "BSI", "id_area": self.area.id},
            format="json",
        )
        self.assertEqual(res.status_code, status.HTTP_201_CREATED)
        curso_id = res.data["id"]
        self.assertEqual(res.data["id_area"], self.area.id)
        self.assertEqual(str(Curso.objects.get(id=curso_id)), "BSI")

        res_null = self.client.post(
            self.list_url,
            {"nome": "Redes", "id_area": None},
            format="json",
        )
        self.assertEqual(res_null.status_code, status.HTTP_201_CREATED)
        self.assertIsNone(res_null.data["id_area"])

        self.area.delete()
        curso = Curso.objects.get(id=curso_id)
        self.assertIsNone(curso.id_area)

        detail_url = reverse("curso-detail", args=[curso_id])
        res = self.client.patch(detail_url, {"nome": "Sistemas de Info"}, format="json")
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.assertEqual(res.data["nome"], "Sistemas de Info")

        res = self.client.delete(detail_url)
        self.assertEqual(res.status_code, status.HTTP_204_NO_CONTENT)

    def test_curso_validation_errors(self):
        res = self.client.post(self.list_url, {"nome": "BSI", "id_area": 9999}, format="json")
        self.assertEqual(res.status_code, status.HTTP_400_BAD_REQUEST)

        res = self.client.post(self.list_url, {"nome": "x" * 46}, format="json")
        self.assertEqual(res.status_code, status.HTTP_400_BAD_REQUEST)


class SimpleCatalogCRUDMixin:
    """Helper de teste para models com CRUD padrão e validação de max_length=45."""

    url_name = None
    model = None
    create_payload = None
    update_payload = None
    str_field = None

    def test_crud_flow(self):
        list_url = reverse(f"{self.url_name}-list")

        res = self.client.post(list_url, self.create_payload, format="json")
        self.assertEqual(res.status_code, status.HTTP_201_CREATED)
        obj_id = res.data["id"]
        obj = self.model.objects.get(id=obj_id)
        self.assertEqual(str(obj), self.create_payload[self.str_field])

        res = self.client.get(list_url)
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.assertEqual(len(res.data), 1)

        detail_url = reverse(f"{self.url_name}-detail", args=[obj_id])
        res = self.client.get(detail_url)
        self.assertEqual(res.status_code, status.HTTP_200_OK)

        res = self.client.put(detail_url, self.update_payload, format="json")
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        for key, value in self.update_payload.items():
            self.assertEqual(res.data[key], value)

        res = self.client.delete(detail_url)
        self.assertEqual(res.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(self.model.objects.count(), 0)

    def test_validation_errors(self):
        list_url = reverse(f"{self.url_name}-list")
        res = self.client.post(list_url, {}, format="json")
        self.assertEqual(res.status_code, status.HTTP_400_BAD_REQUEST)

        oversized = {k: "z" * 46 for k in self.create_payload}
        res = self.client.post(list_url, oversized, format="json")
        self.assertEqual(res.status_code, status.HTTP_400_BAD_REQUEST)


class FuncaoCRUDTests(SimpleCatalogCRUDMixin, APITestCase):
    url_name = "funcao"
    model = Funcao
    create_payload = {"descricao": "Backend"}
    update_payload = {"descricao": "Fullstack"}
    str_field = "descricao"


class PrioridadeCRUDTests(SimpleCatalogCRUDMixin, APITestCase):
    url_name = "prioridade"
    model = Prioridade
    create_payload = {"descricao": "Alta", "cor": "#FF0000"}
    update_payload = {"descricao": "Urgente", "cor": "#990000"}
    str_field = "descricao"


class LabelCRUDTests(SimpleCatalogCRUDMixin, APITestCase):
    url_name = "label"
    model = Label
    create_payload = {"descricao": "bug", "cor": "#D73A4A"}
    update_payload = {"descricao": "enhancement", "cor": "#A2EEEF"}
    str_field = "descricao"


class TecnologiaCRUDTests(SimpleCatalogCRUDMixin, APITestCase):
    url_name = "tecnologia"
    model = Tecnologia
    create_payload = {"descricao": "Django", "icone": "django-plain"}
    update_payload = {"descricao": "Python", "icone": "python-plain"}
    str_field = "descricao"
