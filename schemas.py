from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    role: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    role: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Partners(BaseModel):
    company_name: Optional[str]=None
    contact_name: Optional[str]=None
    contact_email: Optional[str]=None
    phone_number: Optional[str]=None
    address: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    created_by: Optional[int]=None
    updated_by: Optional[int]=None


class ReadPartners(BaseModel):
    company_name: Optional[str]=None
    contact_name: Optional[str]=None
    contact_email: Optional[str]=None
    phone_number: Optional[str]=None
    address: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    created_by: Optional[int]=None
    updated_by: Optional[int]=None
    class Config:
        from_attributes = True


class PartnerWallets(BaseModel):
    partner_id: Optional[int]=None
    current_balance: Optional[float]=None
    currency: Optional[str]=None
    last_updated_at: Optional[Any]=None


class ReadPartnerWallets(BaseModel):
    partner_id: Optional[int]=None
    current_balance: Optional[float]=None
    currency: Optional[str]=None
    last_updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class VisaStages(BaseModel):
    stage_name: Optional[str]=None
    stage_order: Optional[int]=None
    description: Optional[str]=None
    is_final: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadVisaStages(BaseModel):
    stage_name: Optional[str]=None
    stage_order: Optional[int]=None
    description: Optional[str]=None
    is_final: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class VisaRequests(BaseModel):
    partner_id: Optional[int]=None
    applicant_name: Optional[str]=None
    visa_type: Optional[str]=None
    current_stage_id: Optional[int]=None
    submission_date: Optional[datetime.date]=None
    target_completion_date: Optional[datetime.date]=None
    status: Optional[str]=None
    processing_fee: Optional[float]=None
    notes: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    created_by: Optional[int]=None
    updated_by: Optional[int]=None


class ReadVisaRequests(BaseModel):
    partner_id: Optional[int]=None
    applicant_name: Optional[str]=None
    visa_type: Optional[str]=None
    current_stage_id: Optional[int]=None
    submission_date: Optional[datetime.date]=None
    target_completion_date: Optional[datetime.date]=None
    status: Optional[str]=None
    processing_fee: Optional[float]=None
    notes: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    created_by: Optional[int]=None
    updated_by: Optional[int]=None
    class Config:
        from_attributes = True


class RequestStageHistory(BaseModel):
    request_id: Optional[int]=None
    stage_id: Optional[int]=None
    processor_id: Optional[int]=None
    entry_time: Optional[Any]=None
    exit_time: Optional[Any]=None
    notes: Optional[str]=None


class ReadRequestStageHistory(BaseModel):
    request_id: Optional[int]=None
    stage_id: Optional[int]=None
    processor_id: Optional[int]=None
    entry_time: Optional[Any]=None
    exit_time: Optional[Any]=None
    notes: Optional[str]=None
    class Config:
        from_attributes = True


class Transactions(BaseModel):
    wallet_id: Optional[int]=None
    request_id: Optional[int]=None
    transaction_type: Optional[str]=None
    amount: Optional[float]=None
    transaction_status: Optional[str]=None
    transaction_date: Optional[Any]=None
    processed_by_id: Optional[int]=None


class ReadTransactions(BaseModel):
    wallet_id: Optional[int]=None
    request_id: Optional[int]=None
    transaction_type: Optional[str]=None
    amount: Optional[float]=None
    transaction_status: Optional[str]=None
    transaction_date: Optional[Any]=None
    processed_by_id: Optional[int]=None
    class Config:
        from_attributes = True




class PostPartnerWallets(BaseModel):
    partner_id: Optional[int]=None
    current_balance: Optional[Any]=None
    currency: Optional[str]=None
    last_updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostVisaStages(BaseModel):
    stage_name: Optional[str]=None
    stage_order: Optional[int]=None
    description: Optional[str]=None
    is_final: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutVisaStagesId(BaseModel):
    id: Optional[int]=None
    stage_name: Optional[str]=None
    stage_order: Optional[int]=None
    description: Optional[str]=None
    is_final: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    role: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    role: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostPartners(BaseModel):
    company_name: Optional[str]=None
    contact_name: Optional[str]=None
    contact_email: Optional[str]=None
    phone_number: Optional[str]=None
    address: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    created_by: Optional[int]=None
    updated_by: Optional[int]=None

    class Config:
        from_attributes = True



class PutPartnersId(BaseModel):
    id: Optional[int]=None
    company_name: Optional[str]=None
    contact_name: Optional[str]=None
    contact_email: Optional[str]=None
    phone_number: Optional[str]=None
    address: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    created_by: Optional[int]=None
    updated_by: Optional[int]=None

    class Config:
        from_attributes = True



class PutPartnerWalletsId(BaseModel):
    id: Optional[int]=None
    partner_id: Optional[int]=None
    current_balance: Optional[Any]=None
    currency: Optional[str]=None
    last_updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostTransactions(BaseModel):
    wallet_id: Optional[int]=None
    request_id: Optional[int]=None
    transaction_type: Optional[str]=None
    amount: Optional[Any]=None
    transaction_status: Optional[str]=None
    transaction_date: Optional[str]=None
    processed_by_id: Optional[int]=None

    class Config:
        from_attributes = True



class PutTransactionsId(BaseModel):
    id: Optional[int]=None
    wallet_id: Optional[int]=None
    request_id: Optional[int]=None
    transaction_type: Optional[str]=None
    amount: Optional[Any]=None
    transaction_status: Optional[str]=None
    transaction_date: Optional[str]=None
    processed_by_id: Optional[int]=None

    class Config:
        from_attributes = True



class PostRequestStageHistory(BaseModel):
    request_id: Optional[int]=None
    stage_id: Optional[int]=None
    processor_id: Optional[int]=None
    entry_time: Optional[str]=None
    exit_time: Optional[str]=None
    notes: Optional[str]=None

    class Config:
        from_attributes = True



class PutRequestStageHistoryId(BaseModel):
    id: Optional[int]=None
    request_id: Optional[int]=None
    stage_id: Optional[int]=None
    processor_id: Optional[int]=None
    entry_time: Optional[str]=None
    exit_time: Optional[str]=None
    notes: Optional[str]=None

    class Config:
        from_attributes = True



class PostVisaRequests(BaseModel):
    partner_id: Optional[int]=None
    applicant_name: Optional[str]=None
    visa_type: Optional[str]=None
    current_stage_id: Optional[int]=None
    submission_date: Optional[Any]=None
    target_completion_date: Optional[Any]=None
    status: Optional[str]=None
    processing_fee: Optional[Any]=None
    notes: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    created_by: Optional[int]=None
    updated_by: Optional[int]=None

    class Config:
        from_attributes = True



class PutVisaRequestsId(BaseModel):
    id: Optional[int]=None
    partner_id: Optional[int]=None
    applicant_name: Optional[str]=None
    visa_type: Optional[str]=None
    current_stage_id: Optional[int]=None
    submission_date: Optional[Any]=None
    target_completion_date: Optional[Any]=None
    status: Optional[str]=None
    processing_fee: Optional[Any]=None
    notes: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    created_by: Optional[int]=None
    updated_by: Optional[int]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetVisaStagesIdQueryParams(BaseModel):
    """Query parameter validation for get_visa_stages_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteVisaStagesIdQueryParams(BaseModel):
    """Query parameter validation for delete_visa_stages_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPartnersIdQueryParams(BaseModel):
    """Query parameter validation for get_partners_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePartnersIdQueryParams(BaseModel):
    """Query parameter validation for delete_partners_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPartnerWalletsIdQueryParams(BaseModel):
    """Query parameter validation for get_partner_wallets_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePartnerWalletsIdQueryParams(BaseModel):
    """Query parameter validation for delete_partner_wallets_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTransactionsIdQueryParams(BaseModel):
    """Query parameter validation for get_transactions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTransactionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_transactions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteVisaRequestsIdQueryParams(BaseModel):
    """Query parameter validation for delete_visa_requests_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRequestStageHistoryIdQueryParams(BaseModel):
    """Query parameter validation for get_request_stage_history_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRequestStageHistoryIdQueryParams(BaseModel):
    """Query parameter validation for delete_request_stage_history_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetVisaRequestsIdQueryParams(BaseModel):
    """Query parameter validation for get_visa_requests_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
