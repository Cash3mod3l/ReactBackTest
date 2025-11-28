import django_filters

from enums.work_place_enums import WorkPlaceTypeEnum
from .models import WorkPlace


class WorkPlaceFilter(django_filters.FilterSet):
    type = django_filters.TypedChoiceFilter(
        choices=[(e.value, e.name) for e in WorkPlaceTypeEnum],
        coerce=int
    )

    class Meta:
        model = WorkPlace
        fields = {
            'type': ['exact'],
            'name': ['exact', 'icontains'],
            'ipaddress': ['exact', 'icontains'],
            'description': ['exact', 'icontains'],
        }