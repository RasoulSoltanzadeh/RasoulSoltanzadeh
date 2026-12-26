# Rename the original House model and its relationship model to Car terminology.
# The historical migrations are intentionally preserved; this migration keeps
# existing database records while applying the model/field renames.

import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("django_app1", "0003_alter_house_fuel_alter_house_km_driven_and_more"),
    ]

    operations = [
        migrations.RenameModel(
            old_name="House",
            new_name="Car",
        ),
        migrations.RenameModel(
            old_name="MemberHouseRelationship",
            new_name="MemberCarRelationship",
        ),
        migrations.RenameField(
            model_name="membercarrelationship",
            old_name="house",
            new_name="car",
        ),
        migrations.AlterField(
            model_name="membercarrelationship",
            name="user",
            field=models.ForeignKey(
                on_delete=django.db.models.deletion.CASCADE,
                related_name="user_car_relationships",
                to=settings.AUTH_USER_MODEL,
            ),
        ),
        migrations.AlterField(
            model_name="membercarrelationship",
            name="car",
            field=models.ForeignKey(
                on_delete=django.db.models.deletion.CASCADE,
                related_name="car_user_relationships",
                to="django_app1.car",
            ),
        ),
        migrations.AlterField(
            model_name="membercarrelationship",
            name="role",
            field=models.CharField(blank=True, max_length=32),
        ),
        migrations.AlterField(
            model_name="car",
            name="members",
            field=models.ManyToManyField(
                related_name="cars",
                through="django_app1.MemberCarRelationship",
                through_fields=("car", "user"),
                to=settings.AUTH_USER_MODEL,
            ),
        ),
    ]
