# To create the its own python environment for its own dependencies
python3.13 -m venv venv

# enable system configuration before activating the virtual environment 
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass

#activate the virtual environment 
.\venv\Scripts\Activate.ps1

upgrade the pip 
pip install --upgrade pip 

#install our tech stack - fastapi, uvicorn[standard], pydantic, sqlalchemy[asyncio], psycopg2-binary, dishka temporalio
pip install fastapi
pip install uvicorn[standard]
pip install pydantic
pip install sqlalchemy[asyncio]
pip install psycopg2-binary
pip install dishka temporalio

#installing optional tools for development
# black - code formatter 
# isort - import sorter 
# flake8 - linting 
# mypy - static type checking
pip install black isort flake8 mypy


sample project structure 
myproject/
├── app/
│   ├── main.py                # FastAPI entrypoint
│   ├── api/                   # Routers / Endpoints
│   ├── models/                # Pydantic models
│   ├── db/                    # SQLAlchemy Core setup
│   ├── di/                    # Dishka DI configuration
│   └── workflows/             # Temporal workflow definitions
├── tests/
│   └── test_api.py
├── requirements.txt
└── README.md

# install the latest docker 
docker --version
docker run hello-world
#to list all docker containers 
docker ps -a
# setting up temporal work flow in the docker(it has little problem in setting the temporal ) 
docker run -d --name temporal -p 7233:7233 temporalio/auto-setup
docker rm -f temporal 
docker run -d --name temporal -e DB=sqlite -p 7233:7233 temporalio/auto-setup

# when using git bash, activate the environment before starting the application 
source venv/Scripts/activate

# start the application:
uvicorn app.main:app --reload

#swagger url once you start the application
http://127.0.0.1:8000/docs#

