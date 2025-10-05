from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
import datetime
import requests
import math
import random
import asyncio
from pathlib import Path
from resources import ResourceManager

import httpx
async def get_individuals(db: Session, resources: ResourceManager):

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {}
    }
    return res

async def post_file_upload(db: Session, resources: ResourceManager, file_new: UploadFile):

    # Upload file: 

    # S3 Upload Operation - Platform Provisioned
    resource_id, resource_type = resources.get_resource_info("resource_storage_e3fe0857b61b410db2afc3f44f5f3426")
    api_base_path = resources.get_api_base_path(resource_type)

    file_data = await file_new.read()
    async with httpx.AsyncClient() as client:
        upload_params = {}
        upload_params["object_key"] = file_new.filename

        upload_response = await client.post(
            f"{resources.platform_base_url}{api_base_path}/{resource_id}/files",
            headers=await resources.get_platform_auth_headers(),
            files={"file": file_data},
            params=upload_params
        )
    file_urlll = upload_response.json()



    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {}
    }
    return res

async def get_individuals_id(db: Session, resources: ResourceManager, id: int):


    query = db.query(models.Individuals)
    query = query.filter(
        
        and_(
            models.Individuals.id ==id
        )
    )

    individuals_one = query.first()

    individuals_one =  (
        individuals_one.to_dict() if hasattr(individuals_one, "to_dict") else vars(individuals_one)
        ) if individuals_one else individuals_one




    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
    "individuals_one": individuals_one
}
    }
    return res

async def put_individuals_id(db: Session, resources: ResourceManager, raw_data: schemas.PutIndividualsId):
    id:int = raw_data.id
    name:str = raw_data.name
    gender:str = raw_data.gender




    query = db.query(models.Individuals)
    query = query.filter(
        
        and_(
            models.Individuals.id ==id
        )
    )
    individuals_edited_record = query.first()

    if individuals_edited_record:
        for key, value in {'id': id, 'name': name, 'gender': gender}.items():
            setattr(individuals_edited_record, key, value)

        db.commit()
        db.refresh(individuals_edited_record)

        individuals_edited_record = individuals_edited_record.to_dict() if hasattr(individuals_edited_record, 'to_dict') else vars(individuals_edited_record)


    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
    "individuals_edited_record": individuals_edited_record
}
    }
    return res

async def delete_individuals_id(db: Session, resources: ResourceManager, id: int):



    query = db.query(models.Individuals)
    query = query.filter(
        
        and_(
            models.Individuals.id ==id
        )
    )

    record_to_delete = query.first()
    if record_to_delete:
       db.delete(record_to_delete)
       db.commit()
       individuals_deleted = record_to_delete.to_dict()
    else:
       individuals_deleted = record_to_delete


    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
    "individuals_deleted": individuals_deleted
}
    }
    return res

async def post_individuals(db: Session, resources: ResourceManager, raw_data: schemas.PostIndividuals):
    name:str = raw_data.name
    gender:str = raw_data.gender


    record_to_be_added = {'name': name, 'gender': gender}
    new_individuals = models.Individuals(**record_to_be_added)
    db.add(new_individuals)
    db.commit()
    db.refresh(new_individuals)
    individuals_inserted_record = new_individuals.to_dict()



    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
    "individuals_inserted_record": individuals_inserted_record
}
    }
    return res

