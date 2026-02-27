FROM postgres:latest
ENV POSTGRES_USER=postgres
ENV POSTGRES_PASSWORD=postgres
ENV POSTGRES_DB=books
COPY ./scripts/ /docker-entrypoint-initdb.d/
