#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
@Project : srio-cloud-functions
@File    : models.py
@Author  : Iffatur Ridwan <iffatur.ridwan@corvian.com>
@Created : January 2026

@Abstract: Summary goes here
"""
from sqlalchemy import Column, Integer, String, DateTime, Text
from app.database import Base
import datetime


class Customer(Base):
    __tablename__ = "customers"

    id = Column(Integer, primary_key=True)
    name = Column(String)
    phone = Column(String)
    email = Column(String)


class Vehicle(Base):
    __tablename__ = "vehicles"

    id = Column(Integer, primary_key=True)
    customer_id = Column(Integer)
    year = Column(String)
    make = Column(String)
    model = Column(String)


class Appointment(Base):
    __tablename__ = "appointments"

    id = Column(Integer, primary_key=True)
    customer_id = Column(Integer)
    vehicle_id = Column(Integer)
    service_type = Column(String)
    description = Column(Text)
    appointment_time = Column(DateTime)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

