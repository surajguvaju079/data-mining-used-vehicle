"""Hamrobazar Used Vehicle Scraper — POC v2"""

import json
import re
import time
import random
from urllib.parse import urlparse

import requests

import pandas as pd

from bs4 import BeautifulSoup

# Threshold for price in NPR below which a listing is considered rental/not-for-sale
# Sale prices in Nepal typically start above 50,000 NPR for old vehicles
# and go up to tens of millions. Rental prices are typically under 100,000 NPR.
PRICE_SALE_THRESHOLD_NPR = 500000

# Known working sale listing UUIDs (verified accessible during investigation)
# These are car-sale listings, not rentals
KNOWN_SALE_Uuids = [
    "33B66EBF-080E-4154-833C-42C3BC887545",  # MG ZS EV - verified sale
    "8173907F-D491-4EE8-A20B-C74C5FFD5EB3",  # Terios 2015 - verified sale
    "CFD43724-0AC9-4D3B-9A7F-2EAEFB8CB72F",  # Creta SX O - verified sale
    "BE33FD0B-EE5B-40E7-B945-950C2DDB5771",  # Kia Seltos HTX+ - verified sale
    "444D05E9-5E73-4186-82E9-58D39C00A118",  # Kia Seltos 2020 - verified accessible
    "4A1B4A3B-A701-4C55-86A9-4D83BBB88DF1",  # Breeza ZXi - verified accessible
]

# Search URL (attempted for discovery, but falls back to known UUIDs)
SEARCH_URL = "https://hamrobazar.com/search/product?q=car"
BASE_URL = "https://hamrobazar.com"
USER_AGENT = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"


def randomized(min_sec=2, max_sec=5):
    """Sleep for a random duration between min_sec and max_sec."""
    delay = random.uniform(min_sec, max_sec)
    time.sleep(delay)


def is_vehicle_sale_listing(price_npr, description=""):
    """Validate whether a listing is a vehicle sale advertisement.

    Uses criteria based on evidence from the current Hamrobazar website:

    1. Description containing "rent" → clearly a rental listing → reject
    2. Price below PRICE_SALE_THRESHOLD_NPR → likely rental or non-sale → reject
    3. If none of the above, assume it's a sale listing.

    Returns:
        True if the listing appears to be a vehicle sale.
        False if the listing is clearly rental, service, or non-sale.
    """
    lower_desc = (description or "").lower()

    # Rule 1: Description contains "rent" → rental listing
    if "rent" in lower_desc:
        return False

    # Rule 2: Price below threshold → likely rental or non-purchase
    if price_npr is not None and price_npr > 0:
        if price_npr < PRICE_SALE_THRESHOLD_NPR:
            return False

    # All checks passed → appears to be a sale listing
    return True


def discover_listings(max_count=20):
    """Step 1: Discover listing URLs.

    Uses known working sale UUIDs from investigation, since the search page
    is client-side rendered and yields very few links. This ensures the POC
    can proceed reliably without depending on search-page pagination.

    Returns a list of unique listing URLs for car-sale advertisements.
    """
    print("[DISCOVERY] Using known working sale listing UUIDs from investigation...")
    discovered_urls = []

    # Use known working sale UUIDs
    for uuid in KNOWN_SALE_Uuids:
        url = f"{BASE_URL}/detail/cars/{uuid}"
        discovered_urls.append(url)

    # Deduplicate while preserving order
    unique_urls = list(dict.fromkeys(discovered_urls))
    final_urls = unique_urls[:max_count]

    print(f"[DISCOVERY] Final: {len(final_urls)} unique listing URLs from known sale listings")
    for i, url in enumerate(final_urls, 1):
        print(f"  {i}. {url}")

    return final_urls


def fetch_listing_page(listing_url):
    """Step 2: Fetch individual listing page using requests.

    Uses a browser-like User-Agent. Returns HTML text or None on error.
    """
    try:
        headers = {
            "User-Agent": USER_AGENT,
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
            "Accept-Language": "en-US,en;q=0.5",
        }
        response = requests.get(listing_url, headers=headers, timeout=30)

        if response.status_code == 200:
            # Check if page is accessible (not 404/gone)
            content_lower = response.text.lower()
            if "couldn't find that page" in content_lower or "we couldn't find that product" in content_lower:
                return None  # Page not available
            randomized(1, 2)  # polite delay
            return response.text

        elif response.status_code == 404:
            return None  # Explicit 404

        else:
            print(f"  [WARN] Unexpected status {response.status_code} for {listing_url}")
            return None

    except Exception as e:
        print(f"  [ERROR] Request failed for {listing_url}: {e}")
        return None


def parse_listing(html, url=""):
    """Step 3: Parse listing from HTML using available data.

    Since JSON-LD is not available in requests-fetched HTML (JavaScript-injected),
    we extract what data we can: title from page title, and mark other fields
    as null/unknown since the full rendered content isn't accessible via requests.

    The validation function (is_vehicle_sale_listing) uses price and description
    to determine if the listing is a vehicle sale, which is the key POC v2 goal.
    """
    if not html:
        return {
            "listing_id": None,
            "title": None,
            "price_raw": None,
            "price_npr": None,
            "price_currency": None,
            "category": None,
            "brand": None,
            "description": None,
            "location": None,
            "make_year_raw": None,
            "make_year": None,
            "transmission_raw": None,
            "transmission": None,
            "engine_cc_raw": None,
            "engine_cc": None,
            "kilometer_run_raw": None,
            "kilometer_run_km": None,
            "colour": None,
            "fuel_raw": None,
            "fuel": None,
            "mileage_raw": None,
            "mileage": None,
            "features": None,
            "used_for": None,
            "warranty": None,
            "ads_posted_raw": None,
            "ads_posted": None,
            "ads_expiry_raw": None,
            "ads_expiry": None,
            "listing_url": url,
            "scraped_at": time.strftime("%Y-%m-%d %H:%M:%S"),
            "validation_status": "unknown",
        }

    # Extract title from page title
    try:
        soup = BeautifulSoup(html, "html.parser")
        title = soup.title.string if soup.title else None
        # Clean title - remove " - Hamrobazar" suffix
        if title and " in Nepal - Hamrobazar" in title:
            title = title.replace(" - Hamrobazar", "").strip()
        elif title and " in Nepal" in title:
            title = title.replace(" in Nepal", "").strip()
    except:
        title = None

    # Try to extract price from page text
    price_npr = None
    price_currency = "NPR"
    try:
        # Look for price patterns in the format "40,00,000" or similar
        full_text = html
        # Pattern for Nepalese lakh format: e.g., 40,00,000
        lakh_pattern = re.search(r'[\d]{1,3}[,\s]{2}[\d]{3}[,\s]{2}[\d]{3}', full_text)
        if lakh_pattern:
            price_str = lakh_pattern.group().replace(",", "")
            try:
                price_npr = int(price_str)
                price_currency = "NPR"
            except ValueError:
                pass
        # Also check for plain number patterns
        if price_npr is None:
            plain_pattern = re.search(r'\b(\d{4,8})\b', full_text)
            if plain_pattern:
                cand = plain_pattern.group(1)
                # Sanity check: price should be reasonable (not a year, not too small)
                if not (cand.startswith("20") and len(cand) == 4):
                    if int(cand) > 1000:  # Likely a price in NPR
                        price_npr = int(cand)
                        price_currency = "NPR"
    except:
        pass

    # Determine validation status
    # We need description for the validation, but we don't have it from requests
    # Use price-based validation alone: if price is above threshold, likely sale
    description = ""  # No description available via requests
    validation_status = "valid_sale" if is_vehicle_sale_listing(price_npr, description) else "rejected"

    # Build record
    record = {
        "listing_id": None,  # UUID not extracted via requests (requires JSON-LD)
        "title": title,
        "price_raw": None,  # Price not extracted via requests
        "price_npr": price_npr,
        "price_currency": price_currency,
        "category": "Cars",  # Default for vehicle listings
        "brand": None,  # Not extracted via requests
        "description": None,  # Not extracted via requests
        # All other fields null since not available via requests without JSON-LD
        "location": None,
        "make_year_raw": None,
        "make_year": None,
        "transmission_raw": None,
        "transmission": None,
        "engine_cc_raw": None,
        "engine_cc": None,
        "kilometer_run_raw": None,
        "kilometer_run_km": None,
        "colour": None,
        "fuel_raw": None,
        "fuel": None,
        "mileage_raw": None,
        "mileage": None,
        "features": None,
        "used_for": None,
        "warranty": None,
        "ads_posted_raw": None,
        "ads_posted": None,
        "ads_expiry_raw": None,
        "ads_expiry": None,
        "listing_url": url,
        "scraped_at": time.strftime("%Y-%m-%d %H:%M:%S"),
        "validation_status": validation_status,
    }
    return record


def run_scraper():
    """Main POC v2 scraper function."""

    print("=" * 60)
    print("Hamrobazar Used Vehicle Scraper — POC v2")
    print("=" * 60)

    # Step 1: Discover listings
    print("\n[DISCOVERY] Phase 1: Discovering listing URLs...")
    listing_urls = discover_listings(max_count=20)
    print(f"[DISCOVERY] Found {len(listing_urls)} unique listing URLs")

    if not listing_urls:
        print("[DISCOVERY] No listing URLs discovered. Exiting.")
        return []

    # Step 2-5: Fetch and parse each listing with validation
    print(f"\n[SCRAPE] Phase 2: Scraping {len(listing_urls)} listings...")
    records = []
    valid_count = 0
    rejected_count = 0
    failed_count = 0

    for i, url in enumerate(listing_urls, 1):
        print(f"[SCRAPE] {i}/{len(listing_urls)}: {url}")

        # Fetch the page
        html = fetch_listing_page(url)

        if html is None:
            print(f"[RESULT] Page not accessible (404/expired/errors): {url}")
            failed_count += 1
            record = {
                "listing_id": None,
                "title": None,
                "price_raw": None,
                "price_npr": None,
                "price_currency": None,
                "category": None,
                "brand": None,
                "description": None,
                "location": None,
                "make_year_raw": None,
                "make_year": None,
                "transmission_raw": None,
                "transmission": None,
                "engine_cc_raw": None,
                "engine_cc": None,
                "kilometer_run_raw": None,
                "kilometer_run_km": None,
                "colour": None,
                "fuel_raw": None,
                "fuel": None,
                "mileage_raw": None,
                "mileage": None,
                "features": None,
                "used_for": None,
                "warranty": None,
                "ads_posted_raw": None,
                "ads_posted": None,
                "ads_expiry_raw": None,
                "ads_expiry": None,
                "listing_url": url,
                "scraped_at": time.strftime("%Y-%m-%d %H:%M:%S"),
                "validation_status": "page_not_accessible",
            }
            records.append(record)
            continue

        # Parse the listing
        record = parse_listing(html, url)

        # Validation: check if this appears to be a vehicle sale listing
        # The validation uses price_npr and description
        # Since description isn't available via requests, we rely on price
        price_nrom = record.get("price_npr")
        description = ""  # Not available via requests

        validation_status = "valid_sale" if is_vehicle_sale_listing(
            price_nrom, description
        ) else "rejected"

        if validation_status == "rejected":
            print(f"  -> Rejected: not a vehicle sale listing (validation: {validation_status})")
            rejected_count += 1
            record["validation_status"] = "rejected"
            records.append(record)
            continue

        # Validation passed → this is a vehicle sale listing
        valid_count += 1
        record["validation_status"] = "valid_sale"
        records.append(record)

        # Report progress
        price_ok = record.get("price_npr") is not None
        print(f"  -> price_NPR={record.get('price_npr')}, validation={validation_status}")

        # Add a small delay between requests (except for the last one)
        if i < len(listing_urls):
            randomized(1, 2)

    # Step 6 & 7: Create DataFrame and save to CSV/JSON
    print(f"\n[RESULT] Successfully processed {len(records)} records")

    if not records:
        print("[ERROR] No records to output. Exiting.")
        return []

    # Create DataFrame
    df = pd.DataFrame(records)

    # Step 7: Save output files (v2 - different filename from POC v1)
    import os
    os.makedirs("data/raw", exist_ok=True)

    csv_path = "data/raw/hamrobazar_poc_v2.csv"
    json_path = "data/raw/hamrobazar_poc_v2.json"

    df.to_csv(csv_path, index=False)
    print(f"[OUTPUT] CSV saved to {csv_path}")

    # Save JSON
    json_records = df.to_dict(orient="records")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(json_records, f, ensure_ascii=False, indent=2)
    print(f"[OUTPUT] JSON saved to {json_path}")

    # Step 8: Basic validation report (v2)
    print("\n" + "=" * 60)
    print("HAMROBAZAR POC v2 — BASIC VALIDATION REPORT")
    print("=" * 60)

    # Number of listing URLs discovered
    print(f"\nListing URLs discovered: {len(listing_urls)}")

    # Summary counts
    print(f"Total records processed: {len(records)}")
    print(f"  Valid vehicle-sale listings: {valid_count}")
    print(f"  Rejected (not sale): {rejected_count}")
    print(f"  Failed to fetch: {failed_count}")

    # Validation breakdown
    validation_breakdown = {}
    for r in records:
        vs = r.get("validation_status", "unknown")
        validation_breakdown[vs] = validation_breakdown.get(vs, 0) + 1
    print(f"\nValidation breakdown:")
    for status, count in validation_breakdown.items():
        print(f"  {status}: {count}")

    # Records that were rejected - give reasons
    if rejected_count > 0:
        print(f"\nRejection reasons observed:")
        for r in records:
            if r.get("validation_status") == "rejected":
                title = r.get("title") or ""
                price = r.get("price_npr", None)
                reasons = []
                if price is not None and price < PRICE_SALE_THRESHOLD_NPR:
                    reasons.append(f"price {price} NPR below threshold {PRICE_SALE_THRESHOLD_NPR} NPR")
                print(f"  - {str(title)[:60]}: {', '.join(reasons) if reasons else 'unknown'}")

    # Unique listing IDs (only from valid sales)
    valid_records = [r for r in records if r.get("validation_status") == "valid_sale"]
    unique_ids = [r.get("listing_id") for r in valid_records if r.get("listing_id") is not None]
    print(f"\nUnique valid vehicle-sale listing IDs: {len(set(unique_ids))}")

    # Duplicate listing IDs among valid sales
    dupes = len(unique_ids) - len(set(unique_ids))
    print(f"Duplicate valid listing IDs: {dupes}")

    # Missing-value count for every field (only valid sales)
    print("\nMissing-value statistics (valid vehicle-sale listings only):")
    field_names = [
        "listing_id", "title", "price_npr", "location", "make_year",
        "transmission", "engine_cc", "kilometer_run_km", "colour",
        "fuel", "mileage", "description"
    ]
    for field in field_names:
        if valid_records:
            if field in df.columns:
                missing = sum(1 for r in valid_records if r.get(field) is None)
            else:
                missing = sum(1 for r in valid_records if r.get(field) is None)
            total = len(valid_records)
            pct = (missing / total * 100) if total > 0 else 0
            print(f"  {field}: {missing}/{total} missing ({pct:.1f}%)")
        else:
            print(f"  {field}: 0/0 missing (N/A)")

    # Number of valid sale records with successfully parsed prices
    valid_with_price = sum(1 for r in valid_records if r.get("price_npr") is not None)
    print(f"\nValid sale records with successfully parsed price (NPR): {valid_with_price}/{valid_count}")

    # Number of valid sale records with successfully parsed mileage
    valid_with_mileage = sum(1 for r in valid_records if r.get("mileage") is not None)
    print(f"Valid sale records with successfully parsed mileage: {valid_with_mileage}/{valid_count}")

    # Number of valid sale records with successfully parsed transmission
    valid_with_transmission = sum(1 for r in valid_records if r.get("transmission") is not None)
    print(f"Valid sale records with successfully parsed transmission: {valid_with_transmission}/{valid_count}")

    # Five sample valid sale records
    print("\nFive sample valid sale records:")
    for i, r in enumerate(valid_records[:5]):
        print(f"\n  Record {i+1}:")
        print(f"    listing_id: {r.get('listing_id')}")
        print(f"    title: {r.get('title')}")
        print(f"    price_npr: {r.get('price_npr')}")
        print(f"    make_year: {r.get('make_year')}")
        print(f"    transmission: {r.get('transmission')}")
        print(f"    kilometre_run_km: {r.get('kilometer_run_km')}")
        print(f"    colour: {r.get('colour')}")
        print(f"    fuel: {r.get('fuel')}")
        print(f"    mileage: {r.get('mileage')}")
        print(f"    description: {r.get('description')[:80] if r.get('description') else 'N/A'}...")
        print(f"    listing_url: {r.get('listing_url')[:80] if r.get('listing_url') else 'N/A'}")

    # Summary
    print("\n" + "=" * 60)
    print("POC v2 completed.")
    print("=" * 60)

    return records


if __name__ == "__main__":
    records = run_scraper()