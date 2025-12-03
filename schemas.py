from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    name: Optional[str]=None
    password_hash: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    name: Optional[str]=None
    password_hash: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Roles(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    is_custom: Optional[int]=None
    created_at: Optional[Any]=None


class ReadRoles(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    is_custom: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Permissions(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None


class ReadPermissions(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    class Config:
        from_attributes = True


class UserRoles(BaseModel):
    user_id: int
    role_id: int
    assigned_by_id: Optional[int]=None
    created_at: Optional[Any]=None


class ReadUserRoles(BaseModel):
    user_id: int
    role_id: int
    assigned_by_id: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class RolePermissions(BaseModel):
    role_id: int
    permission_id: int


class ReadRolePermissions(BaseModel):
    role_id: int
    permission_id: int
    class Config:
        from_attributes = True


class Candidates(BaseModel):
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    current_stage: Optional[str]=None
    resume_storage_path: Optional[str]=None
    created_at: Optional[Any]=None


class ReadCandidates(BaseModel):
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    current_stage: Optional[str]=None
    resume_storage_path: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class ResumeData(BaseModel):
    candidate_id: Optional[int]=None
    parsed_data: Optional[str]=None
    original_file_name: Optional[str]=None
    parsing_date: Optional[Any]=None


class ReadResumeData(BaseModel):
    candidate_id: Optional[int]=None
    parsed_data: Optional[str]=None
    original_file_name: Optional[str]=None
    parsing_date: Optional[Any]=None
    class Config:
        from_attributes = True


class Interviews(BaseModel):
    candidate_id: Optional[int]=None
    scheduler_id: Optional[int]=None
    round_type: Optional[str]=None
    start_time: Optional[Any]=None
    google_meet_link: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None


class ReadInterviews(BaseModel):
    candidate_id: Optional[int]=None
    scheduler_id: Optional[int]=None
    round_type: Optional[str]=None
    start_time: Optional[Any]=None
    google_meet_link: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class InterviewerAssignments(BaseModel):
    interview_id: int
    interviewer_id: int
    feedback_submitted: Optional[int]=None
    created_at: Optional[Any]=None


class ReadInterviewerAssignments(BaseModel):
    interview_id: int
    interviewer_id: int
    feedback_submitted: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Feedbacks(BaseModel):
    interview_id: Optional[int]=None
    interviewer_id: Optional[int]=None
    technical_score: Optional[int]=None
    communication_score: Optional[int]=None
    recommendation: Optional[str]=None
    comments: Optional[str]=None
    submission_date: Optional[Any]=None


class ReadFeedbacks(BaseModel):
    interview_id: Optional[int]=None
    interviewer_id: Optional[int]=None
    technical_score: Optional[int]=None
    communication_score: Optional[int]=None
    recommendation: Optional[str]=None
    comments: Optional[str]=None
    submission_date: Optional[Any]=None
    class Config:
        from_attributes = True


class FeedbackTokens(BaseModel):
    feedback_id: Optional[int]=None
    token: Optional[str]=None
    expires_at: Optional[Any]=None


class ReadFeedbackTokens(BaseModel):
    feedback_id: Optional[int]=None
    token: Optional[str]=None
    expires_at: Optional[Any]=None
    class Config:
        from_attributes = True


class ActivityLogs(BaseModel):
    user_id: Optional[int]=None
    action: Optional[str]=None
    target_entity: Optional[str]=None
    target_id: Optional[int]=None
    details: Optional[str]=None
    timestamp: Optional[Any]=None


class ReadActivityLogs(BaseModel):
    user_id: Optional[int]=None
    action: Optional[str]=None
    target_entity: Optional[str]=None
    target_id: Optional[int]=None
    details: Optional[str]=None
    timestamp: Optional[Any]=None
    class Config:
        from_attributes = True




class PutResumeDataId(BaseModel):
    id: int = Field(...)
    candidate_id: Optional[int]=None
    parsed_data: Optional[str]=None
    original_file_name: Optional[str]=None
    parsing_date: Optional[str]=None

    class Config:
        from_attributes = True



class PostFeedbackTokens(BaseModel):
    feedback_id: Optional[int]=None
    token: Optional[str]=None
    expires_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutInterviewerAssignmentsInterviewId(BaseModel):
    interview_id: int = Field(...)
    interviewer_id: int = Field(...)
    feedback_submitted: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostRoles(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    is_custom: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostFeedbacks(BaseModel):
    interview_id: Optional[int]=None
    interviewer_id: Optional[int]=None
    technical_score: Optional[int]=None
    communication_score: Optional[int]=None
    recommendation: Optional[str]=None
    comments: Optional[str]=None
    submission_date: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    name: Optional[str]=None
    password_hash: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutRolePermissionsRoleId(BaseModel):
    role_id: int = Field(...)
    permission_id: int = Field(...)

    class Config:
        from_attributes = True



class PostCandidates(BaseModel):
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    current_stage: Optional[str]=None
    resume_storage_path: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostInterviews(BaseModel):
    candidate_id: Optional[int]=None
    scheduler_id: Optional[int]=None
    round_type: Optional[str]=None
    start_time: Optional[str]=None
    google_meet_link: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutFeedbacksId(BaseModel):
    id: int = Field(...)
    interview_id: Optional[int]=None
    interviewer_id: Optional[int]=None
    technical_score: Optional[int]=None
    communication_score: Optional[int]=None
    recommendation: Optional[str]=None
    comments: Optional[str]=None
    submission_date: Optional[str]=None

    class Config:
        from_attributes = True



class PutActivityLogsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    action: Optional[str]=None
    target_entity: Optional[str]=None
    target_id: Optional[int]=None
    details: Optional[str]=None
    timestamp: Optional[str]=None

    class Config:
        from_attributes = True



class PostInterviewerAssignments(BaseModel):
    interview_id: int = Field(...)
    interviewer_id: int = Field(...)
    feedback_submitted: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostActivityLogs(BaseModel):
    user_id: Optional[int]=None
    action: Optional[str]=None
    target_entity: Optional[str]=None
    target_id: Optional[int]=None
    details: Optional[str]=None
    timestamp: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserRolesUserId(BaseModel):
    user_id: int = Field(...)
    role_id: int = Field(...)
    assigned_by_id: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserRoles(BaseModel):
    user_id: int = Field(...)
    role_id: int = Field(...)
    assigned_by_id: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostPermissions(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None

    class Config:
        from_attributes = True



class PutFeedbackTokensId(BaseModel):
    id: int = Field(...)
    feedback_id: Optional[int]=None
    token: Optional[str]=None
    expires_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutRolesId(BaseModel):
    id: int = Field(...)
    name: Optional[str]=None
    description: Optional[str]=None
    is_custom: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutPermissionsId(BaseModel):
    id: int = Field(...)
    name: Optional[str]=None
    description: Optional[str]=None

    class Config:
        from_attributes = True



class PutCandidatesId(BaseModel):
    id: int = Field(...)
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    current_stage: Optional[str]=None
    resume_storage_path: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutInterviewsId(BaseModel):
    id: int = Field(...)
    candidate_id: Optional[int]=None
    scheduler_id: Optional[int]=None
    round_type: Optional[str]=None
    start_time: Optional[str]=None
    google_meet_link: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostResumeData(BaseModel):
    candidate_id: Optional[int]=None
    parsed_data: Optional[str]=None
    original_file_name: Optional[str]=None
    parsing_date: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    name: Optional[str]=None
    password_hash: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostRolePermissions(BaseModel):
    role_id: int = Field(...)
    permission_id: int = Field(...)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUserRolesUserIdQueryParams(BaseModel):
    """Query parameter validation for get_user_roles_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class DeleteUserRolesUserIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_roles_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class GetInterviewerAssignmentsInterviewIdQueryParams(BaseModel):
    """Query parameter validation for get_interviewer_assignments_interview_id"""
    interview_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class DeletePermissionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_permissions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRolePermissionsRoleIdQueryParams(BaseModel):
    """Query parameter validation for get_role_permissions_role_id"""
    role_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class GetRolesIdQueryParams(BaseModel):
    """Query parameter validation for get_roles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCandidatesIdQueryParams(BaseModel):
    """Query parameter validation for get_candidates_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteInterviewsIdQueryParams(BaseModel):
    """Query parameter validation for delete_interviews_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetActivityLogsIdQueryParams(BaseModel):
    """Query parameter validation for get_activity_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteActivityLogsIdQueryParams(BaseModel):
    """Query parameter validation for delete_activity_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetInterviewsIdQueryParams(BaseModel):
    """Query parameter validation for get_interviews_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPermissionsIdQueryParams(BaseModel):
    """Query parameter validation for get_permissions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetFeedbacksIdQueryParams(BaseModel):
    """Query parameter validation for get_feedbacks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetFeedbackTokensIdQueryParams(BaseModel):
    """Query parameter validation for get_feedback_tokens_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetResumeDataIdQueryParams(BaseModel):
    """Query parameter validation for get_resume_data_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteInterviewerAssignmentsInterviewIdQueryParams(BaseModel):
    """Query parameter validation for delete_interviewer_assignments_interview_id"""
    interview_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class DeleteRolesIdQueryParams(BaseModel):
    """Query parameter validation for delete_roles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteFeedbackTokensIdQueryParams(BaseModel):
    """Query parameter validation for delete_feedback_tokens_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRolePermissionsRoleIdQueryParams(BaseModel):
    """Query parameter validation for delete_role_permissions_role_id"""
    role_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class DeleteCandidatesIdQueryParams(BaseModel):
    """Query parameter validation for delete_candidates_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteFeedbacksIdQueryParams(BaseModel):
    """Query parameter validation for delete_feedbacks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteResumeDataIdQueryParams(BaseModel):
    """Query parameter validation for delete_resume_data_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
