from django.db import models

class Prioridade (models.Model):
    descricao = models.CharField(max_length=45, null=False, blank=False)
    cor = models.CharField(max_length=45, null=False, blank=False)
    
    class Meta:
        verbose_name = ("Prioridade")
        verbose_name_plural = ("Prioridades")
    
    def __str__(self):
        return self.descricao
