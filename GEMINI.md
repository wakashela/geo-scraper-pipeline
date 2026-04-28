# Geo-Scraper Pipeline

## Project Overview
This is a lightweight Python-based geospatial data scraping pipeline. Its primary purpose is to extract Point of Interest (POI) data from OpenStreetMap (OSM) using the Overpass API and export it to a structured CSV format.

Currently, the pipeline is configured to scrape legal services (lawyers) in a specific geographical area (Kijitonyama, based on the area ID `3606503869`).

### Technologies
- **Python 3.x**
- **Requests:** For handling API calls to the Overpass interpreter.
- **Pandas:** For data manipulation and CSV export.
- **Overpass API:** The primary data source for OpenStreetMap data.

## Building and Running

### Prerequisites
Ensure you have the following Python packages installed:
```bash
pip install requests pandas
```

### Execution
To run the scraper and generate the CSV output:
```bash
python app.py
```
This will produce a file named `kijitonyama_lawyers.csv` in the root directory.

## Development Conventions
- **API Interaction:** The project uses the Overpass QL (Query Language) defined within `app.py`.
- **Data Schema:** The script extracts `name`, `phone`, `email`, `website`, and `addr:street` tags from OSM elements.
- **Error Handling:** The current implementation is a script-style prototype. Future improvements should include robust error handling for API timeouts and malformed JSON responses.
