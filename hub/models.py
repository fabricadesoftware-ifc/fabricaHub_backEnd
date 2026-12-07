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


class Curso(models.Model):
    """Curso vinculado a uma área."""

    nome = models.CharField(max_length=45)
    id_area = models.ForeignKey(
        Area,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="cursos",
    )

    class Meta:
        verbose_name = "Curso"
        verbose_name_plural = "Cursos"
        ordering = ["nome"]

    def __str__(self) -> str:
        return self.nome


class Funcao(models.Model):
    """Função desempenhada por membros ou associada a tarefas."""

    descricao = models.CharField(max_length=45)

    class Meta:
        verbose_name = "Função"
        verbose_name_plural = "Funções"
        ordering = ["descricao"]

    def __str__(self) -> str:
        return self.descricao


class Prioridade(models.Model):
    """Nível de prioridade com cor identificadora."""

    descricao = models.CharField(max_length=45)
    cor = models.CharField(max_length=45)

    class Meta:
        verbose_name = "Prioridade"
        verbose_name_plural = "Prioridades"
        ordering = ["descricao"]

    def __str__(self) -> str:
        return self.descricao


class Label(models.Model):
    """Etiqueta de categorização de tarefas."""

    descricao = models.CharField(max_length=45)
    cor = models.CharField(max_length=45)

    class Meta:
        verbose_name = "Label"
        verbose_name_plural = "Labels"
        ordering = ["descricao"]

    def __str__(self) -> str:
        return self.descricao


class Tecnologia(models.Model):
    """Tecnologia utilizada nos projetos."""

    descricao = models.CharField(max_length=45)
    icone = models.CharField(max_length=45)

    class Meta:
        verbose_name = "Tecnologia"
        verbose_name_plural = "Tecnologias"
        ordering = ["descricao"]

    def __str__(self) -> str:
        return self.descricao
