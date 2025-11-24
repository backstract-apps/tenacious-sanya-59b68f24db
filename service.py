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


async def get_partner_wallets(db: Session):

    query = db.query(models.PartnerWallets)

    partner_wallets_all = query.all()
    partner_wallets_all = (
        [new_data.to_dict() for new_data in partner_wallets_all]
        if partner_wallets_all
        else partner_wallets_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"partner_wallets_all": partner_wallets_all},
    }
    return res


async def post_partner_wallets(db: Session, raw_data: schemas.PostPartnerWallets):
    partner_id: int = raw_data.partner_id
    current_balance: float = raw_data.current_balance
    currency: str = raw_data.currency
    last_updated_at: str = convert_to_datetime(raw_data.last_updated_at)

    record_to_be_added = {
        "currency": currency,
        "partner_id": partner_id,
        "current_balance": current_balance,
        "last_updated_at": last_updated_at,
    }
    new_partner_wallets = models.PartnerWallets(**record_to_be_added)
    db.add(new_partner_wallets)
    db.commit()
    db.refresh(new_partner_wallets)
    partner_wallets_inserted_record = new_partner_wallets.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"partner_wallets_inserted_record": partner_wallets_inserted_record},
    }
    return res


async def get_visa_stages_id(db: Session, id: int):

    query = db.query(models.VisaStages)
    query = query.filter(and_(models.VisaStages.id == id))

    visa_stages_one = query.first()

    visa_stages_one = (
        (
            visa_stages_one.to_dict()
            if hasattr(visa_stages_one, "to_dict")
            else vars(visa_stages_one)
        )
        if visa_stages_one
        else visa_stages_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"visa_stages_one": visa_stages_one},
    }
    return res


async def post_visa_stages(db: Session, raw_data: schemas.PostVisaStages):
    stage_name: str = raw_data.stage_name
    stage_order: int = raw_data.stage_order
    description: str = raw_data.description
    is_final: int = raw_data.is_final
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "is_final": is_final,
        "created_at": created_at,
        "stage_name": stage_name,
        "updated_at": updated_at,
        "description": description,
        "stage_order": stage_order,
    }
    new_visa_stages = models.VisaStages(**record_to_be_added)
    db.add(new_visa_stages)
    db.commit()
    db.refresh(new_visa_stages)
    visa_stages_inserted_record = new_visa_stages.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"visa_stages_inserted_record": visa_stages_inserted_record},
    }
    return res


async def put_visa_stages_id(db: Session, raw_data: schemas.PutVisaStagesId):
    id: int = raw_data.id
    stage_name: str = raw_data.stage_name
    stage_order: int = raw_data.stage_order
    description: str = raw_data.description
    is_final: int = raw_data.is_final
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.VisaStages)
    query = query.filter(and_(models.VisaStages.id == id))
    visa_stages_edited_record = query.first()

    if visa_stages_edited_record:
        for key, value in {
            "id": id,
            "is_final": is_final,
            "created_at": created_at,
            "stage_name": stage_name,
            "updated_at": updated_at,
            "description": description,
            "stage_order": stage_order,
        }.items():
            setattr(visa_stages_edited_record, key, value)

        db.commit()
        db.refresh(visa_stages_edited_record)

        visa_stages_edited_record = (
            visa_stages_edited_record.to_dict()
            if hasattr(visa_stages_edited_record, "to_dict")
            else vars(visa_stages_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"visa_stages_edited_record": visa_stages_edited_record},
    }
    return res


async def delete_visa_stages_id(db: Session, id: int):

    query = db.query(models.VisaStages)
    query = query.filter(and_(models.VisaStages.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        visa_stages_deleted = record_to_delete.to_dict()
    else:
        visa_stages_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"visa_stages_deleted": visa_stages_deleted},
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


async def get_partners_id(db: Session, id: int):

    query = db.query(models.Partners)
    query = query.filter(and_(models.Partners.id == id))

    partners_one = query.first()

    partners_one = (
        (
            partners_one.to_dict()
            if hasattr(partners_one, "to_dict")
            else vars(partners_one)
        )
        if partners_one
        else partners_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"partners_one": partners_one},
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


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    role: str = raw_data.role
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "role": role,
        "email": email,
        "is_active": is_active,
        "last_name": last_name,
        "created_at": created_at,
        "first_name": first_name,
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


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    role: str = raw_data.role
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "is_active": is_active,
            "last_name": last_name,
            "created_at": created_at,
            "first_name": first_name,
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


async def get_partners(db: Session):

    query = db.query(models.Partners)

    partners_all = query.all()
    partners_all = (
        [new_data.to_dict() for new_data in partners_all]
        if partners_all
        else partners_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"partners_all": partners_all},
    }
    return res


async def post_partners(db: Session, raw_data: schemas.PostPartners):
    company_name: str = raw_data.company_name
    contact_name: str = raw_data.contact_name
    contact_email: str = raw_data.contact_email
    phone_number: str = raw_data.phone_number
    address: str = raw_data.address
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)
    created_by: int = raw_data.created_by
    updated_by: int = raw_data.updated_by

    record_to_be_added = {
        "status": status,
        "address": address,
        "created_at": created_at,
        "created_by": created_by,
        "updated_at": updated_at,
        "updated_by": updated_by,
        "company_name": company_name,
        "contact_name": contact_name,
        "phone_number": phone_number,
        "contact_email": contact_email,
    }
    new_partners = models.Partners(**record_to_be_added)
    db.add(new_partners)
    db.commit()
    db.refresh(new_partners)
    partners_inserted_record = new_partners.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"partners_inserted_record": partners_inserted_record},
    }
    return res


async def put_partners_id(db: Session, raw_data: schemas.PutPartnersId):
    id: int = raw_data.id
    company_name: str = raw_data.company_name
    contact_name: str = raw_data.contact_name
    contact_email: str = raw_data.contact_email
    phone_number: str = raw_data.phone_number
    address: str = raw_data.address
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)
    created_by: int = raw_data.created_by
    updated_by: int = raw_data.updated_by

    query = db.query(models.Partners)
    query = query.filter(and_(models.Partners.id == id))
    partners_edited_record = query.first()

    if partners_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "address": address,
            "created_at": created_at,
            "created_by": created_by,
            "updated_at": updated_at,
            "updated_by": updated_by,
            "company_name": company_name,
            "contact_name": contact_name,
            "phone_number": phone_number,
            "contact_email": contact_email,
        }.items():
            setattr(partners_edited_record, key, value)

        db.commit()
        db.refresh(partners_edited_record)

        partners_edited_record = (
            partners_edited_record.to_dict()
            if hasattr(partners_edited_record, "to_dict")
            else vars(partners_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"partners_edited_record": partners_edited_record},
    }
    return res


async def delete_partners_id(db: Session, id: int):

    query = db.query(models.Partners)
    query = query.filter(and_(models.Partners.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        partners_deleted = record_to_delete.to_dict()
    else:
        partners_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"partners_deleted": partners_deleted},
    }
    return res


async def get_partner_wallets_id(db: Session, id: int):

    query = db.query(models.PartnerWallets)
    query = query.filter(and_(models.PartnerWallets.id == id))

    partner_wallets_one = query.first()

    partner_wallets_one = (
        (
            partner_wallets_one.to_dict()
            if hasattr(partner_wallets_one, "to_dict")
            else vars(partner_wallets_one)
        )
        if partner_wallets_one
        else partner_wallets_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"partner_wallets_one": partner_wallets_one},
    }
    return res


async def put_partner_wallets_id(db: Session, raw_data: schemas.PutPartnerWalletsId):
    id: int = raw_data.id
    partner_id: int = raw_data.partner_id
    current_balance: float = raw_data.current_balance
    currency: str = raw_data.currency
    last_updated_at: str = convert_to_datetime(raw_data.last_updated_at)

    query = db.query(models.PartnerWallets)
    query = query.filter(and_(models.PartnerWallets.id == id))
    partner_wallets_edited_record = query.first()

    if partner_wallets_edited_record:
        for key, value in {
            "id": id,
            "currency": currency,
            "partner_id": partner_id,
            "current_balance": current_balance,
            "last_updated_at": last_updated_at,
        }.items():
            setattr(partner_wallets_edited_record, key, value)

        db.commit()
        db.refresh(partner_wallets_edited_record)

        partner_wallets_edited_record = (
            partner_wallets_edited_record.to_dict()
            if hasattr(partner_wallets_edited_record, "to_dict")
            else vars(partner_wallets_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"partner_wallets_edited_record": partner_wallets_edited_record},
    }
    return res


async def delete_partner_wallets_id(db: Session, id: int):

    query = db.query(models.PartnerWallets)
    query = query.filter(and_(models.PartnerWallets.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        partner_wallets_deleted = record_to_delete.to_dict()
    else:
        partner_wallets_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"partner_wallets_deleted": partner_wallets_deleted},
    }
    return res


async def get_transactions_id(db: Session, id: int):

    query = db.query(models.Transactions)
    query = query.filter(and_(models.Transactions.id == id))

    transactions_one = query.first()

    transactions_one = (
        (
            transactions_one.to_dict()
            if hasattr(transactions_one, "to_dict")
            else vars(transactions_one)
        )
        if transactions_one
        else transactions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_one": transactions_one},
    }
    return res


async def post_transactions(db: Session, raw_data: schemas.PostTransactions):
    wallet_id: int = raw_data.wallet_id
    request_id: int = raw_data.request_id
    transaction_type: str = raw_data.transaction_type
    amount: float = raw_data.amount
    transaction_status: str = raw_data.transaction_status
    transaction_date: str = convert_to_datetime(raw_data.transaction_date)
    processed_by_id: int = raw_data.processed_by_id

    record_to_be_added = {
        "amount": amount,
        "wallet_id": wallet_id,
        "request_id": request_id,
        "processed_by_id": processed_by_id,
        "transaction_date": transaction_date,
        "transaction_type": transaction_type,
        "transaction_status": transaction_status,
    }
    new_transactions = models.Transactions(**record_to_be_added)
    db.add(new_transactions)
    db.commit()
    db.refresh(new_transactions)
    transactions_inserted_record = new_transactions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_inserted_record": transactions_inserted_record},
    }
    return res


async def put_transactions_id(db: Session, raw_data: schemas.PutTransactionsId):
    id: int = raw_data.id
    wallet_id: int = raw_data.wallet_id
    request_id: int = raw_data.request_id
    transaction_type: str = raw_data.transaction_type
    amount: float = raw_data.amount
    transaction_status: str = raw_data.transaction_status
    transaction_date: str = convert_to_datetime(raw_data.transaction_date)
    processed_by_id: int = raw_data.processed_by_id

    query = db.query(models.Transactions)
    query = query.filter(and_(models.Transactions.id == id))
    transactions_edited_record = query.first()

    if transactions_edited_record:
        for key, value in {
            "id": id,
            "amount": amount,
            "wallet_id": wallet_id,
            "request_id": request_id,
            "processed_by_id": processed_by_id,
            "transaction_date": transaction_date,
            "transaction_type": transaction_type,
            "transaction_status": transaction_status,
        }.items():
            setattr(transactions_edited_record, key, value)

        db.commit()
        db.refresh(transactions_edited_record)

        transactions_edited_record = (
            transactions_edited_record.to_dict()
            if hasattr(transactions_edited_record, "to_dict")
            else vars(transactions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_edited_record": transactions_edited_record},
    }
    return res


async def delete_transactions_id(db: Session, id: int):

    query = db.query(models.Transactions)
    query = query.filter(and_(models.Transactions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        transactions_deleted = record_to_delete.to_dict()
    else:
        transactions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_deleted": transactions_deleted},
    }
    return res


async def get_request_stage_history(db: Session):

    query = db.query(models.RequestStageHistory)

    request_stage_history_all = query.all()
    request_stage_history_all = (
        [new_data.to_dict() for new_data in request_stage_history_all]
        if request_stage_history_all
        else request_stage_history_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"request_stage_history_all": request_stage_history_all},
    }
    return res


async def post_request_stage_history(
    db: Session, raw_data: schemas.PostRequestStageHistory
):
    request_id: int = raw_data.request_id
    stage_id: int = raw_data.stage_id
    processor_id: int = raw_data.processor_id
    entry_time: str = convert_to_datetime(raw_data.entry_time)
    exit_time: str = convert_to_datetime(raw_data.exit_time)
    notes: str = raw_data.notes

    record_to_be_added = {
        "notes": notes,
        "stage_id": stage_id,
        "exit_time": exit_time,
        "entry_time": entry_time,
        "request_id": request_id,
        "processor_id": processor_id,
    }
    new_request_stage_history = models.RequestStageHistory(**record_to_be_added)
    db.add(new_request_stage_history)
    db.commit()
    db.refresh(new_request_stage_history)
    request_stage_history_inserted_record = new_request_stage_history.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "request_stage_history_inserted_record": request_stage_history_inserted_record
        },
    }
    return res


async def put_request_stage_history_id(
    db: Session, raw_data: schemas.PutRequestStageHistoryId
):
    id: int = raw_data.id
    request_id: int = raw_data.request_id
    stage_id: int = raw_data.stage_id
    processor_id: int = raw_data.processor_id
    entry_time: str = convert_to_datetime(raw_data.entry_time)
    exit_time: str = convert_to_datetime(raw_data.exit_time)
    notes: str = raw_data.notes

    query = db.query(models.RequestStageHistory)
    query = query.filter(and_(models.RequestStageHistory.id == id))
    request_stage_history_edited_record = query.first()

    if request_stage_history_edited_record:
        for key, value in {
            "id": id,
            "notes": notes,
            "stage_id": stage_id,
            "exit_time": exit_time,
            "entry_time": entry_time,
            "request_id": request_id,
            "processor_id": processor_id,
        }.items():
            setattr(request_stage_history_edited_record, key, value)

        db.commit()
        db.refresh(request_stage_history_edited_record)

        request_stage_history_edited_record = (
            request_stage_history_edited_record.to_dict()
            if hasattr(request_stage_history_edited_record, "to_dict")
            else vars(request_stage_history_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "request_stage_history_edited_record": request_stage_history_edited_record
        },
    }
    return res


async def post_visa_requests(db: Session, raw_data: schemas.PostVisaRequests):
    partner_id: int = raw_data.partner_id
    applicant_name: str = raw_data.applicant_name
    visa_type: str = raw_data.visa_type
    current_stage_id: int = raw_data.current_stage_id
    submission_date: datetime.date = convert_to_datetime(raw_data.submission_date)
    target_completion_date: datetime.date = convert_to_datetime(
        raw_data.target_completion_date
    )
    status: str = raw_data.status
    processing_fee: float = raw_data.processing_fee
    notes: str = raw_data.notes
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)
    created_by: int = raw_data.created_by
    updated_by: int = raw_data.updated_by

    record_to_be_added = {
        "notes": notes,
        "status": status,
        "visa_type": visa_type,
        "created_at": created_at,
        "created_by": created_by,
        "partner_id": partner_id,
        "updated_at": updated_at,
        "updated_by": updated_by,
        "applicant_name": applicant_name,
        "processing_fee": processing_fee,
        "submission_date": submission_date,
        "current_stage_id": current_stage_id,
        "target_completion_date": target_completion_date,
    }
    new_visa_requests = models.VisaRequests(**record_to_be_added)
    db.add(new_visa_requests)
    db.commit()
    db.refresh(new_visa_requests)
    visa_requests_inserted_record = new_visa_requests.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"visa_requests_inserted_record": visa_requests_inserted_record},
    }
    return res


async def delete_visa_requests_id(db: Session, id: int):

    query = db.query(models.VisaRequests)
    query = query.filter(and_(models.VisaRequests.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        visa_requests_deleted = record_to_delete.to_dict()
    else:
        visa_requests_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"visa_requests_deleted": visa_requests_deleted},
    }
    return res


async def get_request_stage_history_id(db: Session, id: int):

    query = db.query(models.RequestStageHistory)
    query = query.filter(and_(models.RequestStageHistory.id == id))

    request_stage_history_one = query.first()

    request_stage_history_one = (
        (
            request_stage_history_one.to_dict()
            if hasattr(request_stage_history_one, "to_dict")
            else vars(request_stage_history_one)
        )
        if request_stage_history_one
        else request_stage_history_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"request_stage_history_one": request_stage_history_one},
    }
    return res


async def delete_request_stage_history_id(db: Session, id: int):

    query = db.query(models.RequestStageHistory)
    query = query.filter(and_(models.RequestStageHistory.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        request_stage_history_deleted = record_to_delete.to_dict()
    else:
        request_stage_history_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"request_stage_history_deleted": request_stage_history_deleted},
    }
    return res


async def get_visa_stages(db: Session):

    query = db.query(models.VisaStages)

    visa_stages_all = query.all()
    visa_stages_all = (
        [new_data.to_dict() for new_data in visa_stages_all]
        if visa_stages_all
        else visa_stages_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"visa_stages_all": visa_stages_all},
    }
    return res


async def get_transactions(db: Session):

    query = db.query(models.Transactions)

    transactions_all = query.all()
    transactions_all = (
        [new_data.to_dict() for new_data in transactions_all]
        if transactions_all
        else transactions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_all": transactions_all},
    }
    return res


async def get_visa_requests(db: Session):

    query = db.query(models.VisaRequests)

    visa_requests_all = query.all()
    visa_requests_all = (
        [new_data.to_dict() for new_data in visa_requests_all]
        if visa_requests_all
        else visa_requests_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"visa_requests_all": visa_requests_all},
    }
    return res


async def get_visa_requests_id(db: Session, id: int):

    query = db.query(models.VisaRequests)
    query = query.filter(and_(models.VisaRequests.id == id))

    visa_requests_one = query.first()

    visa_requests_one = (
        (
            visa_requests_one.to_dict()
            if hasattr(visa_requests_one, "to_dict")
            else vars(visa_requests_one)
        )
        if visa_requests_one
        else visa_requests_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"visa_requests_one": visa_requests_one},
    }
    return res


async def put_visa_requests_id(db: Session, raw_data: schemas.PutVisaRequestsId):
    id: int = raw_data.id
    partner_id: int = raw_data.partner_id
    applicant_name: str = raw_data.applicant_name
    visa_type: str = raw_data.visa_type
    current_stage_id: int = raw_data.current_stage_id
    submission_date: datetime.date = convert_to_datetime(raw_data.submission_date)
    target_completion_date: datetime.date = convert_to_datetime(
        raw_data.target_completion_date
    )
    status: str = raw_data.status
    processing_fee: float = raw_data.processing_fee
    notes: str = raw_data.notes
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)
    created_by: int = raw_data.created_by
    updated_by: int = raw_data.updated_by

    query = db.query(models.VisaRequests)
    query = query.filter(and_(models.VisaRequests.id == id))
    visa_requests_edited_record = query.first()

    if visa_requests_edited_record:
        for key, value in {
            "id": id,
            "notes": notes,
            "status": status,
            "visa_type": visa_type,
            "created_at": created_at,
            "created_by": created_by,
            "partner_id": partner_id,
            "updated_at": updated_at,
            "updated_by": updated_by,
            "applicant_name": applicant_name,
            "processing_fee": processing_fee,
            "submission_date": submission_date,
            "current_stage_id": current_stage_id,
            "target_completion_date": target_completion_date,
        }.items():
            setattr(visa_requests_edited_record, key, value)

        db.commit()
        db.refresh(visa_requests_edited_record)

        visa_requests_edited_record = (
            visa_requests_edited_record.to_dict()
            if hasattr(visa_requests_edited_record, "to_dict")
            else vars(visa_requests_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"visa_requests_edited_record": visa_requests_edited_record},
    }
    return res
