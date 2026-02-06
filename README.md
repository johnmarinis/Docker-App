# Demo Flask App

## Setup

### Install
```
pip3 install -r requirements.txt
```

### Test
```
python3 setup.py test
```

### Start database
```
docker run -d -p 5432:5432 -e POSTGRES_DB=flasksql -e POSTGRES_USER=postgres -e POSTGRES_PASSWORD=password --name postgres postgres
```

### Configure application
```
vim src/config.toml
```

### Populate database
```
python3 src/models.py
```

### Run application
```
python3 src/app.py
```

## Pages

| Page          | Location                          |
| ------------- |:---------------------------------:|
| index         | http://localhost:5000/            |
| health check  | http://localhost:5000/healthcheck |
| users table   | http://localhost:5000/users       |
| prime numbers | http://localhost:5000/prime       |
