#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
@Project : srio-cloud-functions
@File    : create_tables.py
@Author  : Iffatur Ridwan <iffatur.ridwan@corvian.com>
@Created : January 2026

@Abstract: ONE TIME
"""
from app.database import engine
from app.models import Base

Base.metadata.create_all(bind=engine)

