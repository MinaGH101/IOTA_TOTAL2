# src/app/crud/cms.py
from typing import List, Optional
from uuid import UUID
from datetime import datetime
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy import and_
from sqlalchemy.orm import selectinload

from app.crud.base import CRUDBase
from app.models.cms import iotaService, Article, NewsItem
from app.schemas.cms import (
    iotaServiceCreate, iotaServiceUpdate,
    ArticleCreate, ArticleUpdate,
    NewsItemCreate, NewsItemUpdate
)


class CRUDiotaService(CRUDBase[iotaService, iotaServiceCreate, iotaServiceUpdate]):
    """
    Database driver for corporate services offered by the iota.
    """
    
    async def get_active_services(self, db: AsyncSession) -> List[iotaService]:
        """
        Retrieves all active services sorted by their customized arrangement weight.
        Powers the public website services navigation grid components.
        """
        query = (
            select(iotaService)
            .where(iotaService.is_active == True)
            .order_by(iotaService.sort_order.asc(), iotaService.created_at.desc())
            .options(selectinload(iotaService.cover_image))
        )
        result = await db.execute(query)
        return result.scalars().all()

    async def get_by_slug(self, db: AsyncSession, *, slug: str) -> Optional[iotaService]:
        """Retrieves a specific iota capability offering by its unique text slug."""
        query = (
            select(iotaService)
            .where(and_(iotaService.slug == slug, iotaService.is_active == True))
            .options(selectinload(iotaService.cover_image))
        )
        result = await db.execute(query)
        return result.scalar_one_or_none()


class CRUDArticle(CRUDBase[Article, ArticleCreate, ArticleUpdate]):
    """
    Database driver managing thought leadership articles and iota tech blogs.
    """

    async def get_published_by_slug(self, db: AsyncSession, *, slug: str) -> Optional[Article]:
        """Retrieves a single blog article by slug only if its publishing workflow state is live."""
        query = (
            select(Article)
            .where(and_(Article.slug == slug, Article.status == "published"))
            .options(
                selectinload(Article.cover_image),
                selectinload(Article.author)
            )
        )
        result = await db.execute(query)
        return result.scalar_one_or_none()

    async def get_multi_published(
        self, db: AsyncSession, *, category: Optional[str] = None, skip: int = 0, limit: int = 12
    ) -> List[Article]:
        """
        Fetches a paginated timeline list of live published blog articles.
        Supports filtering dynamically by specific categories.
        """
        filters = [Article.status == "published"]
        if category:
            filters.append(Article.category == category)

        query = (
            select(Article)
            .where(and_(*filters))
            .order_by(Article.published_at.desc())
            .offset(skip)
            .limit(limit)
            .options(selectinload(Article.cover_image), selectinload(Article.author))
        )
        result = await db.execute(query)
        return result.scalars().all()


class CRUDNewsItem(CRUDBase[NewsItem, NewsItemCreate, NewsItemUpdate]):
    """
    Database driver managing press releases and dynamic announcement streams.
    """

    async def get_latest_feed(self, db: AsyncSession, *, skip: int = 0, limit: int = 10) -> List[NewsItem]:
        """Fetches standard news streams published across the platform sequentially."""
        query = (
            select(NewsItem)
            .where(NewsItem.is_published == True)
            .order_by(NewsItem.published_at.desc())
            .offset(skip)
            .limit(limit)
            .options(selectinload(NewsItem.cover_image))
        )
        result = await db.execute(query)
        return result.scalars().all()

    async def get_breaking_news(self, db: AsyncSession) -> List[NewsItem]:
        """Queries the database layout for items flagged as active, urgent breaking news bulletins."""
        query = (
            select(NewsItem)
            .where(and_(NewsItem.is_breaking_news == True, NewsItem.is_published == True))
            .order_by(NewsItem.published_at.desc())
            .options(selectinload(NewsItem.cover_image))
        )
        result = await db.execute(query)
        return result.scalars().all()


# Instantiated singletons for export throughout the layer
iota_service = CRUDiotaService(iotaService)
article = CRUDArticle(Article)
news_item = CRUDNewsItem(NewsItem)