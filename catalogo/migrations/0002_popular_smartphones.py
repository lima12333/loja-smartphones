
from django.db import migrations


def adicionar_smartphones(apps, schema_editor):
    Smartphone = apps.get_model("catalogo", "Smartphone")

    produtos = [
        {
            "marca": "apple",
            "modelo": "iPhone 13",
            "slug": "iphone-13",
            "descricao": "iPhone 13 com tela Super Retina XDR, chip A15 Bionic e sistema de câmera dupla. Excelente desempenho para o dia a dia.",
            "preco": "3299.90",
            "armazenamento": "128 GB",
            "destaque": True,
        },
        {
            "marca": "apple",
            "modelo": "iPhone 14",
            "slug": "iphone-14",
            "descricao": "iPhone 14 com câmera avançada, chip A15 Bionic e ótima qualidade de imagem.",
            "preco": "3799.90",
            "armazenamento": "128 GB",
            "destaque": True,
        },
        {
            "marca": "apple",
            "modelo": "iPhone 15",
            "slug": "iphone-15",
            "descricao": "iPhone 15 com Dynamic Island, câmera principal de 48 MP e conexão USB-C.",
            "preco": "4499.90",
            "armazenamento": "128 GB",
            "destaque": True,
        },
        {
            "marca": "apple",
            "modelo": "iPhone 16",
            "slug": "iphone-16",
            "descricao": "iPhone 16 com chip A18, câmera avançada e recursos inteligentes da Apple.",
            "preco": "5299.90",
            "armazenamento": "128 GB",
            "destaque": True,
        },
        {
            "marca": "samsung",
            "modelo": "Galaxy A55",
            "slug": "galaxy-a55",
            "descricao": "Smartphone com tela Super AMOLED, câmera versátil e ótimo desempenho para aplicativos e entretenimento.",
            "preco": "1899.90",
            "armazenamento": "256 GB",
            "destaque": False,
        },
        {
            "marca": "samsung",
            "modelo": "Galaxy A56",
            "slug": "galaxy-a56",
            "descricao": "Galaxy A56 com tela Super AMOLED, câmera de alta resolução e bateria para acompanhar sua rotina.",
            "preco": "2299.90",
            "armazenamento": "256 GB",
            "destaque": True,
        },
        {
            "marca": "samsung",
            "modelo": "Galaxy S24",
            "slug": "galaxy-s24",
            "descricao": "Linha premium Samsung com tela Dynamic AMOLED 2X, câmeras avançadas e alto desempenho.",
            "preco": "3499.90",
            "armazenamento": "256 GB",
            "destaque": True,
        },
        {
            "marca": "samsung",
            "modelo": "Galaxy S25",
            "slug": "galaxy-s25",
            "descricao": "Galaxy S25 com processador de alto desempenho, recursos Galaxy AI e câmeras avançadas.",
            "preco": "4999.90",
            "armazenamento": "256 GB",
            "destaque": True,
        },
    ]

    for produto in produtos:
        Smartphone.objects.get_or_create(
            slug=produto["slug"],
            defaults=produto,
        )


class Migration(migrations.Migration):

    dependencies = [
        ("catalogo", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(adicionar_smartphones, migrations.RunPython.noop),
    ]

