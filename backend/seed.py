import sys
import os

# Fix the path to import app modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__)))

from app.db.session import SessionLocal, engine, Base
from app.models.user import User, UserRole
from app.models.customer import Customer
from app.models.program import Program
from app.models.trip import Trip
from app.models.reservation import Reservation, ReservationStatus
from app.models.faq import FAQ
from app.models.hotel import Hotel
from app.models.offer import Offer
from app.models.language import Language
from app.core.security import get_password_hash
from datetime import datetime, timedelta
from faker import Faker
from faker.providers import BaseProvider
import random

fake = Faker(['en_US', 'ar_SA', 'fr_FR', 'es_ES', 'de_DE'])


class TravelProvider(BaseProvider):
    destinations = [
        "Paris, France", "Tokyo, Japan", "New York, USA", "Dubai, UAE",
        "Rome, Italy", "Barcelona, Spain", "London, UK", "Istanbul, Turkey",
        "Bangkok, Thailand", "Singapore", "Sydney, Australia", "Cairo, Egypt",
        "Rio de Janeiro, Brazil", "Cape Town, South Africa", "Santorini, Greece",
        "Bali, Indonesia", "Maldives", "Swiss Alps, Switzerland",
        "Prague, Czech Republic", "Amsterdam, Netherlands"
    ]

    program_types = ["Honeymoon", "Family", "Adventure", "Cultural", "Relaxation", "Budget", "Luxury"]

    hotel_amenities = [
        "Free WiFi", "Swimming Pool", "Gym", "Spa", "Restaurant", "Bar",
        "Room Service", "Air Conditioning", "Parking", "Beach Access"
    ]

    def destination(self):
        return self.random_element(self.destinations)

    def program_type(self):
        return self.random_element(self.program_types)

    def hotel_amenity_list(self):
        return random.sample(self.hotel_amenities, k=random.randint(3, 7))


fake.add_provider(TravelProvider)


def init_db():
    Base.metadata.create_all(bind=engine)


def seed_data():
    db = SessionLocal()
    try:
        print("🌱 Starting data seeding...")

        # 1. Create Admin User
        admin = User(
            username="admin",
            email="admin@travel.com",
            hashed_password=get_password_hash("admin123"),
            full_name="System Admin",
            role=UserRole.ADMIN
        )
        db.add(admin)

        # 2. Create Languages
        languages_data = [
            ("en", "English"), ("ar", "Arabic"), ("fr", "French"),
            ("es", "Spanish"), ("de", "German")
        ]
        for code, name in languages_data:
            lang = Language(code=code, name=name)
            db.add(lang)

        # 3. Create 50 Hotels
        print("🏨 Creating 50 hotels...")
        hotels = []
        for _ in range(50):
            hotel = Hotel(
                name=fake.company() + " Hotel",
                location=fake.destination(),
                description=fake.paragraph(nb_sentences=3),
                stars=random.randint(3, 5),
                price_per_night=random.uniform(50, 500),
                amenities=fake.hotel_amenity_list(),
                images=[f"https://picsum.photos/400/300?random={i}" for i in range(3)],
                is_active=True
            )
            db.add(hotel)
            hotels.append(hotel)

        # 4. Create 100 Travel Programs
        print("✈️ Creating 100 travel programs...")
        programs = []
        for _ in range(100):
            program = Program(
                title=fake.sentence(nb_words=4),
                description=fake.paragraph(nb_sentences=5),
                destination=fake.destination(),
                duration_days=random.randint(3, 14),
                price=random.uniform(300, 5000),
                price_currency="USD",
                type=fake.program_type(),
                max_people=random.randint(2, 50),
                includes=[
                    "Round-trip flights",
                    "Hotel accommodation",
                    "Daily breakfast",
                    "Guided tours"
                ],
                excludes=[
                    "Personal expenses",
                    "Travel insurance",
                    "Optional activities"
                ],
                images=[f"https://picsum.photos/800/600?random={i}" for i in range(4)],
                is_active=True
            )
            db.add(program)
            programs.append(program)

        db.flush()  # Get IDs

        # 5. Create Trips for Programs
        print("📅 Creating trips...")
        trips = []
        for program in programs[:50]:
            for _ in range(2):
                trip = Trip(
                    program_id=program.id,
                    departure_date=datetime.utcnow() + timedelta(days=random.randint(7, 180)),
                    return_date=datetime.utcnow() + timedelta(days=random.randint(10, 190)),
                    available_seats=random.randint(5, program.max_people),
                    status="scheduled"
                )
                db.add(trip)
                trips.append(trip)

        db.flush()

        # 6. Create 100 Customers
        print("👥 Creating 100 customers...")
        customers = []
        for _ in range(100):
            customer = Customer(
                name=fake.name(),
                email=fake.unique.email(),
                phone=fake.phone_number(),
                whatsapp_id=str(fake.random_number(digits=10)) if random.choice([True, False]) else None,
                instagram_id=fake.user_name() if random.choice([True, False]) else None,
                preferred_language=random.choice(["en", "ar", "fr", "es", "de"]),
                preferences={
                    "favorite_destination": fake.destination(),
                    "travel_style": fake.program_type(),
                    "budget_range": f"${random.randint(500, 3000)}"
                }
            )
            db.add(customer)
            customers.append(customer)

        db.flush()

        # 7. Create 100 Reservations
        print("📝 Creating 100 reservations...")
        for _ in range(100):
            program = random.choice(programs)
            customer = random.choice(customers)
            status = random.choice(list(ReservationStatus))
            num_people = random.randint(1, 6)
            reservation = Reservation(
                customer_id=customer.id,
                program_id=program.id,
                trip_id=random.choice(trips).id if trips else None,
                status=status,
                number_of_people=num_people,
                total_price=program.price * num_people,
                special_requests={"dietary": fake.word() if random.choice([True, False]) else None}
            )
            db.add(reservation)

        # 8. Create 200 FAQs
        print("❓ Creating 200 FAQs...")
        faq_categories = ["Booking", "Flights", "Hotels", "Payment", "Cancellation", "General"]
        faq_questions = [
            "How do I book a trip?",
            "What is included in the price?",
            "Can I cancel my reservation?",
            "Do you offer group discounts?",
            "What payment methods do you accept?",
            "Are flights included?",
            "Can I modify my booking?",
            "Is travel insurance required?",
            "What is your refund policy?",
            "Do you offer visa assistance?"
        ]
        for i in range(200):
            lang = random.choice(["en", "ar", "fr"])
            faq = FAQ(
                question=fake.random_element(faq_questions) + f" ({i+1})",
                answer=fake.paragraph(nb_sentences=4),
                language=lang,
                category=fake.random_element(faq_categories)
            )
            db.add(faq)

        # 9. Create 30 Offers
        print("🎉 Creating 30 special offers...")
        for _ in range(30):
            offer = Offer(
                title=fake.sentence(nb_words=5),
                description=fake.paragraph(nb_sentences=3),
                discount_percentage=random.randint(10, 40),
                start_date=datetime.utcnow(),
                end_date=datetime.utcnow() + timedelta(days=random.randint(30, 120)),
                applicable_programs=random.sample([p.id for p in programs], k=min(5, len(programs))),
                is_active=True
            )
            db.add(offer)

        db.commit()
        print("\n✅ Data seeding completed successfully!")
        print(f"Created:")
        print(f"- 1 Admin user")
        print(f"- 5 Languages")
        print(f"- 50 Hotels")
        print(f"- 100 Travel Programs")
        print(f"- {len(trips)} Trips")
        print(f"- 100 Customers")
        print(f"- 100 Reservations")
        print(f"- 200 FAQs")
        print(f"- 30 Special Offers")

    except Exception as e:
        print(f"❌ Error seeding data: {e}")
        db.rollback()
        import traceback
        traceback.print_exc()
    finally:
        db.close()


if __name__ == "__main__":
    init_db()
    seed_data()
