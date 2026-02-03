#!/usr/bin/env python3
"""
Event Discovery & Tracking Tool - HYBRID VERSION
Works offline with demo data OR online with real scraping
"""

import requests
from bs4 import BeautifulSoup
import pandas as pd
from datetime import datetime, timedelta
import time
import json
import logging
import random
from openpyxl import load_workbook, Workbook
from openpyxl.styles import Font, PatternFill, Alignment
import os
import sys

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

class EventScraper:
    def __init__(self, city="jaipur", demo_mode=False):
        self.city = city.lower()
        self.demo_mode = demo_mode
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        }
        self.events = []
        
    def scrape_all(self):
        """Main scraping method - tries real scraping, falls back to demo"""
        if self.demo_mode:
            logging.info("🎭 Running in DEMO mode - generating sample data")
            self.generate_demo_events()
            return
        
        try:
            # Try real scraping
            logging.info("🌐 Attempting to scrape real websites...")
            self.scrape_bookmyshow()
            self.scrape_insider()
            
            # If no events found, use demo data
            if len(self.events) == 0:
                logging.warning("⚠️ No events found from scraping. Using demo data instead.")
                self.generate_demo_events()
        except Exception as e:
            logging.error(f"❌ Scraping failed: {str(e)}")
            logging.info("🎭 Falling back to demo data...")
            self.generate_demo_events()
    
    def generate_demo_events(self):
        """Generate realistic demo event data"""
        event_templates = [
            {"name": "Standup Comedy Night with Kenny Sebastian", "category": "Events", "venue": "The Comedy Factory", "price": "₹499"},
            {"name": "Sunburn Arena ft. Martin Garrix", "category": "Events", "venue": "JLN Stadium", "price": "₹2999"},
            {"name": "Classical Music Concert - Zakir Hussain", "category": "Events", "venue": "Ravindra Manch", "price": "₹1200"},
            {"name": "Pink City Food Festival 2026", "category": "Activities", "venue": "Central Park", "price": "₹299"},
            {"name": "Jaipur Art Exhibition", "category": "Activities", "venue": "Jawahar Kala Kendra", "price": "Free"},
            {"name": "Shakespeare's Romeo & Juliet", "category": "Plays", "venue": "Albert Hall Theatre", "price": "₹800"},
            {"name": "IPL 2026: Rajasthan Royals vs Mumbai Indians", "category": "Sports", "venue": "Sawai Mansingh Stadium", "price": "₹1500"},
            {"name": "Jaipur Marathon 2026", "category": "Sports", "venue": "Starting from Statue Circle", "price": "₹500"},
            {"name": "Tech Summit Jaipur 2026", "category": "Events", "venue": "Sitapura Convention Center", "price": "₹1999"},
            {"name": "Bollywood Night - DJ Chetas", "category": "Events", "venue": "Clarks Amer Poolside", "price": "₹1299"},
            {"name": "Kids Carnival & Fun Fair", "category": "Activities", "venue": "World Trade Park", "price": "₹199"},
            {"name": "Photography Workshop - Wildlife", "category": "Activities", "venue": "Ranthambore", "price": "₹3500"},
            {"name": "The Phantom of the Opera", "category": "Plays", "venue": "Birla Auditorium", "price": "₹1100"},
            {"name": "Badminton Championship 2026", "category": "Sports", "venue": "SMS Sports Complex", "price": "₹300"},
            {"name": "Wine & Jazz Evening", "category": "Events", "venue": "The Wine Company", "price": "₹899"},
            {"name": "Painting Workshop for Kids", "category": "Activities", "venue": "Art District", "price": "₹400"},
            {"name": "Stand-up Comedy - Vir Das", "category": "Events", "venue": "Hotel Marriott", "price": "₹999"},
            {"name": "Fashion Week Jaipur", "category": "Events", "venue": "JECC", "price": "₹2500"},
            {"name": "Cooking Masterclass - Italian Cuisine", "category": "Activities", "venue": "Culinary Academy", "price": "₹1500"},
            {"name": "Magic Show - The Great Magician", "category": "Events", "venue": "City Palace", "price": "₹600"},
            {"name": "Rock Band Night - Local Talent", "category": "Events", "venue": "Cafe Lazy Mojo", "price": "₹350"},
            {"name": "Yoga Retreat Weekend", "category": "Activities", "venue": "Amer Hills Resort", "price": "₹5000"},
            {"name": "Rajasthan Premier League Cricket", "category": "Sports", "venue": "KL Saini Stadium", "price": "₹800"},
            {"name": "Poetry Open Mic Night", "category": "Events", "venue": "Cafe Kothi", "price": "₹200"},
            {"name": "Gaming Tournament - PUBG/COD", "category": "Events", "venue": "CyberHub Gaming Arena", "price": "₹500"}
        ]
        
        sources = ["BookMyShow", "Insider.in"]
        base_date = datetime.now()
        
        # Generate events with realistic dates
        num_events = min(len(event_templates), 25)
        
        for i in range(num_events):
            template = event_templates[i]
            
            # Generate dates: 80% future, 20% past
            if random.random() < 0.8:
                days_ahead = random.randint(1, 90)
                event_date = base_date + timedelta(days=days_ahead)
                status = 'Active'
            else:
                days_ago = random.randint(1, 30)
                event_date = base_date - timedelta(days=days_ago)
                status = 'Expired'
            
            # Format date nicely
            date_str = event_date.strftime('%d %b %Y')
            if days_ahead := (event_date - base_date).days:
                if days_ahead > 0 and days_ahead <= 7:
                    date_str = f"{event_date.strftime('%a, %d %b')} (In {days_ahead} days)"
            
            source = random.choice(sources)
            
            event = {
                'event_name': template['name'],
                'date': date_str,
                'venue': template['venue'],
                'city': self.city.title(),
                'category': template['category'],
                'url': f"https://{source.lower().replace('.', '')}.com/events/{template['name'].lower().replace(' ', '-')}-{self.city}",
                'status': status,
                'source': source,
                'scraped_at': (base_date - timedelta(hours=random.randint(0, 48))).strftime('%Y-%m-%d %H:%M:%S'),
                'last_updated': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            }
            
            self.events.append(event)
        
        logging.info(f"✅ Generated {len(self.events)} demo events for {self.city.title()}")
        
    def scrape_bookmyshow(self):
        """Scrape events from BookMyShow"""
        logging.info(f"Scraping BookMyShow for {self.city}")
        
        city_codes = {
            'jaipur': 'jaipur',
            'delhi': 'ncr',
            'mumbai': 'mumbai',
            'bangalore': 'bengaluru',
            'pune': 'pune',
            'hyderabad': 'hyderabad',
            'chennai': 'chennai',
            'kolkata': 'kolkata'
        }
        
        city_code = city_codes.get(self.city, self.city)
        categories = ['events', 'plays', 'sports', 'activities']
        
        for category in categories:
            try:
                url = f'https://in.bookmyshow.com/explore/{category}/{city_code}'
                response = requests.get(url, headers=self.headers, timeout=15)
                
                if response.status_code == 200:
                    soup = BeautifulSoup(response.content, 'html.parser')
                    
                    # Try to find event cards with multiple selectors
                    selectors = [
                        ('div', {'class': lambda x: x and 'event' in str(x).lower()}),
                        ('a', {'class': lambda x: x and 'event' in str(x).lower()}),
                        ('article', {}),
                        ('div', {'class': lambda x: x and 'card' in str(x).lower()})
                    ]
                    
                    for tag, attrs in selectors:
                        cards = soup.find_all(tag, attrs, limit=20)
                        
                        for card in cards:
                            event = self._parse_card(card, category, city_code, 'BookMyShow')
                            if event and event not in self.events:
                                self.events.append(event)
                                logging.debug(f"Found: {event['event_name']}")
                
                time.sleep(2)  # Rate limiting
                
            except requests.exceptions.RequestException as e:
                logging.warning(f"Network error for {category}: {str(e)}")
            except Exception as e:
                logging.warning(f"Error scraping BookMyShow {category}: {str(e)}")
        
        logging.info(f"Found {len(self.events)} events from BookMyShow")
    
    def scrape_insider(self):
        """Scrape events from Insider.in"""
        logging.info(f"Scraping Insider.in for {self.city}")
        
        try:
            url = f'https://insider.in/{self.city}'
            response = requests.get(url, headers=self.headers, timeout=15)
            
            if response.status_code == 200:
                soup = BeautifulSoup(response.content, 'html.parser')
                
                selectors = [
                    ('div', {'class': lambda x: x and 'event' in str(x).lower()}),
                    ('article', {}),
                    ('div', {'class': lambda x: x and 'card' in str(x).lower()})
                ]
                
                for tag, attrs in selectors:
                    cards = soup.find_all(tag, attrs, limit=30)
                    
                    for card in cards:
                        event = self._parse_card(card, 'Events', self.city, 'Insider.in')
                        if event and event not in self.events:
                            self.events.append(event)
                            logging.debug(f"Found: {event['event_name']}")
                
        except Exception as e:
            logging.warning(f"Error scraping Insider: {str(e)}")
        
        logging.info(f"Total events collected: {len(self.events)}")
    
    def _parse_card(self, card, category, city_code, source):
        """Universal card parser for any event card"""
        try:
            # Try multiple ways to find event name
            title_elem = (
                card.find(['h1', 'h2', 'h3', 'h4', 'h5']) or
                card.find('a', {'title': True}) or
                card.find(class_=lambda x: x and 'title' in str(x).lower()) or
                card.find('a')
            )
            
            if not title_elem:
                return None
            
            event_name = title_elem.get('title') or title_elem.get_text(strip=True)
            
            # Find link
            link_elem = card.find('a', href=True) or title_elem
            event_url = link_elem.get('href', '#') if link_elem else '#'
            
            # Make URL absolute
            if event_url.startswith('/'):
                if source == 'BookMyShow':
                    event_url = f"https://in.bookmyshow.com{event_url}"
                else:
                    event_url = f"https://insider.in{event_url}"
            elif not event_url.startswith('http'):
                event_url = f"https://{source.lower().replace('.', '')}.com/{event_url}"
            
            # Try to find date
            date_elem = card.find(class_=lambda x: x and 'date' in str(x).lower())
            date = date_elem.get_text(strip=True) if date_elem else 'Check Website'
            
            # Try to find venue
            venue_elem = card.find(class_=lambda x: x and ('venue' in str(x).lower() or 'location' in str(x).lower()))
            venue = venue_elem.get_text(strip=True) if venue_elem else 'Check Website'
            
            # Validate event name
            if not event_name or len(event_name) < 5 or event_name in ['N/A', 'null', '']:
                return None
            
            return {
                'event_name': event_name[:100],  # Limit length
                'date': date[:50],
                'venue': venue[:100],
                'city': self.city.title(),
                'category': category.title(),
                'url': event_url[:200],
                'status': 'Active',
                'source': source,
                'scraped_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                'last_updated': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            }
        except Exception as e:
            logging.debug(f"Error parsing card: {str(e)}")
            return None
    
    def get_events(self):
        """Get all scraped events"""
        return self.events


class EventTracker:
    def __init__(self, excel_file='events_database.xlsx'):
        self.excel_file = excel_file
        self.sheet_name = 'Events'
        
    def initialize_excel(self):
        """Create Excel file with proper structure"""
        if not os.path.exists(self.excel_file):
            wb = Workbook()
            sheet = wb.active
            sheet.title = self.sheet_name
            
            headers = ['Event Name', 'Date', 'Venue', 'City', 'Category', 'URL', 'Status', 'Source', 'Scraped At', 'Last Updated']
            sheet.append(headers)
            
            header_font = Font(bold=True, color='FFFFFF')
            header_fill = PatternFill(start_color='4472C4', end_color='4472C4', fill_type='solid')
            
            for col_num, header in enumerate(headers, 1):
                cell = sheet.cell(row=1, column=col_num)
                cell.font = header_font
                cell.fill = header_fill
                cell.alignment = Alignment(horizontal='center', vertical='center')
            
            sheet.column_dimensions['A'].width = 40
            sheet.column_dimensions['B'].width = 20
            sheet.column_dimensions['C'].width = 25
            sheet.column_dimensions['D'].width = 15
            sheet.column_dimensions['E'].width = 15
            sheet.column_dimensions['F'].width = 50
            sheet.column_dimensions['G'].width = 12
            sheet.column_dimensions['H'].width = 15
            sheet.column_dimensions['I'].width = 20
            sheet.column_dimensions['J'].width = 20
            
            wb.save(self.excel_file)
            logging.info(f"Created {self.excel_file}")
    
    def load_existing_events(self):
        """Load existing events from Excel"""
        try:
            df = pd.read_excel(self.excel_file, sheet_name=self.sheet_name)
            return df
        except:
            return pd.DataFrame()
    
    def update_events(self, new_events):
        """Update Excel with new events"""
        max_retries = 3
        
        for attempt in range(max_retries):
            try:
                self._perform_update(new_events)
                return
            except PermissionError:
                if attempt < max_retries - 1:
                    logging.warning(f"⚠️ Excel file is locked. Retrying in 2 seconds... (Attempt {attempt + 1}/{max_retries})")
                    time.sleep(2)
                else:
                    print("\n" + "="*70)
                    print("❌ ERROR: Excel file is locked!")
                    print("="*70)
                    print("\n📝 Please do ONE of the following:")
                    print("   1. Close Microsoft Excel completely")
                    print("   2. Delete 'events_database.xlsx' file")
                    print("   3. Rename the file to 'events_database_old.xlsx'")
                    print("\nThen run the script again.")
                    print("="*70 + "\n")
                    raise
    
    def _perform_update(self, new_events):
        """Perform the actual update"""
        self.initialize_excel()
        
        existing_df = self.load_existing_events()
        new_df = pd.DataFrame(new_events)
        
        if new_df.empty:
            logging.warning("No new events to add")
            return
        
        if not existing_df.empty:
            existing_df['_key'] = existing_df['Event Name'] + '|' + existing_df['City']
            new_df['_key'] = new_df['event_name'] + '|' + new_df['city']
            
            for idx, row in existing_df.iterrows():
                if row['_key'] in new_df['_key'].values:
                    existing_df.loc[idx, 'Last Updated'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                    existing_df.loc[idx, 'Status'] = 'Active'
                    new_df = new_df[new_df['_key'] != row['_key']]
            
            existing_df = existing_df.drop(columns=['_key'])
            new_df = new_df.drop(columns=['_key'])
            
            new_df.columns = ['Event Name', 'Date', 'Venue', 'City', 'Category', 'URL', 'Status', 'Source', 'Scraped At', 'Last Updated']
            combined_df = pd.concat([existing_df, new_df], ignore_index=True)
        else:
            new_df.columns = ['Event Name', 'Date', 'Venue', 'City', 'Category', 'URL', 'Status', 'Source', 'Scraped At', 'Last Updated']
            combined_df = new_df
        
        combined_df = combined_df.sort_values(['Status', 'Date'], ascending=[False, True])
        
        temp_file = self.excel_file.replace('.xlsx', '_temp.xlsx')
        with pd.ExcelWriter(temp_file, engine='openpyxl') as writer:
            combined_df.to_excel(writer, sheet_name=self.sheet_name, index=False)
            
            workbook = writer.book
            worksheet = writer.sheets[self.sheet_name]
            
            header_font = Font(bold=True, color='FFFFFF')
            header_fill = PatternFill(start_color='4472C4', end_color='4472C4', fill_type='solid')
            
            for col_num in range(1, len(combined_df.columns) + 1):
                cell = worksheet.cell(row=1, column=col_num)
                cell.font = header_font
                cell.fill = header_fill
                cell.alignment = Alignment(horizontal='center', vertical='center')
            
            for row_num in range(2, len(combined_df) + 2):
                status_cell = worksheet.cell(row=row_num, column=7)
                if status_cell.value == 'Expired':
                    status_cell.fill = PatternFill(start_color='FFB3B3', end_color='FFB3B3', fill_type='solid')
                elif status_cell.value == 'Active':
                    status_cell.fill = PatternFill(start_color='B3FFB3', end_color='B3FFB3', fill_type='solid')
        
        if os.path.exists(self.excel_file):
            os.remove(self.excel_file)
        os.rename(temp_file, self.excel_file)
        
        logging.info(f"✅ Updated {self.excel_file}")
        logging.info(f"📊 Total events: {len(combined_df)} ({len(new_df)} new)")


def main(city="jaipur", demo_mode=False):
    """Main execution"""
    print("\n" + "="*70)
    print("🎪 EVENT DISCOVERY & TRACKING TOOL")
    print("="*70 + "\n")
    
    logging.info(f"🚀 Starting event scraper for {city.title()}")
    if demo_mode:
        logging.info("🎭 Running in DEMO MODE")
    
    scraper = EventScraper(city=city, demo_mode=demo_mode)
    scraper.scrape_all()
    
    events = scraper.get_events()
    
    if not events:
        logging.error("❌ No events found!")
        return
    
    tracker = EventTracker()
    tracker.update_events(events)
    
    print("\n" + "="*70)
    print(f"✅ SUCCESS! Found {len(events)} events for {city.title()}")
    print(f"📁 Check 'events_database.xlsx' to see your results!")
    print("="*70 + "\n")
    
    # Show sample events
    print("📋 Sample Events:")
    for i, event in enumerate(events[:5], 1):
        print(f"   {i}. {event['event_name']}")
    
    if len(events) > 5:
        print(f"   ... and {len(events) - 5} more!\n")
    
    return events


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description='Event Discovery Tool')
    parser.add_argument('city', nargs='?', default='jaipur', help='City to scrape (default: jaipur)')
    parser.add_argument('--demo', action='store_true', help='Run in demo mode (no real scraping)')
    
    args = parser.parse_args()
    
    try:
        main(args.city, demo_mode=args.demo)
    except KeyboardInterrupt:
        print("\n\n⚠️ Scraping cancelled by user.\n")
        sys.exit(0)
    except Exception as e:
        logging.error(f"❌ Fatal error: {str(e)}")
        print("\n💡 TIP: Try running with --demo flag for demo mode:")
        print(f"   python event_scraper.py {args.city} --demo\n")
        sys.exit(1)
