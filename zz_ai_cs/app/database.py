#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
@Project : srio-cloud-functions
@File    : database.py
@Author  : Iffatur Ridwan <iffatur.ridwan@corvian.com>
@Created : January 2026

@Abstract: Summary goes here
"""
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine("sqlite:///frontdesk.db")
SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()

