# src/app/api/v1/endpoints/cms.py

from datetime import datetime
from typing import List, Optional

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.api.v1.endpoints.auth import get_current_user
from app.core.database import get_db
from app.crud import cms as cms_crud
from app.models.auth import User
from app.models.cms import Article, NewsItem
from app.schemas import cms as cms_schemas

router = APIRouter()


# =====================================================================
# 1. IOTA SERVICES / CAPABILITIES ENDPOINTS
# =====================================================================

@router.get("/services", response_model=List[cms_schemas.iotaServiceResponse])
async def list_active_iota_services(db: AsyncSession = Depends(get_db)):
    """
    Public open-access offering endpoint.
    Retrieves all verified active corporate capabilities sorted by weight.
    """
    return await cms_crud.iota_service.get_active_services(db)


@router.get("/services/{slug}", response_model=cms_schemas.iotaServiceResponse)
async def get_service_by_url_slug(
    slug: str,
    db: AsyncSession = Depends(get_db),
):
    """
    Retrieves structured dynamic rendering layout attributes for an offering
    matching a URL slug.
    """
    db_service = await cms_crud.iota_service.get_by_slug(db, slug=slug)

    if not db_service:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="The targeted iota capability index offering could not be found.",
        )

    return db_service


# =====================================================================
# 2. ARTICLES / TECHNICAL THOUGHT LEADERSHIP BLOG ENDPOINTS
# =====================================================================

@router.post(
    "/articles",
    response_model=cms_schemas.ArticleResponse,
    status_code=status.HTTP_201_CREATED,
)
async def create_blog_article(
    article_in: cms_schemas.ArticleCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    Creates a new article.

    Auth required:
    Authorization: Bearer <access_token>

    If author_id is not sent, the logged-in user becomes the author.
    """

    existing_result = await db.execute(
        select(Article).where(Article.slug == article_in.slug)
    )
    existing_article = existing_result.scalar_one_or_none()

    if existing_article:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="An article with this slug already exists.",
        )

    article_data = article_in.model_dump()

    if not article_data.get("author_id"):
        article_data["author_id"] = current_user.id

    if article_data.get("is_published") and not article_data.get("published_at"):
        article_data["published_at"] = datetime.utcnow()

    if article_data.get("status") == "published" and not article_data.get("published_at"):
        article_data["published_at"] = datetime.utcnow()

    db_article = Article(**article_data)

    db.add(db_article)
    await db.commit()

    result = await db.execute(
        select(Article)
        .where(Article.id == db_article.id)
        .options(
            selectinload(Article.cover_image),
            selectinload(Article.author),
        )
    )

    return result.scalar_one()


@router.get("/articles", response_model=List[cms_schemas.ArticleResponse])
async def list_published_blog_articles(
    category: Optional[str] = None,
    skip: int = 0,
    limit: int = 12,
    db: AsyncSession = Depends(get_db),
):
    """
    Paginated open chronological index list of live published blog articles.
    Supports filtering by category.
    """
    return await cms_crud.article.get_multi_published(
        db,
        category=category,
        skip=skip,
        limit=limit,
    )


@router.get("/articles/{slug}", response_model=cms_schemas.ArticleResponse)
async def get_published_article_by_slug(
    slug: str,
    db: AsyncSession = Depends(get_db),
):
    """
    Retrieves a single live blog article post by slug.
    """
    db_article = await cms_crud.article.get_published_by_slug(db, slug=slug)

    if not db_article:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="The requested technical blog post column entry could not be located.",
        )

    return db_article


# =====================================================================
# 3. DYNAMIC CORPORATE NEWS & PRESS RELEASES ENDPOINTS
# =====================================================================

@router.post(
    "/news",
    response_model=cms_schemas.NewsItemResponse,
    status_code=status.HTTP_201_CREATED,
)
async def create_news_item(
    news_in: cms_schemas.NewsItemCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    Creates a new news item.

    Auth required:
    Authorization: Bearer <access_token>
    """

    existing_result = await db.execute(
        select(NewsItem).where(NewsItem.slug == news_in.slug)
    )
    existing_news = existing_result.scalar_one_or_none()

    if existing_news:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="A news item with this slug already exists.",
        )

    news_data = news_in.model_dump()

    if not news_data.get("published_at"):
        news_data["published_at"] = datetime.utcnow()

    db_news = NewsItem(**news_data)

    db.add(db_news)
    await db.commit()

    result = await db.execute(
        select(NewsItem)
        .where(NewsItem.id == db_news.id)
        .options(selectinload(NewsItem.cover_image))
    )

    return result.scalar_one()


@router.get("/news", response_model=List[cms_schemas.NewsItemResponse])
async def list_published_news_feed(
    skip: int = 0,
    limit: int = 10,
    db: AsyncSession = Depends(get_db),
):
    """
    Compiles a general paginated stream of published public relations notes
    or press releases.
    """
    return await cms_crud.news_item.get_latest_feed(db, skip=skip, limit=limit)


@router.get("/news/breaking", response_model=List[cms_schemas.NewsItemResponse])
async def list_active_breaking_news_bulletins(
    db: AsyncSession = Depends(get_db),
):
    """
    Queries high priority media rows specifically flagged as breaking announcements.
    """
    return await cms_crud.news_item.get_breaking_news(db)