from django.db import models
from django.urls import reverse


class Smartphone(models.Model):
    class Marca(models.TextChoices):
        APPLE = "apple", "Apple"
        SAMSUNG = "samsung", "Samsung"
        MOTOROLA = "motorola", "Motorola"
        XIAOMI = "xiaomi", "Xiaomi"
        OUTRA = "outra", "Outra"

    marca = models.CharField("marca", max_length=30, choices=Marca.choices)
    modelo = models.CharField("modelo", max_length=120)
    slug = models.SlugField(unique=True)
    descricao = models.TextField("descrição")
    preco = models.DecimalField("preço", max_digits=10, decimal_places=2)
    armazenamento = models.CharField("armazenamento", max_length=30, blank=True)
    imagem_url = models.URLField("URL da imagem", max_length=500, blank=True)
    imagem = models.ImageField("enviar imagem", upload_to="smartphones/", blank=True, null=True)
    destaque = models.BooleanField("produto em destaque", default=False)

    class Meta:
        ordering = ["marca", "modelo"]
        verbose_name = "smartphone"
        verbose_name_plural = "smartphones"

    def __str__(self):
        return f"{self.get_marca_display()} {self.modelo}"

    def get_absolute_url(self):
        return reverse("catalogo:detalhe", args=[self.slug])
