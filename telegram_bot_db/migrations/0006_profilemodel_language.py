from django.db import migrations, models

class Migration(migrations.Migration):
    dependencies = [
        ('telegram_bot_db', '0005_pendingmessagesmodel_user_id'),
    ]

    operations = [
        migrations.AddField(
            model_name='profilemodel',
            name='language',
            field=models.CharField(default='en', max_length=10),
        ),
    ]
