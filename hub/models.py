from django.db import models


class Area(models.Model):
    """Área de conhecimento ou atuação dos cursos."""

    area = models.CharField(max_length=45)

    class Meta:
        verbose_name = "Área"
        verbose_name_plural = "Áreas"
        ordering = ["area"]

    def __str__(self) -> str:
        return self.area
