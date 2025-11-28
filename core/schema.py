import graphene
from graphene_django import DjangoObjectType
from graphene_django.filter import DjangoFilterConnectionField
from .filters import WorkPlaceFilter
from .models import WorkPlace


class WorkPlaceConnection(graphene.Connection):
    class Meta:
        abstract = True

    total_count = graphene.Int()

    def resolve_total_count(root, info):
        return root.length


class WorkPlaceType(DjangoObjectType):
    class Meta:
        model = WorkPlace
        interfaces = (graphene.relay.Node,)
        connection_class = WorkPlaceConnection


class CreateWorkPlace(graphene.Mutation):
    workPlace = graphene.Field(WorkPlaceType)

    class Arguments:
        name = graphene.String(required=True)
        ipaddress = graphene.String(required=False)
        description = graphene.String()
        type = graphene.Int(required=True)

    def mutate(root, info, name, ipaddress, type, description=None):
        work_place = WorkPlace.objects.create(
            name=name,
            ipaddress=ipaddress,
            type=type,
            description=description,
        )
        return CreateWorkPlace(workPlace=work_place)


class Query(graphene.ObjectType):
    work_places = DjangoFilterConnectionField(
        WorkPlaceType,
        filterset_class=WorkPlaceFilter,
    )

class Mutation(graphene.ObjectType):
    create_work_place = CreateWorkPlace.Field()


class Query(graphene.ObjectType):
    work_places = DjangoFilterConnectionField(
        WorkPlaceType,
        filterset_class=WorkPlaceFilter,
    )

schema = graphene.Schema(query=Query, mutation=Mutation)
