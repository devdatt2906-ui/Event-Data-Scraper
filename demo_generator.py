#!/usr/bin/env python3
"""
Demo Event Generator - Creates sample event data for testing
This simulates what the scraper would collect
"""

import pandas as pd
from datetime import datetime, timedelta
import random
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def generate_sample_events(city="Jaipur", num_events=20):
    """Generate sample event data"""
    
    event_templates = [
        {"name": "Standup Comedy Night", "category": "Events", "venue": "The Comedy Club"},
        {"name": "Rock Concert - Local Bands", "category": "Events", "venue": "City Arena"},
        {"name": "Classical Music Evening", "category": "Events", "venue": "Ravindra Manch"},
        {"name": "Food Festival 2026", "category": "Activities", "venue": "Central Park"},
        {"name": "Art Exhibition - Contemporary", "category": "Activities", "venue": "Jawahar Kala Kendra"},
        {"name": "Shakespeare's Hamlet", "category": "Plays", "venue": "Albert Hall"},
        {"name": "IPL Cricket Match", "category": "Sports", "venue": "Sawai Mansingh Stadium"},
        {"name": "Marathon 2026", "category": "Sports", "venue": "Statue Circle"},
        {"name": "Tech Conference 2026", "category": "Events", "venue": "Hotel Marriott"},
        {"name": "DJ Night - Electronic Music", "category": "Events", "venue": "Blackout Lounge"},
        {"name": "Yoga Workshop", "category": "Activities", "venue": "Wellness Center"},
        {"name": "Photography Workshop", "category": "Activities", "venue": "Photo Studio"},
        {"name": "Musical - The Lion King", "category": "Plays", "venue": "JKK Auditorium"},
        {"name": "Basketball Tournament", "category": "Sports", "venue": "Sports Complex"},
        {"name": "Wine Tasting Event", "category": "Events", "venue": "The Wine Company"},
        {"name": "Kids Carnival", "category": "Activities", "venue": "Fun City Mall"},
        {"name": "Poetry Slam", "category": "Events", "venue": "Cafe Culture"},
        {"name": "Fashion Show", "category": "Events", "venue": "Hotel Clarks Amer"},
        {"name": "Cooking Workshop - Italian", "category": "Activities", "venue": "Culinary Institute"},
        {"name": "Magic Show", "category": "Events", "venue": "Birla Auditorium"}
    ]
    
    sources = ["BookMyShow", "Insider.in"]
    statuses = ["Active"] * 16 + ["Expired"] * 4  # 80% active, 20% expired
    
    events = []
    base_date = datetime.now()
    
    for i in range(num_events):
        template = event_templates[i % len(event_templates)]
        
        # Generate random future dates
        days_ahead = random.randint(1, 60)
        event_date = base_date + timedelta(days=days_ahead)
        
        # Some events have past dates (expired)
        if random.random() < 0.2:  # 20% chance of past event
            days_ago = random.randint(1, 30)
            event_date = base_date - timedelta(days=days_ago)
        
        event = {
            'event_name': template['name'],
            'date': event_date.strftime('%Y-%m-%d'),
            'venue': template['venue'],
            'city': city,
            'category': template['category'],
            'url': f"https://example.com/event-{i+1}",
            'status': 'Expired' if event_date < base_date else 'Active',
            'source': random.choice(sources),
            'scraped_at': (base_date - timedelta(days=random.randint(0, 7))).strftime('%Y-%m-%d %H:%M:%S'),
            'last_updated': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
        
        events.append(event)
    
    return events

def create_demo_excel(filename='events_database.xlsx'):
    """Create demo Excel file with sample events"""
    
    logging.info("Generating sample event data...")
    events = generate_sample_events(city="Jaipur", num_events=25)
    
    # Create DataFrame
    df = pd.DataFrame(events)
    df.columns = ['Event Name', 'Date', 'Venue', 'City', 'Category', 'URL', 'Status', 'Source', 'Scraped At', 'Last Updated']
    
    # Sort by status and date
    df = df.sort_values(['Status', 'Date'], ascending=[False, True])
    
    # Create Excel with formatting
    wb = Workbook()
    sheet = wb.active
    sheet.title = 'Events'
    
    # Headers
    headers = list(df.columns)
    sheet.append(headers)
    
    # Header formatting
    header_font = Font(bold=True, color='FFFFFF')
    header_fill = PatternFill(start_color='4472C4', end_color='4472C4', fill_type='solid')
    
    for col_num, header in enumerate(headers, 1):
        cell = sheet.cell(row=1, column=col_num)
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = Alignment(horizontal='center', vertical='center')
    
    # Add data
    for idx, row in df.iterrows():
        sheet.append(list(row))
    
    # Format status column
    status_col = 7  # Status is 7th column
    for row_num in range(2, len(df) + 2):
        cell = sheet.cell(row=row_num, column=status_col)
        if cell.value == 'Expired':
            cell.fill = PatternFill(start_color='FFB3B3', end_color='FFB3B3', fill_type='solid')
        elif cell.value == 'Active':
            cell.fill = PatternFill(start_color='B3FFB3', end_color='B3FFB3', fill_type='solid')
    
    # Set column widths
    sheet.column_dimensions['A'].width = 35
    sheet.column_dimensions['B'].width = 15
    sheet.column_dimensions['C'].width = 25
    sheet.column_dimensions['D'].width = 12
    sheet.column_dimensions['E'].width = 15
    sheet.column_dimensions['F'].width = 40
    sheet.column_dimensions['G'].width = 12
    sheet.column_dimensions['H'].width = 15
    sheet.column_dimensions['I'].width = 20
    sheet.column_dimensions['J'].width = 20
    
    # Save
    wb.save(filename)
    logging.info(f"Created {filename} with {len(df)} sample events")
    logging.info(f"Active events: {len(df[df['Status'] == 'Active'])}")
    logging.info(f"Expired events: {len(df[df['Status'] == 'Expired'])}")
    
    return filename

if __name__ == "__main__":
    create_demo_excel()
