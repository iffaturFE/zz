
#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
@Project : srio-cloud-functions
@File    : prompts.py
@Author  : Iffatur Ridwan <iffatur.ridwan@corvian.com>
@Created : January 2026

@Abstract: Summary goes here
"""

from fastapi import FastAPI
from app.twilio_routes import router

app = FastAPI(title="AI Front Desk")

app.include_router(router)

@app.get("/")
def health():
    return {"status": "ok"}
