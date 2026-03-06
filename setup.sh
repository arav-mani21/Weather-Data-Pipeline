python3 -m venv .venv

pip3 install -r requirements.txt

docker network create airflow-bridge

cd postgres
docker compose up

cd ../airflow
docker compose up