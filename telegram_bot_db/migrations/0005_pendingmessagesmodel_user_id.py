from django.db import migrations, models
# Adds a user_id field to pending messages

class Migration(migrations.Migration):
    dependencies = [
        ('telegram_bot_db', '0004_profilemodel_animatedmessagemodel'),
    ]

    operations = [
        migrations.AddField(
            model_name='pendingmessagesmodel',
            name='user_id',
            field=models.CharField(default='', max_length=255, verbose_name='User ID'),
        ),
    ]
