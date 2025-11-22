from typing import Optional
import datetime

from sqlalchemy import Column, ForeignKeyConstraint, Index, String, TIMESTAMP, Table, Text, text
from sqlalchemy.dialects.mysql import INTEGER, TINYINT
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship

class Base(DeclarativeBase):
    pass


class Callerinfos(Base):
    __tablename__ = 'callerinfos'

    id: Mapped[int] = mapped_column(INTEGER(10), primary_key=True)
    caller_id: Mapped[str] = mapped_column(String(255), nullable=False)
    telephone: Mapped[str] = mapped_column(String(255), nullable=False)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    age: Mapped[int] = mapped_column(INTEGER(11), nullable=False)
    age_category: Mapped[str] = mapped_column(String(255), nullable=False)
    called_helpline_before: Mapped[str] = mapped_column(String(255), nullable=False)
    district: Mapped[str] = mapped_column(String(255), nullable=False)
    sex: Mapped[str] = mapped_column(String(255), nullable=False)
    medication: Mapped[str] = mapped_column(String(255), nullable=False)
    medication_details: Mapped[str] = mapped_column(String(255), nullable=False)
    therapeutics_service: Mapped[str] = mapped_column(String(255), nullable=False)
    therapeutics_service_details: Mapped[str] = mapped_column(String(255), nullable=False)
    problem_description: Mapped[str] = mapped_column(String(255), nullable=False)
    symptom: Mapped[str] = mapped_column(String(255), nullable=False)
    action_taken: Mapped[str] = mapped_column(String(255), nullable=False)
    risk_assessment: Mapped[str] = mapped_column(String(255), nullable=False)
    issue_of_counseling: Mapped[str] = mapped_column(String(255), nullable=False)
    reffred_service: Mapped[str] = mapped_column(String(255), nullable=False)
    reason_for_reffred: Mapped[str] = mapped_column(String(255), nullable=False)
    service_center_name: Mapped[str] = mapped_column(String(255), nullable=False)
    service_center_address: Mapped[str] = mapped_column(String(255), nullable=False)
    call_duration: Mapped[str] = mapped_column(String(255), nullable=False)
    user_id: Mapped[int] = mapped_column(INTEGER(10), nullable=False)
    created_at: Mapped[datetime.datetime] = mapped_column(TIMESTAMP, nullable=False, server_default=text("'0000-00-00 00:00:00'"))
    updated_at: Mapped[datetime.datetime] = mapped_column(TIMESTAMP, nullable=False, server_default=text("'0000-00-00 00:00:00'"))
    marital_status: Mapped[str] = mapped_column(String(25), nullable=False, server_default=text("'Not asked'"))
    counseling_service_rating: Mapped[str] = mapped_column(String(255), nullable=False)
    how_did_you_hear: Mapped[str] = mapped_column(String(255), nullable=False)
    call_types: Mapped[str] = mapped_column(String(255), nullable=False)
    data_inputted_by: Mapped[str] = mapped_column(String(255), nullable=False)
    data_verified_by: Mapped[str] = mapped_column(String(255), nullable=False)
    data_verified_date: Mapped[str] = mapped_column(String(255), nullable=False)
    thana: Mapped[Optional[str]] = mapped_column(String(255))
    nationality: Mapped[Optional[str]] = mapped_column(String(255))
    camp: Mapped[Optional[str]] = mapped_column(String(255))


class Comments(Base):
    __tablename__ = 'comments'

    id: Mapped[int] = mapped_column(INTEGER(10), primary_key=True)
    post_id: Mapped[int] = mapped_column(INTEGER(10), nullable=False)
    user_id: Mapped[int] = mapped_column(INTEGER(10), nullable=False)
    content: Mapped[str] = mapped_column(Text, nullable=False)
    created_at: Mapped[datetime.datetime] = mapped_column(TIMESTAMP, nullable=False, server_default=text("'0000-00-00 00:00:00'"))
    updated_at: Mapped[datetime.datetime] = mapped_column(TIMESTAMP, nullable=False, server_default=text("'0000-00-00 00:00:00'"))
    parent_id: Mapped[Optional[int]] = mapped_column(INTEGER(10))


class Districts(Base):
    __tablename__ = 'districts'

    id: Mapped[int] = mapped_column(INTEGER(10), primary_key=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    division: Mapped[str] = mapped_column(String(255), nullable=False)
    created_at: Mapped[datetime.datetime] = mapped_column(TIMESTAMP, nullable=False, server_default=text("'0000-00-00 00:00:00'"))
    updated_at: Mapped[datetime.datetime] = mapped_column(TIMESTAMP, nullable=False, server_default=text("'0000-00-00 00:00:00'"))


class Groups(Base):
    __tablename__ = 'groups'
    __table_args__ = (
        Index('groups_name_unique', 'name', unique=True),
    )

    id: Mapped[int] = mapped_column(INTEGER(10), primary_key=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    created_at: Mapped[datetime.datetime] = mapped_column(TIMESTAMP, nullable=False, server_default=text("'0000-00-00 00:00:00'"))
    updated_at: Mapped[datetime.datetime] = mapped_column(TIMESTAMP, nullable=False, server_default=text("'0000-00-00 00:00:00'"))
    permissions: Mapped[Optional[str]] = mapped_column(Text)


t_migrations = Table(
    'migrations', Base.metadata,
    Column('migration', String(255), nullable=False),
    Column('batch', INTEGER(11), nullable=False)
)


class Postcategories(Base):
    __tablename__ = 'postcategories'

    id: Mapped[int] = mapped_column(INTEGER(10), primary_key=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    description: Mapped[str] = mapped_column(String(255), nullable=False)
    created_at: Mapped[datetime.datetime] = mapped_column(TIMESTAMP, nullable=False, server_default=text("'0000-00-00 00:00:00'"))
    updated_at: Mapped[datetime.datetime] = mapped_column(TIMESTAMP, nullable=False, server_default=text("'0000-00-00 00:00:00'"))

    post_postcategory: Mapped[list['PostPostcategory']] = relationship('PostPostcategory', back_populates='postcategory')


class Posts(Base):
    __tablename__ = 'posts'

    id: Mapped[int] = mapped_column(INTEGER(10), primary_key=True)
    user_id: Mapped[int] = mapped_column(INTEGER(10), nullable=False)
    title: Mapped[str] = mapped_column(String(255), nullable=False)
    slug: Mapped[str] = mapped_column(String(255), nullable=False)
    content: Mapped[str] = mapped_column(Text, nullable=False)
    created_at: Mapped[datetime.datetime] = mapped_column(TIMESTAMP, nullable=False, server_default=text("'0000-00-00 00:00:00'"))
    updated_at: Mapped[datetime.datetime] = mapped_column(TIMESTAMP, nullable=False, server_default=text("'0000-00-00 00:00:00'"))
    meta_title: Mapped[Optional[str]] = mapped_column(String(255))
    meta_description: Mapped[Optional[str]] = mapped_column(String(255))
    meta_keywords: Mapped[Optional[str]] = mapped_column(String(255))
    tags: Mapped[Optional[str]] = mapped_column(String(255))

    post_postcategory: Mapped[list['PostPostcategory']] = relationship('PostPostcategory', back_populates='post')


class Referrals(Base):
    __tablename__ = 'referrals'

    id: Mapped[int] = mapped_column(INTEGER(10), primary_key=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    address: Mapped[str] = mapped_column(String(255), nullable=False)
    district_id: Mapped[int] = mapped_column(INTEGER(11), nullable=False)
    district_name: Mapped[str] = mapped_column(String(255), nullable=False)
    thana_id: Mapped[int] = mapped_column(INTEGER(11), nullable=False)
    thana_name: Mapped[str] = mapped_column(String(255), nullable=False)
    created_at: Mapped[datetime.datetime] = mapped_column(TIMESTAMP, nullable=False, server_default=text("'0000-00-00 00:00:00'"))
    updated_at: Mapped[datetime.datetime] = mapped_column(TIMESTAMP, nullable=False, server_default=text("'0000-00-00 00:00:00'"))


class Thanas(Base):
    __tablename__ = 'thanas'

    id: Mapped[int] = mapped_column(INTEGER(10), primary_key=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    district_id: Mapped[int] = mapped_column(INTEGER(11), nullable=False)
    district_name: Mapped[str] = mapped_column(String(255), nullable=False)
    created_at: Mapped[datetime.datetime] = mapped_column(TIMESTAMP, nullable=False, server_default=text("'0000-00-00 00:00:00'"))
    updated_at: Mapped[datetime.datetime] = mapped_column(TIMESTAMP, nullable=False, server_default=text("'0000-00-00 00:00:00'"))


class Throttle(Base):
    __tablename__ = 'throttle'
    __table_args__ = (
        Index('throttle_user_id_index', 'user_id'),
    )

    id: Mapped[int] = mapped_column(INTEGER(10), primary_key=True)
    attempts: Mapped[int] = mapped_column(INTEGER(11), nullable=False, server_default=text('0'))
    suspended: Mapped[int] = mapped_column(TINYINT(1), nullable=False, server_default=text('0'))
    banned: Mapped[int] = mapped_column(TINYINT(1), nullable=False, server_default=text('0'))
    user_id: Mapped[Optional[int]] = mapped_column(INTEGER(10))
    ip_address: Mapped[Optional[str]] = mapped_column(String(255))
    last_attempt_at: Mapped[Optional[datetime.datetime]] = mapped_column(TIMESTAMP)
    suspended_at: Mapped[Optional[datetime.datetime]] = mapped_column(TIMESTAMP)
    banned_at: Mapped[Optional[datetime.datetime]] = mapped_column(TIMESTAMP)


class Users(Base):
    __tablename__ = 'users'
    __table_args__ = (
        Index('users_activation_code_index', 'activation_code'),
        Index('users_email_unique', 'email', unique=True),
        Index('users_reset_password_code_index', 'reset_password_code')
    )

    id: Mapped[int] = mapped_column(INTEGER(10), primary_key=True)
    email: Mapped[str] = mapped_column(String(255), nullable=False)
    password: Mapped[str] = mapped_column(String(255), nullable=False)
    activated: Mapped[int] = mapped_column(TINYINT(1), nullable=False, server_default=text('0'))
    created_at: Mapped[datetime.datetime] = mapped_column(TIMESTAMP, nullable=False, server_default=text("'0000-00-00 00:00:00'"))
    updated_at: Mapped[datetime.datetime] = mapped_column(TIMESTAMP, nullable=False, server_default=text("'0000-00-00 00:00:00'"))
    permissions: Mapped[Optional[str]] = mapped_column(Text)
    activation_code: Mapped[Optional[str]] = mapped_column(String(255))
    activated_at: Mapped[Optional[datetime.datetime]] = mapped_column(TIMESTAMP)
    last_login: Mapped[Optional[datetime.datetime]] = mapped_column(TIMESTAMP)
    persist_code: Mapped[Optional[str]] = mapped_column(String(255))
    reset_password_code: Mapped[Optional[str]] = mapped_column(String(255))
    first_name: Mapped[Optional[str]] = mapped_column(String(255))
    last_name: Mapped[Optional[str]] = mapped_column(String(255))
    deleted_at: Mapped[Optional[datetime.datetime]] = mapped_column(TIMESTAMP)
    website: Mapped[Optional[str]] = mapped_column(String(255))
    country: Mapped[Optional[str]] = mapped_column(String(255))
    gravatar: Mapped[Optional[str]] = mapped_column(String(255))


class UsersGroups(Base):
    __tablename__ = 'users_groups'

    user_id: Mapped[int] = mapped_column(INTEGER(10), primary_key=True)
    group_id: Mapped[int] = mapped_column(INTEGER(10), primary_key=True)


class PostPostcategory(Base):
    __tablename__ = 'post_postcategory'
    __table_args__ = (
        ForeignKeyConstraint(['post_id'], ['posts.id'], ondelete='CASCADE', name='post_postcategory_post_id_foreign'),
        ForeignKeyConstraint(['postcategory_id'], ['postcategories.id'], ondelete='CASCADE', name='post_postcategory_postcategory_id_foreign'),
        Index('post_postcategory_post_id_index', 'post_id'),
        Index('post_postcategory_postcategory_id_index', 'postcategory_id')
    )

    id: Mapped[int] = mapped_column(INTEGER(10), primary_key=True)
    post_id: Mapped[int] = mapped_column(INTEGER(10), nullable=False)
    postcategory_id: Mapped[int] = mapped_column(INTEGER(10), nullable=False)
    created_at: Mapped[datetime.datetime] = mapped_column(TIMESTAMP, nullable=False, server_default=text("'0000-00-00 00:00:00'"))
    updated_at: Mapped[datetime.datetime] = mapped_column(TIMESTAMP, nullable=False, server_default=text("'0000-00-00 00:00:00'"))

    post: Mapped['Posts'] = relationship('Posts', back_populates='post_postcategory')
    postcategory: Mapped['Postcategories'] = relationship('Postcategories', back_populates='post_postcategory')

class Camps(Base):
    __tablename__ = 'camps'
    id: Mapped[int] = mapped_column(INTEGER(10), primary_key=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    district_id: Mapped[int] = mapped_column(INTEGER(11), nullable=False)
    district_name: Mapped[str] = mapped_column(String(255), nullable=False)
    created_at: Mapped[datetime.datetime] = mapped_column(TIMESTAMP, nullable=False, server_default=text("'0000-00-00 00:00:00'"))
    updated_at: Mapped[datetime.datetime] = mapped_column(TIMESTAMP, nullable=False, server_default=text("'0000-00-00 00:00:00'"))
