from flask import Flask, render_template, request, redirect
from models import db, Feedback

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///feedback.db'
db.init_app(app)

with app.app_context():
    db.create_all()   # creates feedback.db + table automatically

@app.route('/')
def form():
    return render_template('student_form.html')

@app.route('/submit', methods=['POST'])
def submit():
    entry = Feedback(
        name=request.form['name'],
        department=request.form['department'],
        message=request.form['message'],
        priority=request.form['priority']
    )
    db.session.add(entry)
    db.session.commit()
    return redirect('/')

@app.route('/admin')
def admin():
    dept = request.args.get('dept')
    priority = request.args.get('priority')
    query = Feedback.query
    if dept:
        query = query.filter_by(department=dept)
    if priority:
        query = query.filter_by(priority=priority)
    entries = query.order_by(Feedback.submitted_at.desc()).all()
    return render_template('admin_dashboard.html', entries=entries)

if __name__ == '__main__':
    app.run(debug=True)