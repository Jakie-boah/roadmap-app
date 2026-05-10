from dishka.integrations.fastapi import inject
from fastapi import APIRouter
from dishka import FromDishka
from src.application.use_cases.create_section import CreateSectionUseCase
from fastapi.responses import JSONResponse

from src.application.dto.section import SectionDTO

router = APIRouter(prefix="/roadmap")


@router.post("/section")
@inject
async def create_section(
        payload: SectionDTO,
        use_case: FromDishka[CreateSectionUseCase]
):
    await use_case(payload)
    return JSONResponse({"status": "ok"})
