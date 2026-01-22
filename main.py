"""
Скрипт для заполнения базы данных AirBnB реальными данными
Запуск: python manage.py shell < populate_db.py
"""

import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mysite.settings')
django.setup()

from airbnb_app.models import (
    UserProfile, City, Rules, Guest, Property,
    PropertyImage, Booking, Review, Amenity
)
from django.contrib.auth.hashers import make_password
from datetime import date, timedelta
import random

# Очистка базы данных
print("🗑  Очистка базы данных...")
Review.objects.all().delete()
Booking.objects.all().delete()
PropertyImage.objects.all().delete()
Property.objects.all().delete()
Amenity.objects.all().delete()
Guest.objects.all().delete()
Rules.objects.all().delete()
City.objects.all().delete()
UserProfile.objects.all().delete()

print("✅ База данных очищена!\n")

# ========== ГОРОДА ==========
print("🏙  Создание городов...")
cities_data = [
    {'city_name_ru': 'Алматы', 'city_name_en': 'Almaty'},
    {'city_name_ru': 'Астана', 'city_name_en': 'Astana'},
    {'city_name_ru': 'Шымкент', 'city_name_en': 'Shymkent'},
    {'city_name_ru': 'Караганда', 'city_name_en': 'Karaganda'},
    {'city_name_ru': 'Актобе', 'city_name_en': 'Aktobe'},
    {'city_name_ru': 'Тараз', 'city_name_en': 'Taraz'},
    {'city_name_ru': 'Павлодар', 'city_name_en': 'Pavlodar'},
    {'city_name_ru': 'Усть-Каменогорск', 'city_name_en': 'Ust-Kamenogorsk'},
]

cities = []
for city_data in cities_data:
    city = City.objects.create(
        city_name=city_data['city_name_ru'],
        city_name_ru=city_data['city_name_ru'],
        city_name_en=city_data['city_name_en']
    )
    cities.append(city)
    print(f"   ✓ {city.city_name}")

# ========== ПРАВИЛА ==========
print("\n📋 Создание правил...")
rules_data = [
    {'rules': 'no_smoking', 'rules_ru': 'Курение строго запрещено', 'rules_en': 'Smoking strictly prohibited'},
    {'rules': 'pets_allowed', 'rules_ru': 'Домашние животные приветствуются', 'rules_en': 'Pets are welcome'},
    {'rules': 'etc', 'rules_ru': 'Тишина после 23:00', 'rules_en': 'Quiet after 11 PM'},
    {'rules': 'etc', 'rules_ru': 'Максимум 2 гостя', 'rules_en': 'Maximum 2 guests'},
    {'rules': 'etc', 'rules_ru': 'Запрещены мероприятия', 'rules_en': 'No events allowed'},
    {'rules': 'no_smoking', 'rules_ru': 'Не курить на балконе', 'rules_en': 'No smoking on balcony'},
    {'rules': 'pets_allowed', 'rules_ru': 'Разрешены маленькие собаки', 'rules_en': 'Small dogs allowed'},
    {'rules': 'etc', 'rules_ru': 'Самостоятельный заезд после 14:00', 'rules_en': 'Self check-in after 2 PM'},
]

rules = []
for rule_data in rules_data:
    rule = Rules.objects.create(
        rules=rule_data['rules'],
        rules_ru=rule_data['rules_ru'],
        rules_en=rule_data['rules_en']
    )
    rules.append(rule)
    print(f"   ✓ {rule.rules_ru}")

# ========== ТИПЫ ГОСТЕЙ ==========
print("\n👥 Создание типов гостей...")
guests_data = [
    {'guest_name_ru': 'Деловые туристы', 'guest_name_en': 'Business tourists'},
    {'guest_name_ru': 'Романтические пары', 'guest_name_en': 'Romantic couples'},
    {'guest_name_ru': 'Семьи с малышами', 'guest_name_en': 'Families with babies'},
    {'guest_name_ru': 'Группы туристов', 'guest_name_en': 'Tourist groups'},
    {'guest_name_ru': 'Фрилансеры и дигитал-номады', 'guest_name_en': 'Freelancers and digital nomads'},
    {'guest_name_ru': 'Спортсмены', 'guest_name_en': 'Athletes'},
    {'guest_name_ru': 'Творческие люди', 'guest_name_en': 'Creative people'},
    {'guest_name_ru': 'Путешественники соло', 'guest_name_en': 'Solo travelers'},
]

guests = []
for guest_data in guests_data:
    guest = Guest.objects.create(
        guest_name=guest_data['guest_name_ru'],
        guest_name_ru=guest_data['guest_name_ru'],
        guest_name_en=guest_data['guest_name_en']
    )
    guests.append(guest)
    print(f"   ✓ {guest.guest_name}")






# ========== ПОЛЬЗОВАТЕЛИ ==========
print("\n👤 Создание пользователей...")
users_data = [
    {
        'username': 'superadmin', 'email': 'super@airbnb.kz',
        'first_name': 'Сергей', 'last_name': 'Админов',
        'role': 'admin', 'phone_number': '+77012345678'
    },
    {
        'username': 'daniyar_host', 'email': 'daniyar.k@mail.ru',
        'first_name': 'Данияр', 'last_name': 'Касымов',
        'role': 'host', 'phone_number': '+77017778899'
    },
    {
        'username': 'zhanna_host', 'email': 'zhanna.s@gmail.com',
        'first_name': 'Жанна', 'last_name': 'Сейдахметова',
        'role': 'host', 'phone_number': '+77081112233'
    },
    {
        'username': 'murat_host', 'email': 'murat.b@yandex.kz',
        'first_name': 'Мурат', 'last_name': 'Байжанов',
        'role': 'host', 'phone_number': '+77054445566'
    },
    {
        'username': 'anna_guest', 'email': 'anna.kim@gmail.com',
        'first_name': 'Анна', 'last_name': 'Ким',
        'role': 'guest', 'phone_number': '+77029998877'
    },
    {
        'username': 'dmitry_guest', 'email': 'dmitry.v@mail.ru',
        'first_name': 'Дмитрий', 'last_name': 'Волков',
        'role': 'guest', 'phone_number': '+77076665544'
    },
    {
        'username': 'asel_guest', 'email': 'asel.n@inbox.kz',
        'first_name': 'Асель', 'last_name': 'Нурланова',
        'role': 'guest', 'phone_number': '+77013332211'
    },
    {
        'username': 'viktor_guest', 'email': 'viktor.p@gmail.com',
        'first_name': 'Виктор', 'last_name': 'Петренко',
        'role': 'guest', 'phone_number': '+77089990011'
    },
]

users = []
for user_data in users_data:
    user = UserProfile.objects.create(
        username=user_data['username'],
        email=user_data['email'],
        first_name=user_data['first_name'],
        last_name=user_data['last_name'],
        role=user_data['role'],
        phone_number=user_data['phone_number'],
        password=make_password('qwerty123')
    )
    users.append(user)
    print(f"   ✓ {user.username} - {user.get_role_display()}")

hosts = [u for u in users if u.role == 'host']
guests_users = [u for u in users if u.role == 'guest']







# ========== НЕДВИЖИМОСТЬ ==========
print("\n🏠 Создание объектов недвижимости...")
properties_data = [
    {
        'title_ru': 'Пентхаус с террасой на крыше',
        'title_en': 'Penthouse with rooftop terrace',
        'description_ru': 'Шикарный пентхаус на 25 этаже с панорамным видом на горы Заилийского Алатау. Терраса 80 кв.м с джакузи. Дизайнерская мебель, умный дом.',
        'description_en': 'Luxurious penthouse on 25th floor with panoramic view of Zailiysky Alatau mountains. 80 sq.m terrace with jacuzzi. Designer furniture, smart home.',
        'price_per_night': 45000,
        'city': cities[0],
        'address_ru': 'пр. Аль-Фараби 77/7, Алматы',
        'address_en': 'Al-Farabi Ave 77/7, Almaty',
        'property_type': 'apartment',
        'max_guests': 6,
        'max_bedrooms': 3,
        'max_bathrooms': 2,
        'owner': hosts[0],
        'is_active': True
    },
    {
        'title_ru': 'Коттедж у горнолыжного курорта Шымбулак',
        'title_en': 'Cottage near Shymbulak ski resort',
        'description_ru': 'Уютный деревянный коттедж в 10 минутах от подъемников. Камин, баня, мангал. Идеально для горнолыжного отдыха. 4 спальни.',
        'description_en': 'Cozy wooden cottage 10 minutes from ski lifts. Fireplace, sauna, BBQ. Perfect for skiing vacation. 4 bedrooms.',
        'price_per_night': 35000,
        'city': cities[0],
        'address_ru': 'пос. Горная 15, Алматы',
        'address_en': 'Gornaya village 15, Almaty',
        'property_type': 'house',
        'max_guests': 10,
        'max_bedrooms': 4,
        'max_bathrooms': 3,
        'owner': hosts[1],
        'is_active': True
    },
    {
        'title_ru': 'Лофт-студия в центре столицы',
        'title_en': 'Loft studio in the capital center',
        'description_ru': 'Стильная студия в стиле лофт с высокими потолками. Рядом с Байтерек и торговыми центрами. Гараж включен. Для творческих людей.',
        'description_en': 'Stylish loft studio with high ceilings. Near Baiterek and shopping centers. Garage included. For creative people.',
        'price_per_night': 18000,
        'city': cities[1],
        'address_ru': 'ул. Кунаева 12/1, Астана',
        'address_en': 'Kunaev St 12/1, Astana',
        'property_type': 'studio',
        'max_guests': 2,
        'max_bedrooms': 1,
        'max_bathrooms': 1,
        'owner': hosts[2],
        'is_active': True
    },
    {
        'title_ru': 'Апартаменты класса люкс в ЖК "Достык"',
        'title_en': 'Luxury apartments in Dostyk residential complex',
        'description_ru': 'Трехкомнатная квартира премиум-класса. Консьерж-сервис, подземная парковка, фитнес-центр. Рядом парк Горького и ресторанный квартал.',
        'description_en': 'Three-room premium apartment. Concierge service, underground parking, fitness center. Near Gorky Park and restaurant quarter.',
        'price_per_night': 28000,
        'city': cities[0],
        'address_ru': 'ул. Достык 162, Алматы',
        'address_en': 'Dostyk St 162, Almaty',
        'property_type': 'apartment',
        'max_guests': 5,
        'max_bedrooms': 2,
        'max_bathrooms': 2,
        'owner': hosts[0],
        'is_active': True
    },
    {
        'title_ru': 'Загородная усадьба с конюшней',
        'title_en': 'Country estate with stables',
        'description_ru': 'Роскошная усадьба на 2 гектарах земли. Конюшня с 3 лошадьми, теннисный корт, открытый бассейн. Охрана 24/7. Для корпоративов и семейных торжеств.',
        'description_en': 'Luxury estate on 2 hectares of land. Stable with 3 horses, tennis court, outdoor pool. Security 24/7. For corporate events and family celebrations.',
        'price_per_night': 80000,
        'city': cities[2],
        'address_ru': 'Каскеленский район, с. Каменка',
        'address_en': 'Kaskelen district, Kamenka village',
        'property_type': 'house',
        'max_guests': 15,
        'max_bedrooms': 6,
        'max_bathrooms': 4,
        'owner': hosts[1],
        'is_active': True
    },
    {
        'title_ru': 'Минималистичная квартира для фрилансеров',

        'title_en': 'Minimalist apartment for freelancers',
        'description_ru': 'Светлая квартира с рабочим местом и быстрым интернетом 500 Мбит/с. Эргономичное кресло, два монитора. Кофейня внизу дома.',
        'description_en': 'Bright apartment with workspace and fast 500 Mbps internet. Ergonomic chair, two monitors. Coffee shop downstairs.',
        'price_per_night': 12000,
        'city': cities[1],
        'address_ru': 'мкр. Самал-2, д. 58, Астана',
        'address_en': 'Samal-2 district, building 58, Astana',
        'property_type': 'apartment',
        'max_guests': 2,
        'max_bedrooms': 1,
        'max_bathrooms': 1,
        'owner': hosts[2],
        'is_active': True
    },
    {
        'title_ru': 'Семейные апартаменты с детской комнатой',
        'title_en': 'Family apartments with children room',
        'description_ru': 'Просторная 3-комнатная квартира. Отдельная детская с игрушками, манеж, стульчик для кормления. Рядом детская площадка и школа.',
        'description_en': 'Spacious 3-room apartment. Separate children room with toys, playpen, feeding chair. Near playground and school.',
        'price_per_night': 20000,
        'city': cities[3],
        'address_ru': 'пр. Бухар-жырау 45, Караганда',
        'address_en': 'Bukhar-zhyrau Ave 45, Karaganda',
        'property_type': 'apartment',
        'max_guests': 6,
        'max_bedrooms': 3,
        'max_bathrooms': 2,
        'owner': hosts[0],
        'is_active': True
    },
    {
        'title_ru': 'Студия в новостройке бизнес-класса',
        'title_en': 'Studio in business class new building',
        'description_ru': 'Современная студия с панорамными окнами. Полностью оборудованная кухня, стиральная и посудомоечная машины. Охраняемая территория, парковка.',
        'description_en': 'Modern studio with panoramic windows. Fully equipped kitchen, washing and dishwasher. Secure area, parking.',
        'price_per_night': 15000,
        'city': cities[4],
        'address_ru': 'мкр. Батыс-2, Актобе',
        'address_en': 'Batys-2 district, Aktobe',
        'property_type': 'studio',
        'max_guests': 3,
        'max_bedrooms': 1,
        'max_bathrooms': 1,
        'owner': hosts[2],
        'is_active': True
    },
]

properties = []
for prop_data in properties_data:
    property_obj = Property.objects.create(
        title=prop_data['title_ru'],
        title_ru=prop_data['title_ru'],
        title_en=prop_data['title_en'],
        description=prop_data['description_ru'],
        description_ru=prop_data['description_ru'],
        description_en=prop_data['description_en'],
        price_per_night=prop_data['price_per_night'],
        city=prop_data['city'],
        address=prop_data['address_ru'],
        address_ru=prop_data['address_ru'],
        address_en=prop_data['address_en'],
        property_type=prop_data['property_type'],
        max_guests=prop_data['max_guests'],
        max_bedrooms=prop_data['max_bedrooms'],
        max_bathrooms=prop_data['max_bathrooms'],
        owner=prop_data['owner'],
        is_active=prop_data['is_active']
    )

    # Случайные правила
    selected_rules = random.sample(rules, random.randint(2, 4))
    property_obj.rules.add(*selected_rules)

    properties.append(property_obj)
    print(f"   ✓ {property_obj.title} - {property_obj.price_per_night} ₸/ночь")

# ========== УДОБСТВА ==========
print("\n⭐️ Создание удобств...")
amenities_data = [
    'Высокоскоростной Wi-Fi',
    'Кондиционер',
    'Центральное отопление',
    'Полностью оборудованная кухня',
    'Стиральная машина',
    'Smart TV с Netflix',
    'Подземная парковка',
    'Спортзал в доме',
]

amenities = []
for amenity_name in amenities_data:
    amenity = Amenity.objects.create(name=amenity_name)
    # Случайное распределение удобств
    selected_props = random.sample(properties, random.randint(3, 6))
    amenity.property.add(*selected_props)
    amenities.append(amenity)
    print(f"   ✓ {amenity.name}")

# ========== БРОНИРОВАНИЯ ==========
print("\n📅 Создание бронирований...")
statuses = ['pending', 'approved', 'rejected', 'cancelled']
bookings = []

for i in range(8):
    days_offset = random.randint(-30, 60)
    duration = random.randint(2, 14)

    booking = Booking.objects.create(
        property=random.choice(properties),
        quest=random.choice(guests_users),
        check_in=date.today() + timedelta(days=days_offset),
        check_out=date.today() + timedelta(days=days_offset + duration),
        status=random.choice(statuses)
    )
    bookings.append(booking)
    print(f"   ✓ {booking.property.title[:30]}... - {booking.status}")

# ========== ОТЗЫВЫ ==========
print("\n💬 Создание отзывов...")
comments_data = [
    'Невероятное место! Все превзошло ожидания. Хозяин встретил лично и помог с багажом. Квартира чище, чем на фото!',
    'Отличное соотношение цена-качество. Расположение удобное, рядом метро и магазины. Вернемся еще.',
    'Шикарный вид из окна! Мы каждое утро пили кофе на балконе и любовались горами. Романтично!',
    'Идеально для командировки. Быстрый интернет, удобное рабочее место. Спасибо за гостеприимство!',
    'Отдыхали всей семьей. Детям понравилась детская комната с игрушками. Рядом хороший парк.',
    'Очень стильная квартира! Все продумано до мелочей. Техника новая, постельное белье премиум-класса.',
    'Тихий район, но при этом все рядом. Спали как младенцы, ни разу не слышали соседей.',
    'Просторная и светлая квартира. Кухня супер оборудована, готовили каждый день. Рекомендую!',
]

reviews = []
for i, property_obj in enumerate(properties):
    review = Review.objects.create(
        property=property_obj,
        rating=random.randint(4, 5),
        guest=random.choice(guests),
        comment=comments_data[i]
    )
    reviews.append(review)
    print(f"   ✓ {review.property.title[:30]}... - {review.rating}⭐️")

# ========== ИТОГИ ==========
print("\n" + "=" * 70)
print("🎉 БАЗА ДАННЫХ УСПЕШНО ЗАПОЛНЕНА!")
print("=" * 70)
print(f"📊 Статистика:")
print(f"   • Городов: {len(cities)}")
print(f"   • Правил: {len(rules)}")
print(f"   • Типов гостей: {len(guests)}")
print(f"   • Пользователей: {len(users)} (хостов: {len(hosts)}, гостей: {len(guests_users)})")
print(f"   • Объектов недвижимости: {len(properties)}")
print(f"   • Удобств: {len(amenities)}")
print(f"   • Бронирований: {len(bookings)}")
print(f"   • Отзывов: {len(reviews)}")
print("=" * 70)
print("\n🔐 Данные для входа в админ-панель:")
print(f"   URL: http://127.0.0.1:8000/admin/")
print(f"   Username: superadmin")
print(f"   Password: qwerty123")
print("=" * 70)
print("\n✨ Приятной работы!")
