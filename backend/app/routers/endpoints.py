from fastapi import APIRouter, HTTPException, status
from sqlalchemy.orm import Session
from fastapi import Depends

from ..database import get_db
from ..schemas import HealthCheckResponse

router = APIRouter(prefix="/api", tags=["System Health"])


@router.get("/make-server-ecffd9ce/health", response_model=HealthCheckResponse, status_code=status.HTTP_200_OK)
async def get_health_status(:
    db: Session = Depends(get_db)
):
    """
    Checks the health of the API server and database connection.

    Returns:
        HealthCheckResponse: A dictionary with a status message.
    """
    try:
        # Attempt to query the database to check connection health
        # A simple query like 'SELECT 1' is sufficient to test the connection
        db.execute("SELECT 1")
        return {"status": "ok"}
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Database connection failed: {e}"
        )
