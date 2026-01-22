#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
@Project : srio-cloud-functions
@File    : prompts.py
@Author  : Iffatur Ridwan <iffatur.ridwan@corvian.com>
@Created : January 2026

@Abstract: Summary goes here
"""


import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
TWILIO_ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID")
TWILIO_AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")
TWILIO_PHONE = os.getenv("TWILIO_PHONE")
