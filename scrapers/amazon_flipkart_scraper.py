from autoscraper import AutoScraper  # Import AutoScraper at the top
import json

def scrape_products(query):  # Use query as a parameter
    amazon_scraper = AutoScraper()  # Create an instance of AutoScraper
    flipkart_scraper = AutoScraper()  # Create an instance of AutoScraper

    # Load the predefined scrapers for Amazon and Flipkart
    with open('./scrapers/amazon.json', 'r') as file:
        amazon_data = json.load(file)  # Load data for Amazon scraper
        # You can process amazon_data further if needed

    with open('./scrapers/flipkart.json', 'r') as file:
        flipkart_data = json.load(file)  # Load data for Flipkart scraper
        # You can process flipkart_data further if needed

    # Now use the scrapers to get the results
    amazon_results = amazon_scraper.get_result_similar(f'https://www.amazon.in/s?k="laptop"')
    flipkart_results = flipkart_scraper.get_result_similar(f'https://www.flipkart.com/search?q="laptop"')

    amazon_data_list = []  # List to store Amazon product data
    flipkart_data_list = []  # List to store Flipkart product data

    # Process Amazon results
    for result in amazon_results:
        amazon_data_list.append({
            'ImageUrl': result.get('ImageUrl', 'No Image'),
            'Title': result.get('Title', 'No Title'),
            'Price': result.get('Price', 'No Price'),
            'URL': result.get('URL', 'No URL')
        })

    # Process Flipkart results
    for result in flipkart_results:
        flipkart_data_list.append({
            'ImageUrl': result.get('ImageUrl', 'No Image'),
            'Title': result.get('Title', 'No Title'),
            'Price': result.get('Price', 'No Price'),
            'URL': result.get('URL', 'No URL')
        })

    # Return results with Amazon and Flipkart data
    return {
        'amazon': amazon_data_list if amazon_data_list else None,
        'flipkart': flipkart_data_list if flipkart_data_list else None
    }

# Example usage
results = scrape_products("laptop")

# Print Amazon product data
print("Amazon Products:")
if results.get('amazon'):
    for product in results['amazon']:
        print(f"Title: {product['Title']}")
        print(f"Image: {product['ImageUrl']}")
        print(f"Price: {product['Price']}")
        print(f"URL: {product['URL']}")
else:
    print("No Amazon products found.")

# Print Flipkart product data
print("\nFlipkart Products:")
if results.get('flipkart'):
    for product in results['flipkart']:
        print(f"Title: {product['Title']}")
        print(f"Image: {product['ImageUrl']}")
        print(f"Price: {product['Price']}")
        print(f"URL: {product['URL']}")
else:
    print("No Flipkart products found.")
