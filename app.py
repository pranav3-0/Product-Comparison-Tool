from flask import Flask, render_template, request
from scrapers.amazon_flipkart_scraper import scrape_products

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')
@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')
@app.route('/compare', methods=['POST'])
# Flask view
@app.route('/compare')
def compare():
    query = 'laptop'  # or get from request.args
    results = scrape_products(query)
    return render_template('compare.html', amazon_data=results['amazon'], flipkart_data=results['flipkart'])



if __name__ == '__main__':
    app.run(debug=True)
