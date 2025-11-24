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
    password_hash = Column(String, primary_key=False )
    first_name = Column(String, primary_key=False )
    last_name = Column(String, primary_key=False )
    role = Column(String, primary_key=False )
    is_active = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )
    updated_at = Column(DateTime, primary_key=False )


class Partners(Base):
    __tablename__ = 'partners'
    id = Column(Integer, primary_key=True, autoincrement=True )
    company_name = Column(String, primary_key=False )
    contact_name = Column(String, primary_key=False )
    contact_email = Column(String, primary_key=False )
    phone_number = Column(String, primary_key=False )
    address = Column(String, primary_key=False )
    status = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )
    updated_at = Column(DateTime, primary_key=False )
    created_by = Column(Integer, primary_key=False )
    updated_by = Column(Integer, primary_key=False )


class PartnerWallets(Base):
    __tablename__ = 'partner_wallets'
    id = Column(Integer, primary_key=True, autoincrement=True )
    partner_id = Column(Integer, primary_key=False )
    current_balance = Column(Float, primary_key=False )
    currency = Column(String, primary_key=False )
    last_updated_at = Column(DateTime, primary_key=False )


class VisaStages(Base):
    __tablename__ = 'visa_stages'
    id = Column(Integer, primary_key=True, autoincrement=True )
    stage_name = Column(String, primary_key=False )
    stage_order = Column(Integer, primary_key=False )
    description = Column(String, primary_key=False )
    is_final = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )
    updated_at = Column(DateTime, primary_key=False )


class VisaRequests(Base):
    __tablename__ = 'visa_requests'
    id = Column(Integer, primary_key=True, autoincrement=True )
    partner_id = Column(Integer, primary_key=False )
    applicant_name = Column(String, primary_key=False )
    visa_type = Column(String, primary_key=False )
    current_stage_id = Column(Integer, primary_key=False )
    submission_date = Column(Date, primary_key=False )
    target_completion_date = Column(Date, primary_key=False )
    status = Column(String, primary_key=False )
    processing_fee = Column(Float, primary_key=False )
    notes = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )
    updated_at = Column(DateTime, primary_key=False )
    created_by = Column(Integer, primary_key=False )
    updated_by = Column(Integer, primary_key=False )


class RequestStageHistory(Base):
    __tablename__ = 'request_stage_history'
    id = Column(Integer, primary_key=True, autoincrement=True )
    request_id = Column(Integer, primary_key=False )
    stage_id = Column(Integer, primary_key=False )
    processor_id = Column(Integer, primary_key=False )
    entry_time = Column(DateTime, primary_key=False )
    exit_time = Column(DateTime, primary_key=False )
    notes = Column(String, primary_key=False )


class Transactions(Base):
    __tablename__ = 'transactions'
    id = Column(Integer, primary_key=True, autoincrement=True )
    wallet_id = Column(Integer, primary_key=False )
    request_id = Column(Integer, primary_key=False )
    transaction_type = Column(String, primary_key=False )
    amount = Column(Float, primary_key=False )
    transaction_status = Column(String, primary_key=False )
    transaction_date = Column(DateTime, primary_key=False )
    processed_by_id = Column(Integer, primary_key=False )


