from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    email = Column(String, primary_key=False )
    name = Column(String, primary_key=False )
    password_hash = Column(String, primary_key=False )
    is_active = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )
    updated_at = Column(DateTime, primary_key=False )


class Roles(Base):
    __tablename__ = 'roles'
    id = Column(Integer, primary_key=True, autoincrement=True )
    name = Column(String, primary_key=False )
    description = Column(String, primary_key=False )
    is_custom = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Permissions(Base):
    __tablename__ = 'permissions'
    id = Column(Integer, primary_key=True, autoincrement=True )
    name = Column(String, primary_key=False )
    description = Column(String, primary_key=False )


class UserRoles(Base):
    __tablename__ = 'user_roles'
    user_id = Column(Integer, primary_key=True )
    role_id = Column(Integer, primary_key=True )
    assigned_by_id = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class RolePermissions(Base):
    __tablename__ = 'role_permissions'
    role_id = Column(Integer, primary_key=True )
    permission_id = Column(Integer, primary_key=True )


class Candidates(Base):
    __tablename__ = 'candidates'
    id = Column(Integer, primary_key=True, autoincrement=True )
    first_name = Column(String, primary_key=False )
    last_name = Column(String, primary_key=False )
    email = Column(String, primary_key=False )
    phone = Column(String, primary_key=False )
    current_stage = Column(String, primary_key=False )
    resume_storage_path = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class ResumeData(Base):
    __tablename__ = 'resume_data'
    id = Column(Integer, primary_key=True, autoincrement=True )
    candidate_id = Column(Integer, primary_key=False )
    parsed_data = Column(String, primary_key=False )
    original_file_name = Column(String, primary_key=False )
    parsing_date = Column(DateTime, primary_key=False )


class Interviews(Base):
    __tablename__ = 'interviews'
    id = Column(Integer, primary_key=True, autoincrement=True )
    candidate_id = Column(Integer, primary_key=False )
    scheduler_id = Column(Integer, primary_key=False )
    round_type = Column(String, primary_key=False )
    start_time = Column(DateTime, primary_key=False )
    google_meet_link = Column(String, primary_key=False )
    status = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class InterviewerAssignments(Base):
    __tablename__ = 'interviewer_assignments'
    interview_id = Column(Integer, primary_key=True )
    interviewer_id = Column(Integer, primary_key=True )
    feedback_submitted = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Feedbacks(Base):
    __tablename__ = 'feedbacks'
    id = Column(Integer, primary_key=True, autoincrement=True )
    interview_id = Column(Integer, primary_key=False )
    interviewer_id = Column(Integer, primary_key=False )
    technical_score = Column(Integer, primary_key=False )
    communication_score = Column(Integer, primary_key=False )
    recommendation = Column(String, primary_key=False )
    comments = Column(String, primary_key=False )
    submission_date = Column(DateTime, primary_key=False )


class FeedbackTokens(Base):
    __tablename__ = 'feedback_tokens'
    id = Column(Integer, primary_key=True, autoincrement=True )
    feedback_id = Column(Integer, primary_key=False )
    token = Column(String, primary_key=False )
    expires_at = Column(DateTime, primary_key=False )


class ActivityLogs(Base):
    __tablename__ = 'activity_logs'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    action = Column(String, primary_key=False )
    target_entity = Column(String, primary_key=False )
    target_id = Column(Integer, primary_key=False )
    details = Column(String, primary_key=False )
    timestamp = Column(DateTime, primary_key=False )


