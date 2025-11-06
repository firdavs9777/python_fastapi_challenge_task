from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models import Post
from app.schemas import PostCreate, PostUpdate
from typing import Optional

async def create_post(db: AsyncSession, post: PostCreate) -> Post:
    db_post = Post(title=post.title, content=post.content)
    db.add(db_post)
    await db.commit()
    await db.refresh(db_post)
    return db_post

async def get_post(db: AsyncSession, post_id: int) -> Optional[Post]:
    result = await db.execute(select(Post).where(Post.id == post_id))
    return result.scalar_one_or_none()

async def get_posts(db: AsyncSession, skip: int = 0, limit: int = 10):
    result = await db.execute(select(Post).offset(skip).limit(limit))
    return result.scalars().all()

async def update_post(db: AsyncSession, post_id: int, post_update: PostUpdate) -> Optional[Post]:
    db_post = await get_post(db, post_id)
    if not db_post:
        return None
    
    if post_update.title:
        db_post.title = post_update.title
    if post_update.content:
        db_post.content = post_update.content
    
    await db.commit()
    await db.refresh(db_post)
    return db_post

async def delete_post(db: AsyncSession, post_id: int) -> bool:
    db_post = await get_post(db, post_id)
    if not db_post:
        return False
    
    await db.delete(db_post)
    await db.commit()
    return True