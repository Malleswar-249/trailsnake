from fastapi import
from pydantic import BaseModel, EmailStr, Field, condecimal, conint
from datetime import datetime
from typing import List, Optional
from enum import Enum


# Enums
class UserRole(str, Enum):
    USER = "user"
    ADMIN = "admin"

class OrderStatus(str, Enum):
    PENDING = "pending"
    COMPLETE = "complete"
    CANCELLED = "cancelled"


# Health Check Schema
class HealthCheckResponse(BaseModel):
    status: str = Field(..., description="Status of the API service")


# User Schemas
class UserBase(BaseModel):
    user_email: EmailStr = Field(..., description="Email address of the user")
    full_name: str = Field(..., min_length=1, max_length=100, description="Full name of the user")
    role: UserRole = Field(UserRole.USER, description="Role of the user (user or admin)")
    is_admin: bool = Field(False, description="Indicates if the user has admin privileges"):
    avatar_url: Optional[str] = Field(None, description="URL to the user's avatar image")

class UserCreate(UserBase):
    pass

class UserResponse(UserBase):
    user_id: int = Field(..., description="Unique identifier for the user"):
    created_at: datetime = Field(..., description="Timestamp when the user was created (UTC)")
    updated_at: datetime = Field(..., description="Timestamp when the user was last updated (UTC)")

    class Config:
        from_attributes = True


# Product Schemas
class ProductBase(BaseModel):
    product_name: str = Field(..., min_length=1, max_length=255, description="Name of the product")
    product_description: Optional[str] = Field(None, description="Detailed description of the product")
    category: str = Field(..., min_length=1, max_length=100, description="Category of the product")
    price: condecimal(max_digits=10, decimal_places=2) = Field(..., gt=0, description="Price of the product")
    stock_quantity: conint(ge=0) = Field(..., description="Current stock quantity of the product")
    rating: Optional[condecimal(max_digits=2, decimal_places=1)] = Field(None, ge=0, le=5, description="Average rating of the product (0.0 to 5.0)")
    image_url: Optional[str] = Field(None, description="URL to the product's image")

class ProductCreate(ProductBase):
    pass

class ProductResponse(ProductBase):
    id: int = Field(..., description="Unique identifier for the product"):
    created_at: datetime = Field(..., description="Timestamp when the product was created (UTC)")
    updated_at: datetime = Field(..., description="Timestamp when the product was last updated (UTC)")

    class Config:
        from_attributes = True


# OrderItem Schemas
class OrderItemBase(BaseModel):
    product_id: int = Field(..., description="ID of the product in the order item")
    product_name: str = Field(..., description="Name of the product at the time of purchase")
    quantity: conint(ge=1) = Field(..., description="Quantity of the product in the order")
    price_at_purchase: condecimal(max_digits=10, decimal_places=2) = Field(..., gt=0, description="Price of the product at the time of purchase")

class OrderItemCreate(OrderItemBase):
    pass

class OrderItemResponse(OrderItemBase):
    id: int = Field(..., description="Unique identifier for the order item"):
    created_at: datetime = Field(..., description="Timestamp when the order item was created (UTC)")
    updated_at: datetime = Field(..., description="Timestamp when the order item was last updated (UTC)")

    class Config:
        from_attributes = True


# Order Schemas
class OrderBase(BaseModel):
    user_id: int = Field(..., description="ID of the user who placed the order")
    order_date: datetime = Field(..., description="Date and time when the order was placed (UTC)")
    status: OrderStatus = Field(OrderStatus.PENDING, description="Current status of the order")
    total_amount: condecimal(max_digits=10, decimal_places=2) = Field(..., ge=0, description="Total amount of the order")
    items: List[OrderItemCreate] = Field(..., description="List of items included in the order")

class OrderCreate(BaseModel):
    user_id: int = Field(..., description="ID of the user who placed the order")
    items: List[OrderItemCreate] = Field(..., description="List of items included in the order")

class OrderResponse(BaseModel):
    order_id: int = Field(..., description="Unique identifier for the order"):
    user_id: int = Field(..., description="ID of the user who placed the order")
    order_date: datetime = Field(..., description="Date and time when the order was placed (UTC)")
    status: OrderStatus = Field(..., description="Current status of the order")
    total_amount: condecimal(max_digits=10, decimal_places=2) = Field(..., ge=0, description="Total amount of the order")
    items: List[OrderItemResponse] = Field(..., description="List of items included in the order")
    created_at: datetime = Field(..., description="Timestamp when the order was created (UTC)")
    updated_at: datetime = Field(..., description="Timestamp when the order was last updated (UTC)")

    class Config:
        from_attributes = True
