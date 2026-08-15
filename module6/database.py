from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

SQLALCHEMY_DATABASE_URL = 'sqlite:///./todos.db'

engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={'check_same_thread': False})

Sessionlocal = sessionmaker(autoflush=False, autocommit=False, bind=engine)

Base = declarative_base()

# from sqlalchemy import create_engine
# from sqlalchemy.orm import sessionmaker
# from sqlalchemy.ext.declarative import declarative_base
# SQLALCHEMY_DATABASE_URL="sqlite:///./student.db"


# engine=create_engine(SQLALCHEMY_DATABASE_URL,connect_args={"check_same_thread":False})

# Sessionlocal=sessionmaker(autoflush=False,autocommit=False,bind=engine)

# Base=declarative_base()



# from sqlalchemy import create_engine
# from sqlalchemy.orm import sessionmaker
# from sqlalchemy.ext.declarative import declarative_base
# SQLALCHEMY_CREATE_URL='sqlite:///./practice.db'

# engine=create_engine(SQLALCHEMY_CREATE_URL,connect_args={'check_same_thread':False})

# Sessionlocal=sessionmaker(autoflush= False,autocommit=False,bind=engine)
# Base=declarative_base()
