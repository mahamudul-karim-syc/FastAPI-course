from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base
SQLALCHEMY_DATABASE_URL='sqlite:///./todosapp.db'

# SQLALCHEMY_DATABASE_URL = "postgresql://postgres:password@localhost/todoapp"
#SQLALCHEMY_DATABASE_URL = "postgresql://postgres.nrztbortbpjlgqfokyin:mahamudul123@aws-0-ap-southeast-1.pooler.supabase.com:5432/postgres"
engine=create_engine(SQLALCHEMY_DATABASE_URL)
Sessionlocal=sessionmaker(autoflush=False,autocommit=False,bind=engine)
Base=declarative_base()

