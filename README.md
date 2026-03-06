# Containerized Weather Data Pipeline

## Overview
An hourly data pipeline that pulls current weather data from the OpenWeather API for multiple cities, validates, transforms, and loads it into PostgreSQL. The pipeline runs on a schedule via Airflow.

## Architecture
The data pipeline goes through the following steps:
1. Ingest data from the OpenWeather One Call API. Using the ```requests``` library, this component pulls down the current weather data for 10 different cities. City data is hardcoded in ```cities.json```.
2. Validate the data pulled from the API, which involves ensuring that the data is structured as intended and there isn't any missing or corrupted data
3. Transforming the data from into a simple dictionary. This step pulls out the necessary fields from the API data and creates a list of dictionaries, where each element represents a specific location.
4. Loading the data into our PostgreSQL database. Through the use of the ```psycopg``` library, we take the list of dictionaries and insert a record into our database for each element.

Orchestration of this data pipeline is done through Airflow, where a DAG was designed to call this pipeline on an hourly basis.

Analytics modeling is done through dbt core, where data models provide insight into overarching weather trends across the different locations.

### Project Structure
```
data_pipeline
├── airflow
├── postgres
├── README.md
└── src
```
```airflow/```: Contains files pertaining to running the Docker container with the Airflow instance
```postgres```: Contains files pertaining to running the Docker container with the PostgreSQL database instance
```src/```: Contains python scripts that execute the data pipeline

## Setup and Installation
### Requirements
- Unix-based OS (macOS, Linux, etc.)
- OpenWeather One Call API key
- Docker engine
### Installation Steps
1. Navigate to ```src/``` and create an empty .env file. Populate ```.env``` with the following environment variables:
    - The OpenWeather One Call API endpoint. You can copy-paste the endpoint from [here](https://api.openweathermap.org/data/3.0/onecall) and have it assigned to ```API_ENDPOINT```
    - Your OpenWeather One Call API key, assigned to ```API_KEY```
    - The name of the host with your PostgreSQL database, which in this case is ```weather-db``` and assigned to ```POSTGRES_HOST```
    - The name of your PostgreSQL database, which in this case is ```weather_data``` and assigned to ```POSTGRES_DB```
    - A username to login to your database instance, assigned to ```POSTGRES_USER```
    - An associated password to login to your database instance, assigned to ```POSTGRES_PW```
2. Run the ```setup.sh``` script. This script will:
    - Create a Python virtual environment for this project
    - Install all necessary Python dependencies from requirements.txt
    - Create a bridge network in Docker which the Airflow instance can use to communicate with the standalone PostgreSQL database
    - Instantiate Docker containers for your Airflow instances and PostgreSQL database

    **Note**: If Docker is configured on your machine to only run with root privileges, please be sure to run ```setup.sh``` with ```sudo```

## Usage
Once you have setup Airflow, it should automatically take care of running the pipeline on an hourly basis. To verify that the pipeline is running as expected, you can check its status in Airflow UI. To confirm the data is being loaded correctly into your PostgreSQL database, query the hourly_data table.

## Status and Roadmap
Development of the pipeline and orchestration of it is complete. Airflow currently runs a DAG that executes the pipeline on an hourly basis.

The analytics component is still in development and will be added to the project once complete.