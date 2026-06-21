This is simple CRUD REST Todo API with not auth. 

to run the application first you need docker to be installed.
1- create `.env` file with all variables defined in .env.example 
2- use `docker compose up --build` to build the container. 
3- run `alembic revision --autogenerate -m "init todo schema"`
4- run `alembic upgrade head`
5- rebuild the container again, and you're ready to go.