from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Order",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("full_name", models.CharField(max_length=120)),
                ("phone", models.CharField(db_index=True, max_length=20)),
                ("email", models.EmailField(blank=True, max_length=254)),
                ("address", models.TextField()),
                ("mango_type", models.CharField(max_length=80)),
                ("quantity", models.PositiveIntegerField()),
                ("district", models.CharField(max_length=60)),
                ("delivery_date", models.DateField()),
                ("special_note", models.TextField(blank=True)),
                ("delivery_charge", models.PositiveIntegerField(default=0)),
                ("unit_price", models.PositiveIntegerField(default=0)),
                ("total_price", models.PositiveIntegerField(default=0)),
                (
                    "status",
                    models.CharField(
                        choices=[("new", "New"), ("delivered", "Delivered")],
                        default="new",
                        max_length=20,
                    ),
                ),
                ("created_at", models.DateTimeField(auto_now_add=True)),
            ],
            options={"ordering": ["-created_at"]},
        )
    ]
