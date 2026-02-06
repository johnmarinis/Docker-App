from app import db

class Users(db.Model):
    id = db.Column(db.String, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)

    def __repr__(self):
        return '<User %r>' % self.username

if __name__ == "__main__":
    # Run this file directly to create the database tables.
    print("Creating database tables...")
    db.create_all()
    jeff = Users(id=1, username='jeff', email='jeff@amazon.com')
    satya = Users(id=2, username='satya', email='satya@microsoft.com')
    sundar = Users(id=3, username='sundar', email='sundar@google.com')
    db.session.add(jeff)
    db.session.add(satya)
    db.session.add(sundar)
    db.session.commit()
    print("Done!")