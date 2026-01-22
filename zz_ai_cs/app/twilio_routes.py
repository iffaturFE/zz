#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
@Project : srio-cloud-functions
@File    : prompts.py
@Author  : Iffatur Ridwan <iffatur.ridwan@corvian.com>
@Created : January 2026

@Abstract: Summary goes here
"""


from fastapi import APIRouter, Request
from twilio.twiml.voice_response import VoiceResponse, Gather

router = APIRouter()


@router.post("/incoming-call")
async def incoming_call(request: Request):
    response = VoiceResponse()

    gather = Gather(
        input="speech",
        action="/process-speech",
        timeout=5
    )
    gather.say("Thank you for calling ABC Auto Repair. How can I help you today?")
    response.append(gather)

    return str(response)


@router.post("/process-speech")
async def process_speech(request: Request):
    form = await request.form()
    speech_text = form.get("SpeechResult")

    # Send to AI engine (placeholder)
    reply_text = f"You said: {speech_text}. Can you tell me your vehicle make and model?"

    response = VoiceResponse()
    gather = Gather(
        input="speech",
        action="/process-speech",
        timeout=5
    )
    gather.say(reply_text)
    response.append(gather)

    return str(response)
