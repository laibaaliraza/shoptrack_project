from prometheus_client import Counter, Histogram, Gauge
Scraper_Requests=Counter(
    "scraper_requests_total",
    "Total Scraper Requests",
    ["scraper"],
)
Scraper_Errors=Counter(
    "scraper_errors_total",
    "Total Scraper Errors",
    ["scraper"],
)
Scraper_Duration=Histogram(
    "scraper_duration_seconds",
    "Scraper Request Duration",
    ["scraper"],
)
Scraper_Active_requests=Gauge(
    "scraper_active_requests",
    "Total number of active scraper requests",
    ["scraper"],
)