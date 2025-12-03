from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return None
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_user_roles_user_id(db: Session, user_id: int):

    query = db.query(models.UserRoles)
    query = query.filter(and_(models.UserRoles.user_id == user_id))

    user_roles_one = query.first()

    user_roles_one = (
        (
            user_roles_one.to_dict()
            if hasattr(user_roles_one, "to_dict")
            else vars(user_roles_one)
        )
        if user_roles_one
        else user_roles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_roles_one": user_roles_one},
    }
    return res


async def delete_user_roles_user_id(db: Session, user_id: int):

    query = db.query(models.UserRoles)
    query = query.filter(and_(models.UserRoles.user_id == user_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        user_roles_deleted = record_to_delete.to_dict()
    else:
        user_roles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_roles_deleted": user_roles_deleted},
    }
    return res


async def put_resume_data_id(db: Session, raw_data: schemas.PutResumeDataId):
    id: int = raw_data.id
    candidate_id: int = raw_data.candidate_id
    parsed_data: str = raw_data.parsed_data
    original_file_name: str = raw_data.original_file_name
    parsing_date: str = convert_to_datetime(raw_data.parsing_date)

    query = db.query(models.ResumeData)
    query = query.filter(and_(models.ResumeData.id == id))
    resume_data_edited_record = query.first()

    if resume_data_edited_record:
        for key, value in {
            "id": id,
            "parsed_data": parsed_data,
            "candidate_id": candidate_id,
            "parsing_date": parsing_date,
            "original_file_name": original_file_name,
        }.items():
            setattr(resume_data_edited_record, key, value)

        db.commit()
        db.refresh(resume_data_edited_record)

        resume_data_edited_record = (
            resume_data_edited_record.to_dict()
            if hasattr(resume_data_edited_record, "to_dict")
            else vars(resume_data_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"resume_data_edited_record": resume_data_edited_record},
    }
    return res


async def get_interviewer_assignments_interview_id(db: Session, interview_id: int):

    query = db.query(models.InterviewerAssignments)
    query = query.filter(
        and_(models.InterviewerAssignments.interview_id == interview_id)
    )

    interviewer_assignments_one = query.first()

    interviewer_assignments_one = (
        (
            interviewer_assignments_one.to_dict()
            if hasattr(interviewer_assignments_one, "to_dict")
            else vars(interviewer_assignments_one)
        )
        if interviewer_assignments_one
        else interviewer_assignments_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"interviewer_assignments_one": interviewer_assignments_one},
    }
    return res


async def get_resume_data(db: Session):

    query = db.query(models.ResumeData)

    resume_data_all = query.all()
    resume_data_all = (
        [new_data.to_dict() for new_data in resume_data_all]
        if resume_data_all
        else resume_data_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"resume_data_all": resume_data_all},
    }
    return res


async def post_feedback_tokens(db: Session, raw_data: schemas.PostFeedbackTokens):
    feedback_id: int = raw_data.feedback_id
    token: str = raw_data.token
    expires_at: str = convert_to_datetime(raw_data.expires_at)

    record_to_be_added = {
        "token": token,
        "expires_at": expires_at,
        "feedback_id": feedback_id,
    }
    new_feedback_tokens = models.FeedbackTokens(**record_to_be_added)
    db.add(new_feedback_tokens)
    db.commit()
    db.refresh(new_feedback_tokens)
    feedback_tokens_inserted_record = new_feedback_tokens.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"feedback_tokens_inserted_record": feedback_tokens_inserted_record},
    }
    return res


async def put_interviewer_assignments_interview_id(
    db: Session, raw_data: schemas.PutInterviewerAssignmentsInterviewId
):
    interview_id: int = raw_data.interview_id
    interviewer_id: int = raw_data.interviewer_id
    feedback_submitted: int = raw_data.feedback_submitted
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.InterviewerAssignments)
    query = query.filter(
        and_(models.InterviewerAssignments.interview_id == interview_id)
    )
    interviewer_assignments_edited_record = query.first()

    if interviewer_assignments_edited_record:
        for key, value in {
            "created_at": created_at,
            "interview_id": interview_id,
            "interviewer_id": interviewer_id,
            "feedback_submitted": feedback_submitted,
        }.items():
            setattr(interviewer_assignments_edited_record, key, value)

        db.commit()
        db.refresh(interviewer_assignments_edited_record)

        interviewer_assignments_edited_record = (
            interviewer_assignments_edited_record.to_dict()
            if hasattr(interviewer_assignments_edited_record, "to_dict")
            else vars(interviewer_assignments_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "interviewer_assignments_edited_record": interviewer_assignments_edited_record
        },
    }
    return res


async def get_feedback_tokens(db: Session):

    query = db.query(models.FeedbackTokens)

    feedback_tokens_all = query.all()
    feedback_tokens_all = (
        [new_data.to_dict() for new_data in feedback_tokens_all]
        if feedback_tokens_all
        else feedback_tokens_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"feedback_tokens_all": feedback_tokens_all},
    }
    return res


async def post_roles(db: Session, raw_data: schemas.PostRoles):
    name: str = raw_data.name
    description: str = raw_data.description
    is_custom: int = raw_data.is_custom
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "name": name,
        "is_custom": is_custom,
        "created_at": created_at,
        "description": description,
    }
    new_roles = models.Roles(**record_to_be_added)
    db.add(new_roles)
    db.commit()
    db.refresh(new_roles)
    roles_inserted_record = new_roles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_inserted_record": roles_inserted_record},
    }
    return res


async def delete_permissions_id(db: Session, id: int):

    query = db.query(models.Permissions)
    query = query.filter(and_(models.Permissions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        permissions_deleted = record_to_delete.to_dict()
    else:
        permissions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"permissions_deleted": permissions_deleted},
    }
    return res


async def post_feedbacks(db: Session, raw_data: schemas.PostFeedbacks):
    interview_id: int = raw_data.interview_id
    interviewer_id: int = raw_data.interviewer_id
    technical_score: int = raw_data.technical_score
    communication_score: int = raw_data.communication_score
    recommendation: str = raw_data.recommendation
    comments: str = raw_data.comments
    submission_date: str = convert_to_datetime(raw_data.submission_date)

    record_to_be_added = {
        "comments": comments,
        "interview_id": interview_id,
        "interviewer_id": interviewer_id,
        "recommendation": recommendation,
        "submission_date": submission_date,
        "technical_score": technical_score,
        "communication_score": communication_score,
    }
    new_feedbacks = models.Feedbacks(**record_to_be_added)
    db.add(new_feedbacks)
    db.commit()
    db.refresh(new_feedbacks)
    feedbacks_inserted_record = new_feedbacks.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"feedbacks_inserted_record": feedbacks_inserted_record},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    name: str = raw_data.name
    password_hash: str = raw_data.password_hash
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "name": name,
        "email": email,
        "is_active": is_active,
        "created_at": created_at,
        "updated_at": updated_at,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def get_role_permissions_role_id(db: Session, role_id: int):

    query = db.query(models.RolePermissions)
    query = query.filter(and_(models.RolePermissions.role_id == role_id))

    role_permissions_one = query.first()

    role_permissions_one = (
        (
            role_permissions_one.to_dict()
            if hasattr(role_permissions_one, "to_dict")
            else vars(role_permissions_one)
        )
        if role_permissions_one
        else role_permissions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"role_permissions_one": role_permissions_one},
    }
    return res


async def get_permissions(db: Session):

    query = db.query(models.Permissions)

    permissions_all = query.all()
    permissions_all = (
        [new_data.to_dict() for new_data in permissions_all]
        if permissions_all
        else permissions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"permissions_all": permissions_all},
    }
    return res


async def get_roles_id(db: Session, id: int):

    query = db.query(models.Roles)
    query = query.filter(and_(models.Roles.id == id))

    roles_one = query.first()

    roles_one = (
        (roles_one.to_dict() if hasattr(roles_one, "to_dict") else vars(roles_one))
        if roles_one
        else roles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_one": roles_one},
    }
    return res


async def put_role_permissions_role_id(
    db: Session, raw_data: schemas.PutRolePermissionsRoleId
):
    role_id: int = raw_data.role_id
    permission_id: int = raw_data.permission_id

    query = db.query(models.RolePermissions)
    query = query.filter(and_(models.RolePermissions.role_id == role_id))
    role_permissions_edited_record = query.first()

    if role_permissions_edited_record:
        for key, value in {"role_id": role_id, "permission_id": permission_id}.items():
            setattr(role_permissions_edited_record, key, value)

        db.commit()
        db.refresh(role_permissions_edited_record)

        role_permissions_edited_record = (
            role_permissions_edited_record.to_dict()
            if hasattr(role_permissions_edited_record, "to_dict")
            else vars(role_permissions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"role_permissions_edited_record": role_permissions_edited_record},
    }
    return res


async def get_candidates(db: Session):

    query = db.query(models.Candidates)

    candidates_all = query.all()
    candidates_all = (
        [new_data.to_dict() for new_data in candidates_all]
        if candidates_all
        else candidates_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"candidates_all": candidates_all},
    }
    return res


async def get_candidates_id(db: Session, id: int):

    query = db.query(models.Candidates)
    query = query.filter(and_(models.Candidates.id == id))

    candidates_one = query.first()

    candidates_one = (
        (
            candidates_one.to_dict()
            if hasattr(candidates_one, "to_dict")
            else vars(candidates_one)
        )
        if candidates_one
        else candidates_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"candidates_one": candidates_one},
    }
    return res


async def post_candidates(db: Session, raw_data: schemas.PostCandidates):
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    email: str = raw_data.email
    phone: str = raw_data.phone
    current_stage: str = raw_data.current_stage
    resume_storage_path: str = raw_data.resume_storage_path
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "email": email,
        "phone": phone,
        "last_name": last_name,
        "created_at": created_at,
        "first_name": first_name,
        "current_stage": current_stage,
        "resume_storage_path": resume_storage_path,
    }
    new_candidates = models.Candidates(**record_to_be_added)
    db.add(new_candidates)
    db.commit()
    db.refresh(new_candidates)
    candidates_inserted_record = new_candidates.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"candidates_inserted_record": candidates_inserted_record},
    }
    return res


async def post_interviews(db: Session, raw_data: schemas.PostInterviews):
    candidate_id: int = raw_data.candidate_id
    scheduler_id: int = raw_data.scheduler_id
    round_type: str = raw_data.round_type
    start_time: str = convert_to_datetime(raw_data.start_time)
    google_meet_link: str = raw_data.google_meet_link
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "status": status,
        "created_at": created_at,
        "round_type": round_type,
        "start_time": start_time,
        "candidate_id": candidate_id,
        "scheduler_id": scheduler_id,
        "google_meet_link": google_meet_link,
    }
    new_interviews = models.Interviews(**record_to_be_added)
    db.add(new_interviews)
    db.commit()
    db.refresh(new_interviews)
    interviews_inserted_record = new_interviews.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"interviews_inserted_record": interviews_inserted_record},
    }
    return res


async def get_activity_logs(db: Session):

    query = db.query(models.ActivityLogs)

    activity_logs_all = query.all()
    activity_logs_all = (
        [new_data.to_dict() for new_data in activity_logs_all]
        if activity_logs_all
        else activity_logs_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activity_logs_all": activity_logs_all},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def put_feedbacks_id(db: Session, raw_data: schemas.PutFeedbacksId):
    id: int = raw_data.id
    interview_id: int = raw_data.interview_id
    interviewer_id: int = raw_data.interviewer_id
    technical_score: int = raw_data.technical_score
    communication_score: int = raw_data.communication_score
    recommendation: str = raw_data.recommendation
    comments: str = raw_data.comments
    submission_date: str = convert_to_datetime(raw_data.submission_date)

    query = db.query(models.Feedbacks)
    query = query.filter(and_(models.Feedbacks.id == id))
    feedbacks_edited_record = query.first()

    if feedbacks_edited_record:
        for key, value in {
            "id": id,
            "comments": comments,
            "interview_id": interview_id,
            "interviewer_id": interviewer_id,
            "recommendation": recommendation,
            "submission_date": submission_date,
            "technical_score": technical_score,
            "communication_score": communication_score,
        }.items():
            setattr(feedbacks_edited_record, key, value)

        db.commit()
        db.refresh(feedbacks_edited_record)

        feedbacks_edited_record = (
            feedbacks_edited_record.to_dict()
            if hasattr(feedbacks_edited_record, "to_dict")
            else vars(feedbacks_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"feedbacks_edited_record": feedbacks_edited_record},
    }
    return res


async def delete_interviews_id(db: Session, id: int):

    query = db.query(models.Interviews)
    query = query.filter(and_(models.Interviews.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        interviews_deleted = record_to_delete.to_dict()
    else:
        interviews_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"interviews_deleted": interviews_deleted},
    }
    return res


async def get_activity_logs_id(db: Session, id: int):

    query = db.query(models.ActivityLogs)
    query = query.filter(and_(models.ActivityLogs.id == id))

    activity_logs_one = query.first()

    activity_logs_one = (
        (
            activity_logs_one.to_dict()
            if hasattr(activity_logs_one, "to_dict")
            else vars(activity_logs_one)
        )
        if activity_logs_one
        else activity_logs_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activity_logs_one": activity_logs_one},
    }
    return res


async def put_activity_logs_id(db: Session, raw_data: schemas.PutActivityLogsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    action: str = raw_data.action
    target_entity: str = raw_data.target_entity
    target_id: int = raw_data.target_id
    details: str = raw_data.details
    timestamp: str = raw_data.timestamp

    query = db.query(models.ActivityLogs)
    query = query.filter(and_(models.ActivityLogs.id == id))
    activity_logs_edited_record = query.first()

    if activity_logs_edited_record:
        for key, value in {
            "id": id,
            "action": action,
            "details": details,
            "user_id": user_id,
            "target_id": target_id,
            "timestamp": timestamp,
            "target_entity": target_entity,
        }.items():
            setattr(activity_logs_edited_record, key, value)

        db.commit()
        db.refresh(activity_logs_edited_record)

        activity_logs_edited_record = (
            activity_logs_edited_record.to_dict()
            if hasattr(activity_logs_edited_record, "to_dict")
            else vars(activity_logs_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activity_logs_edited_record": activity_logs_edited_record},
    }
    return res


async def get_role_permissions(db: Session):

    query = db.query(models.RolePermissions)

    role_permissions_all = query.all()
    role_permissions_all = (
        [new_data.to_dict() for new_data in role_permissions_all]
        if role_permissions_all
        else role_permissions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"role_permissions_all": role_permissions_all},
    }
    return res


async def delete_activity_logs_id(db: Session, id: int):

    query = db.query(models.ActivityLogs)
    query = query.filter(and_(models.ActivityLogs.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        activity_logs_deleted = record_to_delete.to_dict()
    else:
        activity_logs_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activity_logs_deleted": activity_logs_deleted},
    }
    return res


async def get_user_roles(db: Session):

    query = db.query(models.UserRoles)

    user_roles_all = query.all()
    user_roles_all = (
        [new_data.to_dict() for new_data in user_roles_all]
        if user_roles_all
        else user_roles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_roles_all": user_roles_all},
    }
    return res


async def get_interviews(db: Session):

    query = db.query(models.Interviews)

    interviews_all = query.all()
    interviews_all = (
        [new_data.to_dict() for new_data in interviews_all]
        if interviews_all
        else interviews_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"interviews_all": interviews_all},
    }
    return res


async def get_feedbacks(db: Session):

    query = db.query(models.Feedbacks)

    feedbacks_all = query.all()
    feedbacks_all = (
        [new_data.to_dict() for new_data in feedbacks_all]
        if feedbacks_all
        else feedbacks_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"feedbacks_all": feedbacks_all},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_interviews_id(db: Session, id: int):

    query = db.query(models.Interviews)
    query = query.filter(and_(models.Interviews.id == id))

    interviews_one = query.first()

    interviews_one = (
        (
            interviews_one.to_dict()
            if hasattr(interviews_one, "to_dict")
            else vars(interviews_one)
        )
        if interviews_one
        else interviews_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"interviews_one": interviews_one},
    }
    return res


async def get_interviewer_assignments(db: Session):

    query = db.query(models.InterviewerAssignments)

    interviewer_assignments_all = query.all()
    interviewer_assignments_all = (
        [new_data.to_dict() for new_data in interviewer_assignments_all]
        if interviewer_assignments_all
        else interviewer_assignments_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"interviewer_assignments_all": interviewer_assignments_all},
    }
    return res


async def get_roles(db: Session):

    query = db.query(models.Roles)

    roles_all = query.all()
    roles_all = (
        [new_data.to_dict() for new_data in roles_all] if roles_all else roles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_all": roles_all},
    }
    return res


async def get_permissions_id(db: Session, id: int):

    query = db.query(models.Permissions)
    query = query.filter(and_(models.Permissions.id == id))

    permissions_one = query.first()

    permissions_one = (
        (
            permissions_one.to_dict()
            if hasattr(permissions_one, "to_dict")
            else vars(permissions_one)
        )
        if permissions_one
        else permissions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"permissions_one": permissions_one},
    }
    return res


async def get_feedbacks_id(db: Session, id: int):

    query = db.query(models.Feedbacks)
    query = query.filter(and_(models.Feedbacks.id == id))

    feedbacks_one = query.first()

    feedbacks_one = (
        (
            feedbacks_one.to_dict()
            if hasattr(feedbacks_one, "to_dict")
            else vars(feedbacks_one)
        )
        if feedbacks_one
        else feedbacks_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"feedbacks_one": feedbacks_one},
    }
    return res


async def get_feedback_tokens_id(db: Session, id: int):

    query = db.query(models.FeedbackTokens)
    query = query.filter(and_(models.FeedbackTokens.id == id))

    feedback_tokens_one = query.first()

    feedback_tokens_one = (
        (
            feedback_tokens_one.to_dict()
            if hasattr(feedback_tokens_one, "to_dict")
            else vars(feedback_tokens_one)
        )
        if feedback_tokens_one
        else feedback_tokens_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"feedback_tokens_one": feedback_tokens_one},
    }
    return res


async def post_interviewer_assignments(
    db: Session, raw_data: schemas.PostInterviewerAssignments
):
    interview_id: int = raw_data.interview_id
    interviewer_id: int = raw_data.interviewer_id
    feedback_submitted: int = raw_data.feedback_submitted
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "created_at": created_at,
        "interview_id": interview_id,
        "interviewer_id": interviewer_id,
        "feedback_submitted": feedback_submitted,
    }
    new_interviewer_assignments = models.InterviewerAssignments(**record_to_be_added)
    db.add(new_interviewer_assignments)
    db.commit()
    db.refresh(new_interviewer_assignments)
    interviewer_assignments_inserted_record = new_interviewer_assignments.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "interviewer_assignments_inserted_record": interviewer_assignments_inserted_record
        },
    }
    return res


async def get_resume_data_id(db: Session, id: int):

    query = db.query(models.ResumeData)
    query = query.filter(and_(models.ResumeData.id == id))

    resume_data_one = query.first()

    resume_data_one = (
        (
            resume_data_one.to_dict()
            if hasattr(resume_data_one, "to_dict")
            else vars(resume_data_one)
        )
        if resume_data_one
        else resume_data_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"resume_data_one": resume_data_one},
    }
    return res


async def post_activity_logs(db: Session, raw_data: schemas.PostActivityLogs):
    user_id: int = raw_data.user_id
    action: str = raw_data.action
    target_entity: str = raw_data.target_entity
    target_id: int = raw_data.target_id
    details: str = raw_data.details
    timestamp: str = raw_data.timestamp

    record_to_be_added = {
        "action": action,
        "details": details,
        "user_id": user_id,
        "target_id": target_id,
        "timestamp": timestamp,
        "target_entity": target_entity,
    }
    new_activity_logs = models.ActivityLogs(**record_to_be_added)
    db.add(new_activity_logs)
    db.commit()
    db.refresh(new_activity_logs)
    activity_logs_inserted_record = new_activity_logs.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activity_logs_inserted_record": activity_logs_inserted_record},
    }
    return res


async def put_user_roles_user_id(db: Session, raw_data: schemas.PutUserRolesUserId):
    user_id: int = raw_data.user_id
    role_id: int = raw_data.role_id
    assigned_by_id: int = raw_data.assigned_by_id
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.UserRoles)
    query = query.filter(and_(models.UserRoles.user_id == user_id))
    user_roles_edited_record = query.first()

    if user_roles_edited_record:
        for key, value in {
            "role_id": role_id,
            "user_id": user_id,
            "created_at": created_at,
            "assigned_by_id": assigned_by_id,
        }.items():
            setattr(user_roles_edited_record, key, value)

        db.commit()
        db.refresh(user_roles_edited_record)

        user_roles_edited_record = (
            user_roles_edited_record.to_dict()
            if hasattr(user_roles_edited_record, "to_dict")
            else vars(user_roles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_roles_edited_record": user_roles_edited_record},
    }
    return res


async def post_user_roles(db: Session, raw_data: schemas.PostUserRoles):
    user_id: int = raw_data.user_id
    role_id: int = raw_data.role_id
    assigned_by_id: int = raw_data.assigned_by_id
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "role_id": role_id,
        "user_id": user_id,
        "created_at": created_at,
        "assigned_by_id": assigned_by_id,
    }
    new_user_roles = models.UserRoles(**record_to_be_added)
    db.add(new_user_roles)
    db.commit()
    db.refresh(new_user_roles)
    user_roles_inserted_record = new_user_roles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_roles_inserted_record": user_roles_inserted_record},
    }
    return res


async def post_permissions(db: Session, raw_data: schemas.PostPermissions):
    name: str = raw_data.name
    description: str = raw_data.description

    record_to_be_added = {"name": name, "description": description}
    new_permissions = models.Permissions(**record_to_be_added)
    db.add(new_permissions)
    db.commit()
    db.refresh(new_permissions)
    permissions_inserted_record = new_permissions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"permissions_inserted_record": permissions_inserted_record},
    }
    return res


async def put_feedback_tokens_id(db: Session, raw_data: schemas.PutFeedbackTokensId):
    id: int = raw_data.id
    feedback_id: int = raw_data.feedback_id
    token: str = raw_data.token
    expires_at: str = convert_to_datetime(raw_data.expires_at)

    query = db.query(models.FeedbackTokens)
    query = query.filter(and_(models.FeedbackTokens.id == id))
    feedback_tokens_edited_record = query.first()

    if feedback_tokens_edited_record:
        for key, value in {
            "id": id,
            "token": token,
            "expires_at": expires_at,
            "feedback_id": feedback_id,
        }.items():
            setattr(feedback_tokens_edited_record, key, value)

        db.commit()
        db.refresh(feedback_tokens_edited_record)

        feedback_tokens_edited_record = (
            feedback_tokens_edited_record.to_dict()
            if hasattr(feedback_tokens_edited_record, "to_dict")
            else vars(feedback_tokens_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"feedback_tokens_edited_record": feedback_tokens_edited_record},
    }
    return res


async def put_roles_id(db: Session, raw_data: schemas.PutRolesId):
    id: int = raw_data.id
    name: str = raw_data.name
    description: str = raw_data.description
    is_custom: int = raw_data.is_custom
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Roles)
    query = query.filter(and_(models.Roles.id == id))
    roles_edited_record = query.first()

    if roles_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "is_custom": is_custom,
            "created_at": created_at,
            "description": description,
        }.items():
            setattr(roles_edited_record, key, value)

        db.commit()
        db.refresh(roles_edited_record)

        roles_edited_record = (
            roles_edited_record.to_dict()
            if hasattr(roles_edited_record, "to_dict")
            else vars(roles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_edited_record": roles_edited_record},
    }
    return res


async def put_permissions_id(db: Session, raw_data: schemas.PutPermissionsId):
    id: int = raw_data.id
    name: str = raw_data.name
    description: str = raw_data.description

    query = db.query(models.Permissions)
    query = query.filter(and_(models.Permissions.id == id))
    permissions_edited_record = query.first()

    if permissions_edited_record:
        for key, value in {"id": id, "name": name, "description": description}.items():
            setattr(permissions_edited_record, key, value)

        db.commit()
        db.refresh(permissions_edited_record)

        permissions_edited_record = (
            permissions_edited_record.to_dict()
            if hasattr(permissions_edited_record, "to_dict")
            else vars(permissions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"permissions_edited_record": permissions_edited_record},
    }
    return res


async def put_candidates_id(db: Session, raw_data: schemas.PutCandidatesId):
    id: int = raw_data.id
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    email: str = raw_data.email
    phone: str = raw_data.phone
    current_stage: str = raw_data.current_stage
    resume_storage_path: str = raw_data.resume_storage_path
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Candidates)
    query = query.filter(and_(models.Candidates.id == id))
    candidates_edited_record = query.first()

    if candidates_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "phone": phone,
            "last_name": last_name,
            "created_at": created_at,
            "first_name": first_name,
            "current_stage": current_stage,
            "resume_storage_path": resume_storage_path,
        }.items():
            setattr(candidates_edited_record, key, value)

        db.commit()
        db.refresh(candidates_edited_record)

        candidates_edited_record = (
            candidates_edited_record.to_dict()
            if hasattr(candidates_edited_record, "to_dict")
            else vars(candidates_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"candidates_edited_record": candidates_edited_record},
    }
    return res


async def put_interviews_id(db: Session, raw_data: schemas.PutInterviewsId):
    id: int = raw_data.id
    candidate_id: int = raw_data.candidate_id
    scheduler_id: int = raw_data.scheduler_id
    round_type: str = raw_data.round_type
    start_time: str = convert_to_datetime(raw_data.start_time)
    google_meet_link: str = raw_data.google_meet_link
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Interviews)
    query = query.filter(and_(models.Interviews.id == id))
    interviews_edited_record = query.first()

    if interviews_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "created_at": created_at,
            "round_type": round_type,
            "start_time": start_time,
            "candidate_id": candidate_id,
            "scheduler_id": scheduler_id,
            "google_meet_link": google_meet_link,
        }.items():
            setattr(interviews_edited_record, key, value)

        db.commit()
        db.refresh(interviews_edited_record)

        interviews_edited_record = (
            interviews_edited_record.to_dict()
            if hasattr(interviews_edited_record, "to_dict")
            else vars(interviews_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"interviews_edited_record": interviews_edited_record},
    }
    return res


async def post_resume_data(db: Session, raw_data: schemas.PostResumeData):
    candidate_id: int = raw_data.candidate_id
    parsed_data: str = raw_data.parsed_data
    original_file_name: str = raw_data.original_file_name
    parsing_date: str = convert_to_datetime(raw_data.parsing_date)

    record_to_be_added = {
        "parsed_data": parsed_data,
        "candidate_id": candidate_id,
        "parsing_date": parsing_date,
        "original_file_name": original_file_name,
    }
    new_resume_data = models.ResumeData(**record_to_be_added)
    db.add(new_resume_data)
    db.commit()
    db.refresh(new_resume_data)
    resume_data_inserted_record = new_resume_data.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"resume_data_inserted_record": resume_data_inserted_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    name: str = raw_data.name
    password_hash: str = raw_data.password_hash
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "email": email,
            "is_active": is_active,
            "created_at": created_at,
            "updated_at": updated_at,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_interviewer_assignments_interview_id(db: Session, interview_id: int):

    query = db.query(models.InterviewerAssignments)
    query = query.filter(
        and_(models.InterviewerAssignments.interview_id == interview_id)
    )

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        interviewer_assignments_deleted = record_to_delete.to_dict()
    else:
        interviewer_assignments_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"interviewer_assignments_deleted": interviewer_assignments_deleted},
    }
    return res


async def delete_roles_id(db: Session, id: int):

    query = db.query(models.Roles)
    query = query.filter(and_(models.Roles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        roles_deleted = record_to_delete.to_dict()
    else:
        roles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_deleted": roles_deleted},
    }
    return res


async def delete_feedback_tokens_id(db: Session, id: int):

    query = db.query(models.FeedbackTokens)
    query = query.filter(and_(models.FeedbackTokens.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        feedback_tokens_deleted = record_to_delete.to_dict()
    else:
        feedback_tokens_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"feedback_tokens_deleted": feedback_tokens_deleted},
    }
    return res


async def delete_role_permissions_role_id(db: Session, role_id: int):

    query = db.query(models.RolePermissions)
    query = query.filter(and_(models.RolePermissions.role_id == role_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        role_permissions_deleted = record_to_delete.to_dict()
    else:
        role_permissions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"role_permissions_deleted": role_permissions_deleted},
    }
    return res


async def delete_candidates_id(db: Session, id: int):

    query = db.query(models.Candidates)
    query = query.filter(and_(models.Candidates.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        candidates_deleted = record_to_delete.to_dict()
    else:
        candidates_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"candidates_deleted": candidates_deleted},
    }
    return res


async def delete_feedbacks_id(db: Session, id: int):

    query = db.query(models.Feedbacks)
    query = query.filter(and_(models.Feedbacks.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        feedbacks_deleted = record_to_delete.to_dict()
    else:
        feedbacks_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"feedbacks_deleted": feedbacks_deleted},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def post_role_permissions(db: Session, raw_data: schemas.PostRolePermissions):
    role_id: int = raw_data.role_id
    permission_id: int = raw_data.permission_id

    record_to_be_added = {"role_id": role_id, "permission_id": permission_id}
    new_role_permissions = models.RolePermissions(**record_to_be_added)
    db.add(new_role_permissions)
    db.commit()
    db.refresh(new_role_permissions)
    role_permissions_inserted_record = new_role_permissions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"role_permissions_inserted_record": role_permissions_inserted_record},
    }
    return res


async def delete_resume_data_id(db: Session, id: int):

    query = db.query(models.ResumeData)
    query = query.filter(and_(models.ResumeData.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        resume_data_deleted = record_to_delete.to_dict()
    else:
        resume_data_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"resume_data_deleted": resume_data_deleted},
    }
    return res
