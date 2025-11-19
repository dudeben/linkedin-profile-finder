"""
LinkedIn Profile Finder - All-in-One Script
Finds LinkedIn profile URLs for a list of names and companies.

Usage:
    python linkedin_finder.py input_file.csv

The script will automatically:
1. Extract name and company data from your CSV
2. Search LinkedIn for each person
3. Create an output file with LinkedIn URLs added
"""

import csv
import sys
import time
from pathlib import Path
from typing import Optional, Tuple


# ============================================================================
# CONFIGURATION - Update this section with your LinkedIn cookie
# ============================================================================

# Get your LinkedIn cookie by:
# 1. Open Chrome and login to LinkedIn
# 2. Press F12 to open Developer Tools
# 3. Go to Application tab -> Cookies -> https://www.linkedin.com
# 4. Find the cookie named 'li_at' and copy its Value
# 5. Paste it below between the quotes

LINKEDIN_COOKIE = "AQEDARBI-8MCfMqeAAABmp47LZ4AAAGawkexnlYAfYwfdSpF_aDZzbl301UWYtFWjAZslrQ0INv6Ny8NZUF-6FTFrbukatkFJlZ4-57IlA7YBrsbHWbr1K9D117sD74H4mA0u9D7kkhs2yau4hXQf7Vu"

# ChromeDriver location (usually installed to C:\chromedriver\chromedriver.exe)
CHROMEDRIVER_PATH = "C:/chromedriver/chromedriver.exe"

# Column indices in your orders CSV file
# BB=53 (First Name), BC=54 (Last Name), BD=55 (Company)
FIRST_NAME_COLUMN = 53  # Column BB
LAST_NAME_COLUMN = 54   # Column BC
COMPANY_COLUMN = 55     # Column BD

# ============================================================================
# END CONFIGURATION
# ============================================================================


def extract_data_from_orders_csv(input_file: str) -> list:
    """
    Extract name and company data from orders CSV file.

    Args:
        input_file: Path to the orders CSV file

    Returns:
        List of dictionaries with 'name' and 'company' keys
    """
    print(f"\n📄 Reading data from: {input_file}")

    data = []
    rows_skipped = 0

    try:
        with open(input_file, 'r', encoding='utf-8-sig') as f:
            reader = csv.reader(f)
            header = next(reader)  # Skip header

            for row_num, row in enumerate(reader, start=2):
                # Check if row has enough columns
                if len(row) <= COMPANY_COLUMN:
                    rows_skipped += 1
                    continue

                # Extract data
                first_name = row[FIRST_NAME_COLUMN].strip()
                last_name = row[LAST_NAME_COLUMN].strip()
                company = row[COMPANY_COLUMN].strip()

                # Skip rows with missing data
                if not first_name or not last_name or not company:
                    rows_skipped += 1
                    continue

                # Skip obvious non-person entries (addresses, departments, etc.)
                full_name = f"{first_name} {last_name}"
                if any(keyword in full_name.upper() for keyword in
                       ['DELIVERY', 'CAMPUS', 'CENTRAL', 'RECEIVING', 'DEPARTMENT']):
                    print(f"  ⏭️  Skipping non-person entry: {full_name}")
                    rows_skipped += 1
                    continue

                data.append({
                    'name': full_name,
                    'company': company,
                    'role': ''
                })

        print(f"✅ Extracted {len(data)} valid records")
        if rows_skipped > 0:
            print(f"⏭️  Skipped {rows_skipped} rows (missing data or non-person entries)")

        return data

    except FileNotFoundError:
        print(f"❌ Error: File not found: {input_file}")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Error reading CSV: {e}")
        sys.exit(1)


def search_linkedin_profile(name: str, company: str) -> Optional[str]:
    """
    Search for a LinkedIn profile.

    Args:
        name: Person's name
        company: Company name

    Returns:
        LinkedIn profile URL or None if not found
    """
    try:
        from selenium import webdriver
        from selenium.webdriver.chrome.service import Service
        from selenium.webdriver.chrome.options import Options
        from selenium.webdriver.common.by import By

        # Setup Chrome in headless mode (runs in background)
        options = Options()
        options.add_argument('--headless')
        options.add_argument('--no-sandbox')
        options.add_argument('--disable-dev-shm-usage')
        options.add_argument('--disable-gpu')
        options.add_argument('--log-level=3')  # Suppress logs

        service = Service(CHROMEDRIVER_PATH)
        driver = webdriver.Chrome(service=service, options=options)

        try:
            # Set LinkedIn cookie
            driver.get('https://www.linkedin.com')
            driver.add_cookie({
                'name': 'li_at',
                'value': LINKEDIN_COOKIE,
                'domain': '.linkedin.com'
            })

            # Build search query
            query = f"{name} {company}"
            search_url = f'https://www.linkedin.com/search/results/people/?keywords={query.replace(" ", "+")}'

            # Navigate to search results
            driver.get(search_url)
            time.sleep(4)  # Wait for page to load

            # Find all profile links
            profile_links = driver.find_elements(By.CSS_SELECTOR, 'a[href*="/in/"]')

            if not profile_links:
                driver.quit()
                return None

            # Get first valid profile URL
            for link in profile_links:
                href = link.get_attribute('href')
                if href and '/in/' in href:
                    clean_url = href.split('?')[0]
                    # Validate it's a real profile URL (not a search result page, etc.)
                    if clean_url.count('/in/') == 1 and len(clean_url.split('/in/')[-1]) > 3:
                        driver.quit()
                        return clean_url

            driver.quit()
            return None

        except Exception as e:
            print(f"    ⚠️  Search error: {e}")
            driver.quit()
            return None

    except ImportError:
        print("\n❌ Error: selenium package not installed!")
        print("Please run: pip install selenium")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Setup error: {e}")
        return None


def process_records(data: list, output_file: str):
    """
    Process all records and find LinkedIn profiles.

    Args:
        data: List of dictionaries with name/company
        output_file: Path to save results
    """
    print(f"\n🔍 Searching LinkedIn for {len(data)} people...")
    print(f"💾 Results will be saved to: {output_file}\n")
    print("=" * 80)

    results = []
    found_count = 0

    for idx, record in enumerate(data, 1):
        name = record['name']
        company = record['company']

        print(f"\n[{idx}/{len(data)}] {name} @ {company}")

        # Search for profile
        profile_url = search_linkedin_profile(name, company)

        # Store result
        result = {
            'name': name,
            'company': company,
            'role': record.get('role', ''),
            'linkedin_url': profile_url if profile_url else 'NOT_FOUND'
        }
        results.append(result)

        if profile_url:
            found_count += 1
            print(f"  ✅ Found: {profile_url}")
        else:
            print(f"  ❌ Not found")

        # Save results after each row (in case of interruption)
        save_results(results, output_file)

        # Rate limiting to avoid LinkedIn blocking
        if idx < len(data):  # Don't wait after last item
            time.sleep(2)

    print("\n" + "=" * 80)
    print(f"\n🎉 Complete!")
    print(f"   Found: {found_count}/{len(data)} profiles")
    print(f"   Output: {output_file}")
    print()


def save_results(results: list, output_file: str):
    """
    Save results to CSV file.

    Args:
        results: List of result dictionaries
        output_file: Path to output CSV
    """
    with open(output_file, 'w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=['name', 'company', 'role', 'linkedin_url'])
        writer.writeheader()
        writer.writerows(results)


def main():
    """Main entry point."""
    print("\n" + "=" * 80)
    print("  LinkedIn Profile Finder")
    print("=" * 80)

    # Check command line arguments
    if len(sys.argv) < 2:
        print("\n❌ Error: No input file specified!")
        print("\nUsage:")
        print("  python linkedin_finder.py your_orders_file.csv")
        print("\nExample:")
        print("  python linkedin_finder.py orders_test.csv")
        print()
        sys.exit(1)

    input_file = sys.argv[1]

    # Check if file exists
    if not Path(input_file).exists():
        print(f"\n❌ Error: File not found: {input_file}")
        sys.exit(1)

    # Create output filename
    input_path = Path(input_file)
    output_file = str(input_path.parent / f"{input_path.stem}_with_linkedin.csv")

    # Check cookie is configured
    if not LINKEDIN_COOKIE or LINKEDIN_COOKIE == "YOUR_COOKIE_HERE":
        print("\n❌ Error: LinkedIn cookie not configured!")
        print("\nPlease edit linkedin_finder.py and add your LinkedIn cookie.")
        print("See the instructions at the top of the file.")
        print()
        sys.exit(1)

    # Extract data from orders CSV
    data = extract_data_from_orders_csv(input_file)

    if not data:
        print("\n❌ No valid data found in CSV file!")
        sys.exit(1)

    # Process records and find LinkedIn profiles
    process_records(data, output_file)


if __name__ == "__main__":
    main()
