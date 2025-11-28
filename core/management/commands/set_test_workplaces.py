import datetime
import uuid

from django.core.management.base import BaseCommand

from core.models import WorkPlace


class Command(BaseCommand):
    help = "Удаляет прошлые рабочие места и создаёт 20 тестовых рабочих мест с разными типами, именами и описаниями"

    def handle(self, *args, **options):
        WorkPlace.objects.all().delete()
        start_datetime = datetime.datetime.now()
        workplaces = []

        for i in range(1, 21):
            work_type = 0 if i % 2 == 1 else 1

            name = f"Рабочее место {i}"
            description = (
                f"Стандартное рабочее место без компьютера (№{i})"
                if work_type == 0
                else f"Рабочее место с ПК и монитором (№{i})"
            )

            workplaces.append(
                WorkPlace(
                    id=uuid.uuid4(),
                    type=work_type,
                    name=name,
                    description=description,
                    ipaddress=f"192.168.1.{i}" if work_type == 1 else None,
                )
            )

        WorkPlace.objects.bulk_create(workplaces)

        for i, wp in enumerate(workplaces, start=1):
            wp.created_at = start_datetime + datetime.timedelta(days=i)

        for wp in workplaces:
            wp.save()

        self.stdout.write(
            self.style.SUCCESS(f"Успешно создано {len(workplaces)} рабочих мест.")
        )
