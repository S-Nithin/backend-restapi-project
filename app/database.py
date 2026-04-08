from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import psycopg2
from psycopg2.extras import RealDictCursor
import time

from .config import settings


#SQLALCHEMY_DATABASE_URL = 'postgresql://<username>:<password>@<ip-address/hostname>:<port>/<database_name>'
SQLALCHEMY_DATABASE_URL = f'postgresql://{settings.db_username}:{settings.db_password}@{settings.db_hostname}:{settings.db_port}/{settings.db_name}'

engine=create_engine(SQLALCHEMY_DATABASE_URL)

SessionLocal=sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base=declarative_base()

#dependancy
def get_db():
   db=SessionLocal()
   try:
      yield db
   finally:
      db.close()
# it is used to talk to database, everytime its called we get a session and send the sql statement to it and then close the session

# while True:
#    try:
#       conn=psycopg2.connect(host='localhost',database='fastapi',user='postgres',password='Nithin-1-7', cursor_factory=RealDictCursor)
#    # conn=psycopg2.connect(host,database,user,password)
#       cursor=conn.cursor()  
#       print("Database Connection was Successfull") 
#       break
#    except Exception as error:
#       print("Connecting to database failed")
#       print("Error:", error)
#       time.sleep(2)