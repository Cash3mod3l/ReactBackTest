import uuid
from datetime import datetime, timedelta

from django.core.management.base import BaseCommand
from django.utils.timezone import make_aware

from core.models import WorkPlace


class Command(BaseCommand):
    help = "Создаёт 20 тестовых рабочих мест с created_at от 01.01.2024 +1 день"

    def handle(self, *args, **options):
        WorkPlace.objects.all().delete()

        naive_start = datetime(2024, 1, 1, 9, 0, 0)
        start_datetime = make_aware(naive_start)

        saved_ids = []

        for i in range(1, 21):
            work_type = 0 if i % 2 == 1 else 1
            name = f"Рабочее место {i}"
            description = (
                f"Стандартное рабочее место без компьютера (№{i})"
                if work_type == 0
                else f"Рабочее место с ПК и монитором (№{i})"
            )

            wp = WorkPlace(
                id=uuid.uuid4(),
                type=work_type,
                name=name,
                description=description,
                ipaddress=f"192.168.1.{i}" if work_type == 1 else None,
            )
            wp.save()
            saved_ids.append((wp.id, i))

        for wp_id, i in saved_ids:
            target_time = start_datetime + timedelta(days=i - 1)
            WorkPlace.objects.filter(id=wp_id).update(created_at=target_time)

        self.stdout.write(self.style.SUCCESS("Успешно создано 20 рабочих мест"))
