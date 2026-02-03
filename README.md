# Event Discovery & Tracking Tool

A Python-based web scraping tool that automatically discovers and tracks events from BookMyShow and Insider.in platforms. Perfect for Pixie's photobooth installation planning.

## 🎯 Features

- **Multi-Platform Scraping**: Extracts events from BookMyShow and Insider.in
- **City Selection**: Support for major Indian cities (Jaipur, Delhi, Mumbai, Bangalore, etc.)
- **Smart Deduplication**: Avoids duplicate entries using Event Name + City + Source as unique key
- **Automated Updates**: Runs at regular intervals (default: every 6 hours)
- **Status Tracking**: Automatically marks events as Active or Expired
- **Excel Output**: Stores data in well-formatted Excel file with color coding

## 📋 Data Fields Collected

| Field | Description |
|-------|-------------|
| Event Name | Name of the event |
| Date | Event date/schedule |
| Venue | Event location/venue |
| City | City where event is happening |
| Category | Event type (Events, Plays, Sports, Activities) |
| URL | Direct link to event page |
| Status | Active/Expired |
| Source | Platform (BookMyShow/Insider.in) |
| Scraped At | First time event was discovered |
| Last Updated | Last time event was verified |

## 🚀 Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Setup Steps

1. **Clone or Download the Project**
```bash
cd event-tracker
```

2. **Install Dependencies**
```bash
pip install -r requirements.txt
```

## 💻 Usage

### One-Time Manual Run

Run the scraper once for a specific city:

```bash
python event_scraper.py jaipur
```

Available cities:
- jaipur
- delhi
- mumbai
- bangalore
- pune
- hyderabad
- chennai
- kolkata

### Automated Scheduled Runs

Run the scraper automatically every 6 hours:

```bash
python scheduler.py jaipur
```

Custom interval (e.g., every 12 hours):

```bash
python scheduler.py jaipur 12
```

The scheduler will:
1. Run immediately on start
2. Continue running at specified intervals
3. Log all activities to `scraper.log`

### Stopping the Scheduler

Press `Ctrl+C` to stop the scheduler.

## 📊 Output

### Excel File Structure

The tool creates `events_database.xlsx` with:

- **Header Row**: Blue background, white text
- **Active Events**: Green background in Status column
- **Expired Events**: Red background in Status column
- **Auto-sized Columns**: For easy reading

### Expiry Logic

Events are marked as "Expired" if:
- They haven't been seen in the latest scrape
- AND it's been more than 7 days since last update

## 🔄 Update Logic

1. **New Events**: Added to the database
2. **Existing Events**: 
   - Last Updated timestamp refreshed
   - Status reset to "Active"
3. **Missing Events**: Marked as "Expired" after 7 days

## 🛠 Deduplication Strategy

Events are considered duplicates if they match on:
- Event Name
- City
- Source Platform

This ensures the same event from different scrapes doesn't create duplicates.

## 🔧 Customization

### Change Cities

Edit the `city_codes` dictionary in `event_scraper.py`:

```python
city_codes = {
    'your_city': 'city_code',
    # Add more cities
}
```

### Add More Platforms

Create a new scraping method:

```python
def scrape_new_platform(self):
    # Your scraping logic
    pass
```

And call it in the `main()` function.

### Modify Excel Format

Edit the `update_events()` method in the `EventTracker` class to change:
- Column widths
- Colors
- Fonts
- Additional formatting

## 📝 Logging

All activities are logged to:
- Console (real-time)
- `scraper.log` file (persistent)

Log levels:
- INFO: Normal operations
- WARNING: Non-critical issues
- ERROR: Critical failures

## ⚡ Scalability & Reliability

### Handling Site Changes

The scraper uses multiple fallback strategies:
1. JSON-LD structured data (primary)
2. HTML parsing with class-based selectors (fallback)
3. Generic element detection (last resort)

### Error Handling

- Network timeouts (10 seconds)
- Invalid HTML gracefully skipped
- Failed category scrapes don't stop other categories
- Comprehensive logging for debugging

### Rate Limiting

- 2-second delay between category scrapes
- Respects website load
- Prevents IP blocking

## 🔒 Ethical Scraping

This tool:
- Uses reasonable delays between requests
- Respects robots.txt
- Only scrapes publicly available data
- Uses common User-Agent headers
- Doesn't overwhelm servers

## 🐛 Troubleshooting

### No events found
- Check internet connection
- Verify city name is correct
- Check if websites have changed structure

### Excel file locked
- Close Excel before running the scraper
- Check file permissions

### Import errors
- Ensure all dependencies are installed: `pip install -r requirements.txt`

## 📈 Future Enhancements

Potential improvements:
- Google Sheets integration
- Email notifications for new events
- Filtering by event category
- Price tracking
- Venue capacity information
- API integration (if available)

## 🤝 Contributing

To improve this tool:
1. Test with different cities
2. Add support for new event platforms
3. Enhance error handling
4. Improve data extraction accuracy

## 📄 License

This tool is for educational and business use. Please respect the terms of service of scraped websites.

## ⚠️ Disclaimer

This tool scrapes publicly available data. Users are responsible for:
- Complying with website terms of service
- Using data ethically
- Not overloading servers
- Respecting data privacy

---

**Built for Pixie's Event Discovery Needs** 🎪
