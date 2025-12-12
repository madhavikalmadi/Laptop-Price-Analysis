# Captsone/test_static.py
from flask import Flask, render_template_string, url_for

app = Flask(__name__)

@app.route('/test_image')
def test_image():
    # This filename *must* exist in Captsone/static/plots/
    # Use a very simple, well-known image like 'top_10_feature_importances.png'
    # Double-check its exact name and case.
    image_to_test = "top_10_feature_importances.png" 
    try:
        image_url = url_for('static', filename='plots/' + image_to_test)
    except Exception as e:
        image_url = f"Error generating URL: {e}"

    html_content = f'''
        <!DOCTYPE html>
        <html>
        <head>
            <title>Static File Test</title>
        </head>
        <body>
            <h1>Test Static Image Loading</h1>
            <p>Attempting to load: <code>{image_to_test}</code></p>
            <p>Generated URL: <code>{image_url}</code></p>
            <img src="{image_url}" alt="Test Image Load">
            <p>If you see a broken image icon above, check your console (F12) for errors.</p>
        </body>
        </html>
    '''
    return render_template_string(html_content)

if __name__ == '__main__':
    app.run(debug=True)