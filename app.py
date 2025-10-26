from flask import Flask, render_template, request, send_from_directory, redirect, url_for
import os
from resume_ranker import rank_resumes

app = Flask(__name__)
UPLOAD_FOLDER = "resumes"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/rank', methods=['POST'])
def rank():
    jd = request.form['jd']
    files = request.files.getlist('resumes')

    # Save uploaded resumes
    for file in files:
        filename = file.filename
        if filename == "":
            continue
        save_path = os.path.join(UPLOAD_FOLDER, filename)
        file.save(save_path)

    # Get ranking results
    result_df = rank_resumes(jd, UPLOAD_FOLDER)
    return render_template('result.html', tables=[result_df.to_html(classes='data', index=False, justify='center')], titles=result_df.columns.values)

@app.route('/clear-resumes', methods=['GET'])
def clear_resumes():
    # Utility to clear sample uploaded resumes (useful while testing)
    for f in os.listdir(UPLOAD_FOLDER):
        p = os.path.join(UPLOAD_FOLDER, f)
        if os.path.isfile(p):
            os.remove(p)
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True, port=5000)
