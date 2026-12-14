from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('app_inventario', '0028_bocasalida_precio_por_kilo'),
    ]

    operations = [
        migrations.AlterField(
            model_name='configuracionsistema',
            name='valor',
            field=models.CharField(max_length=2000),
        ),
    ]
