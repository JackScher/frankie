from datetime import datetime
from sqlalchemy import DateTime, func, String, Boolean
from sqlalchemy.orm import declarative_mixin, Mapped, mapped_column

from .utils import gen_uuid


@declarative_mixin
class TimestampMixin:
    """
    Mixin that adds timestamps for tracing record creation and update.

    - `created_at` is set automatically while first record insert.
    - `updated_at` is set automatically while every record insert.
    """
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
        index=True,
        doc="Record creation timestamp(UTC)"
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),        
        nullable=False,
        index=True,
        doc="Record last update timestamp(UTC)"
    )


@declarative_mixin
class PKMixin:
    """
    Mixin that adds keys to identify record.

    `id` is set automatically for internal usage while first record insert.
    `pid` is set automatically for public usage while first record insert.
    """
    id: Mapped[int] = mapped_column(
        primary_key=True, 
        autoincrement=True, 
        doc="Record unique identifier"
    )
    pid: Mapped[str] = mapped_column(
        String(36),
        nullable=False,
        default=lambda: gen_uuid(),
        index=True,
        doc="Record public identifier"
    )


@declarative_mixin
class StateMixin:
    """
    Mixin that stores record status
    """
    is_active: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=True,
        doc="Record status."
    )

    def toggle_active(self):
        self.is_active = not self.is_active


@declarative_mixin
class CommonFieldsMixin(PKMixin, TimestampMixin, StateMixin):
    """
    Composite mixin including:

    `id` internal auto-incrementing primary key;
    `pid` public key(for APIs);
    `created_at / updated_at` timestamps for audit trail;
    `is_active` record status that is used instead of delete;
    """

    def __repr__(self):
        return f"{self.__class__.__name__}\npid: {getattr(self, "pid", None)},\ncreated at: {getattr(self, "created_at", None)},\nupdated at: {getattr(self, "updated_at", None)}"
