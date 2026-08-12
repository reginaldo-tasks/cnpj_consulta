from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="ConsultaCNPJ",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("cnpj", models.CharField(db_index=True, max_length=14)),
                ("razao_social", models.CharField(blank=True, max_length=255)),
                ("nome_fantasia", models.CharField(blank=True, max_length=255)),
                ("status", models.CharField(blank=True, max_length=40)),
                ("raw_response", models.JSONField(blank=True, default=dict)),
                ("erro", models.TextField(blank=True)),
                ("criado_em", models.DateTimeField(auto_now_add=True)),
            ],
            options={"ordering": ["-criado_em"]},
        ),
    ]
