from dishka import Provider, Scope, provide

from src.application.use_cases.change_section_order import ChangeSectionOrderUseCase
from src.application.use_cases.create_group import CreateGroupUseCase
from src.application.use_cases.create_item import CreateItemUseCase
from src.application.use_cases.create_section import CreateSectionUseCase


class UseCaseProvider(Provider):
    create_section_use_case = provide(CreateSectionUseCase, scope=Scope.REQUEST)
    create_group_use_case = provide(CreateGroupUseCase, scope=Scope.REQUEST)
    create_item_use_case = provide(CreateItemUseCase, scope=Scope.REQUEST)

    change_section_order_use_case = provide(ChangeSectionOrderUseCase, scope=Scope.REQUEST)
