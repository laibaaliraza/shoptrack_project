# ShopTrack

## Project Overview
Price tracking and web scraping application.

## Features
- Product search
- Web scraping
- Price tracking
- Price history
- Scheduled price checking
- Notifications
- Retry and exponential backoff
- Prometheus metrics
- Grafana monitoring
- Docker deployment

## Tech Stack
- Python 3.10
- FastAPI
- HTTPX
- SQLModel
- APScheduler
- Prometheus
- Grafana
- Docker

## Project Structure

## Installation

## Running with Docker

docker compose up --build -d

## API Endpoints

/health
/search?q=laptop
/metrics

## Monitoring

Prometheus: localhost:9090
Grafana: localhost:3001

## Metrics

scraper_requests_total
scraper_active_requests
scraper_duration_seconds
scraper_errors_total
