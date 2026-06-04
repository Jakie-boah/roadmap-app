from sqlalchemy import func, select, true
from sqlalchemy.dialects.postgresql import aggregate_order_by
from sqlalchemy.ext.asyncio import AsyncSession

from src.application.interfaces.reader.roadmap import RoadMapReader, RoadMapSection
from src.infrastructure.postgres.tables import group_table, item_table, section_table


class ImplRoadMapReader(RoadMapReader):
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get(self) -> list[RoadMapSection]:
        subq = select(
            func.coalesce(
                func.json_agg(
                    aggregate_order_by(
                        func.json_build_object(
                            "id", item_table.c.id,
                            "text", item_table.c.text,
                            "badge", item_table.c.badge,
                            "order_idx", item_table.c.order_idx,
                            "is_checked", item_table.c.is_checked,
                            "group_id", item_table.c.group_id,
                        ),
                        item_table.c.order_idx
                    )
                ).filter(item_table.c.id.isnot(None)),
                func.json_array()
            ).label("group_items")
        ).where(
            item_table.c.group_id == group_table.c.id
        ).lateral()

        stmt = (
            select(
                func.json_build_object(
                    "id", section_table.c.id,
                    "icon", section_table.c.icon,
                    "title", section_table.c.title,
                    "order_idx", section_table.c.order_idx,
                    "groups", func.coalesce(
                        func.json_agg(
                            aggregate_order_by(func.json_build_object(
                                "id", group_table.c.id,
                                "section_id", group_table.c.section_id,
                                "title", group_table.c.title,
                                "order_idx", group_table.c.order_idx,

                                "items", subq.c.group_items

                            ),
                                group_table.c.order_idx
                            )

                        ).filter(group_table.c.id.isnot(None)),
                        func.json_array()
                    )

                )
            ).select_from(
                section_table
                .outerjoin(
                    group_table,
                    group_table.c.section_id == section_table.c.id,

                )
                .outerjoin(
                    subq, true()
                )
            )
            .order_by(section_table.c.order_idx)
            .group_by(section_table.c.id)
        )
        result = await self.session.execute(stmt)
        return result.scalars().all()
