from database import Base, engine
from models import Quiz

print("Creating tables...")
Base.metadata.create_all(bind=engine)
print("Database initialized successfully!")
