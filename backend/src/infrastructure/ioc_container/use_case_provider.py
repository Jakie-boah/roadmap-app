from dishka import Provider, Scope, provide

from src.application.use_cases.create_section import CreateSectionUseCase
from src.application.use_cases.create_group import CreateGroupUseCase


class UseCaseProvider(Provider):
    create_section_use_case = provide(CreateSectionUseCase, scope=Scope.REQUEST)
    create_group_use_case = provide(CreateGroupUseCase, scope=Scope.REQUEST)
