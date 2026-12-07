from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_session
from app.services.stack_validation import StackValidationService
from app.schemas.stack_validation import StackPlan, StackPlanImportRequest, StackValidationRequest, StackValidationResult


router = APIRouter(prefix="/stack", tags=["stack"])


def get_stack_validation_service(session: AsyncSession = Depends(get_session)) -> StackValidationService:
    return StackValidationService(session)


@router.post("/validate", response_model=StackValidationResult)
async def validate_stack(
    request: StackValidationRequest,
    service: StackValidationService = Depends(get_stack_validation_service),
):
    result = await service.validate_stack(request)
    if not result.valid:
        # Return validation failure details; still returns result which includes errors
        pass
    return result

@router.post("/export-plan", response_model=StackPlan)
async def export_plan_endpoint(
    request: StackValidationRequest,
    service: StackValidationService = Depends(get_stack_validation_service),
):
    result = await service.validate_stack(request)
    return service.export_plan(result.valid_skill_ids, result.invalid_skill_ids, result.errors, result.valid)

@router.post("/import-plan", response_model=StackValidationResult)
async def import_plan_endpoint(
    request: StackPlanImportRequest,
    service: StackValidationService = Depends(get_stack_validation_service),
):
    return service.import_plan(request.plan)
