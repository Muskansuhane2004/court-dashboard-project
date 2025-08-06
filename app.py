from flask import Flask, render_template, request
import subprocess

app = Flask(__name__)

@app.route('/')
def form():
    return render_template('form.html')

@app.route('/submit', methods=['POST'])
def submit():
    case_type = request.form['case_type']
    case_number = request.form['case_number']
    filing_year = request.form['filing_year']
    
    # scraper.py ko run karo with input
    subprocess.run(['python', 'scraper.py', case_type, case_number, filing_year])
    
    return '✅ Scraper chal gaya! Screenshot court_result.png me saved hai.'

if __name__ == '__main__':
    app.run(debug=True)
