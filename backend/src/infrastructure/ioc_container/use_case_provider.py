from dishka import Provider, Scope, provide

from src.application.use_cases.create_section import CreateSectionUseCase


class UseCaseProvider(Provider):
    create_section_use_case = provide(CreateSectionUseCase, scope=Scope.REQUEST)
