# src/app/api/v1/endpoints/cms.py
from typing import List, Optional
from uuid import UUID
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

# Core dependencies mapping paths
from app.core.database import get_db
from app.crud import cms as cms_crud
from app.schemas import cms as cms_schemas

router = APIRouter()

# =====================================================================
# 1. iota SERVICES / CAPABILITIES ENDPOINTS
# =====================================================================

@router.get("/services", response_model=List[cms_schemas.iotaServiceResponse])
async def list_active_iota_services(db: AsyncSession = Depends(get_db)):
    """
    Public open-access offering endpoint.
    Retrieves all verified active corporate capabilities sorted by weight hierarchy 
    to compile primary navigation landing blocks on the React web view.
    """
    return await cms_crud.iota_service.get_active_services(db)


@router.get("/services/{slug}", response_model=cms_schemas.iotaServiceResponse)
async def get_service_by_url_slug(slug: str, db: AsyncSession = Depends(get_db)):
    """ Retrieves structured dynamic rendering layout attributes for an offering matching a URL slug. """
    db_service = await cms_crud.iota_service.get_by_slug(db, slug=slug)
    if not db_service:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="The targeted iota capability index offering could not be found."
        )
    return db_service


# =====================================================================
# 2. ARTICLES / TECHNICAL THOUGHT LEADERSHIP BLOG ENDPOINTS
# =====================================================================

@router.get("/articles", response_model=List[cms_schemas.ArticleResponse])
async def list_published_blog_articles(
    category: Optional[str] = None,
    skip: int = 0,
    limit: int = 12,
    db: AsyncSession = Depends(get_db)
):
    """
    Paginated open chronological index list of live published blog articles.
    Supports filtering parameters dynamically by specific category strings.
    """
    return await cms_crud.article.get_multi_published(db, category=category, skip=skip, limit=limit)


@router.get("/articles/{slug}", response_model=cms_schemas.ArticleResponse)
async def get_published_article_by_slug(slug: str, db: AsyncSession = Depends(get_db)):
    """
    Retrieves a single live blog article post configuration.
    Includes full flexible text blocks, category headers, tags, author, and SEO metadata.
    """
    db_article = await cms_crud.article.get_published_by_slug(db, slug=slug)
    if not db_article:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="The requested technical blog post column entry could not be located."
        )
    return db_article


# =====================================================================
# 3. DYNAMIC CORPORATE NEWS & PRESS RELEASES ENDPOINTS
# =====================================================================

@router.get("/news", response_model=List[cms_schemas.NewsItemResponse])
async def list_published_news_feed(
    skip: int = 0,
    limit: int = 10,
    db: AsyncSession = Depends(get_db)
):
    """ Combiles a general paginated stream of published public relations notes or press releases. """
    return await cms_crud.news_item.get_latest_feed(db, skip=skip, limit=limit)


@router.get("/news/breaking", response_model=List[cms_schemas.NewsItemResponse])
async def list_active_breaking_news_bulletins(db: AsyncSession = Depends(get_db)):
    """
    Queries high priority media rows specifically flagged as breaking announcements.
    Powers global warning ribbons or notification header tickers across your frontend layout.
    """
    return await cms_crud.news_item.get_breaking_news(db)