from pydantic import BaseModel, Field


class HouseInput(BaseModel):

    # Location and property details
    neighborhood: str = "NAmes"
    ms_zoning: str = "RL"

    # House quality
    overall_qual: int = Field(default=5, ge=1, le=10)
    overall_cond: int = Field(default=5, ge=1, le=10)

    # Area
    lot_area: float = Field(default=8000, gt=0)
    gr_liv_area: float = Field(default=1500, gt=0)
    total_bsmt_sf: float = Field(default=800, ge=0)

    # Rooms
    bedroom_abvgr: int = Field(default=3, ge=0)
    full_bath: int = Field(default=2, ge=0)
    half_bath: int = Field(default=1, ge=0)

    # Construction
    year_built: int = Field(default=2000, ge=1800, le=20101)
    year_remod_add: int = Field(default=2005, ge=1800, le=2010)

    # Garage
    garage_cars: float = Field(default=2, ge=0)
    garage_area: float = Field(default=400, ge=0)

    # Additional facilities
    fireplaces: int = Field(default=0, ge=0)
    pool_area: float = Field(default=0, ge=0)

    # Sale information
    mo_sold: int = Field(default=6, ge=1, le=12)
    yr_sold: int = Field(default=2010, ge=2006, le=2010)