from django.core.management.base import BaseCommand
from services.models import Category, SubCategory, ServiceProvider, EmergencyContact


class Command(BaseCommand):
    help = 'Load all initial data for Sahiwal Connect'

    def handle(self, *args, **kwargs):
        self.stdout.write('🔄 Loading data...')
        self.load_emergency()
        self.load_categories()
        self.load_subcategories()
        self.load_providers()
        self.stdout.write(self.style.SUCCESS('✅ All data loaded successfully!'))

    # ─────────────────────────────────────────
    def load_emergency(self):
        data = [
            {'name': 'Police',         'number': '15',  'order': 1, 'description': 'Crime ya security threat pe call karo'},
            {'name': 'Rescue 1122',    'number': '1122','order': 2, 'description': 'Accident, injury, medical emergency'},
            {'name': 'Fire Brigade',   'number': '16',  'order': 3, 'description': 'Aag lagne pe foran call karo'},
            {'name': 'Edhi Ambulance', 'number': '115', 'order': 4, 'description': 'Free ambulance service'},
            {'name': 'Bomb Disposal',  'number': '1122','order': 5, 'description': 'Suspicious object mile toh call karo'},
        ]
        for d in data:
            EmergencyContact.objects.get_or_create(name=d['name'], defaults=d)
        self.stdout.write('  ✅ Emergency contacts loaded')

    # ─────────────────────────────────────────
    def load_categories(self):
        data = [
            {'name': 'Medical',           'icon': 'fa-stethoscope',          'order': 1},
            {'name': 'Home Repair',        'icon': 'fa-wrench',               'order': 2},
            {'name': 'Vehicle Services',   'icon': 'fa-car',                  'order': 3},
            {'name': 'Legal Services',     'icon': 'fa-scale-balanced',       'order': 4},
            {'name': 'Education',          'icon': 'fa-book',                 'order': 5},
            {'name': 'Cleaning Services',  'icon': 'fa-broom',               'order': 6},
            {'name': 'Beauty & Wellness',  'icon': 'fa-scissors',             'order': 7},
            {'name': 'Govt & Utility',     'icon': 'fa-building-columns',     'order': 8},
            {'name': 'Emergency',          'icon': 'fa-triangle-exclamation', 'order': 9},
            {'name': 'Food & Catering',    'icon': 'fa-utensils',             'order': 10},
        ]
        for d in data:
            Category.objects.get_or_create(name=d['name'], defaults=d)
        self.stdout.write('  ✅ Categories loaded')

    # ─────────────────────────────────────────
    def load_subcategories(self):
        data = {
            'Medical': [
                'General Physician', 'Cardiologist', 'Gynecologist',
                'Pediatrician', 'Dentist', 'Eye Specialist',
                'Orthopedic Surgeon', 'Neurologist', 'Dermatologist',
                'Psychiatrist', 'ENT Specialist', 'Physiotherapist',
            ],
            'Home Repair': [
                'Plumber', 'Electrician', 'Carpenter', 'Painter',
                'AC Repair', 'Solar Panel Installation', 'Welder',
                'False Ceiling Work',
            ],
            'Vehicle Services': [
                'Car Mechanic', 'Motorcycle Mechanic', 'Tyre Shop',
                'Car Wash', 'Driving School',
            ],
            'Legal Services': ['Lawyer', 'Notary', 'Property Dealer'],
            'Education': [
                'Home Tutor', 'Computer Training',
                'Driving License Classes', 'Quran Teacher',
            ],
            'Cleaning Services': [
                'House Cleaning', 'Water Tank Cleaning',
                'Sofa & Carpet Cleaning', 'Pest Control',
            ],
            'Beauty & Wellness': ['Barber Shop', 'Beauty Parlour', 'Gym & Fitness'],
            'Govt & Utility': [
                'NADRA Office', 'WAPDA / MEPCO', 'WASA Water Complaint',
                'Post Office', 'Passport Office',
            ],
            'Emergency': [
                'Police', 'Rescue 1122', 'Fire Brigade',
                'Edhi Ambulance', 'Bomb Disposal',
            ],
            'Food & Catering': [
                'Catering Services', 'Bakers & Cake Shops', 'Water Supplier',
            ],
        }
        for cat_name, subs in data.items():
            try:
                cat = Category.objects.get(name=cat_name)
                for sub in subs:
                    SubCategory.objects.get_or_create(name=sub, category=cat)
            except Category.DoesNotExist:
                self.stdout.write(f'  ⚠️ Category not found: {cat_name}')
        self.stdout.write('  ✅ Subcategories loaded')

    # ─────────────────────────────────────────
    def load_providers(self):
        providers = [
            {
                'name': 'Dr. Ahmed Raza',
                'subcategory': 'General Physician',
                'phone': '0300-1234567',
                'whatsapp': '0300-1234567',
                'address': 'Near Ghalla Mandi, Sahiwal',
                'area': 'Sahiwal City',
                'description': '15 saal ka experience, OPD daily available',
                'available_from': '09:00',
                'available_to': '17:00',
                'off_day': 'Sunday',
                'experience_years': 15,
                'is_verified': True,
            },
            {
                'name': 'Dr. Sara Khan',
                'subcategory': 'Gynecologist',
                'phone': '0301-9876543',
                'whatsapp': '0301-9876543',
                'address': 'Circular Road, Sahiwal',
                'area': 'Sahiwal City',
                'description': 'Lady doctor, maternity & women health specialist',
                'available_from': '10:00',
                'available_to': '14:00',
                'off_day': 'Friday',
                'experience_years': 10,
                'is_verified': True,
            },
            {
                'name': 'Dr. Bilal Dentist',
                'subcategory': 'Dentist',
                'phone': '0312-3344556',
                'whatsapp': '0312-3344556',
                'address': 'Kutchery Road, Sahiwal',
                'area': 'Sahiwal City',
                'description': 'Teeth checkup, filling, extraction specialist',
                'available_from': '11:00',
                'available_to': '18:00',
                'off_day': 'Sunday',
                'experience_years': 8,
                'is_verified': True,
            },
            {
                'name': 'Ustad Ramzan',
                'subcategory': 'Plumber',
                'phone': '0333-4567890',
                'whatsapp': '0333-4567890',
                'address': 'Mohallah Islamabad, Sahiwal',
                'area': 'Sahiwal City',
                'description': 'Pipe fitting, leakage, bathroom fitting ka expert',
                'available_from': '08:00',
                'available_to': '18:00',
                'off_day': 'Sunday',
                'experience_years': 12,
                'is_verified': True,
            },
            {
                'name': 'Malik Aslam Electrician',
                'subcategory': 'Electrician',
                'phone': '0345-1122334',
                'whatsapp': '0345-1122334',
                'address': 'Allah Wali Chowk, Sahiwal',
                'area': 'Sahiwal City',
                'description': 'Wiring, meter, inverter, solar installation',
                'available_from': '08:00',
                'available_to': '20:00',
                'off_day': '',
                'experience_years': 8,
                'is_verified': True,
            },
            {
                'name': 'Ahmad Carpenter',
                'subcategory': 'Carpenter',
                'phone': '0321-6677889',
                'whatsapp': '0321-6677889',
                'address': 'Farid Town, Sahiwal',
                'area': 'Sahiwal City',
                'description': 'Furniture, doors, almari banane ka kaam',
                'available_from': '09:00',
                'available_to': '17:00',
                'off_day': 'Friday',
                'experience_years': 15,
                'is_verified': True,
            },
            {
                'name': 'Raja Motors',
                'subcategory': 'Car Mechanic',
                'phone': '0322-5544332',
                'whatsapp': '0322-5544332',
                'address': 'GT Road, Sahiwal',
                'area': 'Sahiwal City',
                'description': 'Car engine, gearbox, AC repair, all models',
                'available_from': '09:00',
                'available_to': '19:00',
                'off_day': 'Sunday',
                'experience_years': 20,
                'is_verified': True,
            },
            {
                'name': 'Advocate Tariq Mehmood',
                'subcategory': 'Lawyer',
                'phone': '0311-7788990',
                'whatsapp': '0311-7788990',
                'address': 'Court Road, Sahiwal',
                'area': 'Sahiwal City',
                'description': 'Civil, criminal, property cases ka tajurba',
                'available_from': '10:00',
                'available_to': '16:00',
                'off_day': 'Sunday',
                'experience_years': 18,
                'is_verified': True,
            },
            {
                'name': 'Bright Future Academy',
                'subcategory': 'Home Tutor',
                'phone': '0301-4433221',
                'whatsapp': '0301-4433221',
                'address': 'Model Town, Sahiwal',
                'area': 'Sahiwal City',
                'description': 'Matric, FSc, O levels ka ghar pe tuition',
                'available_from': '14:00',
                'available_to': '20:00',
                'off_day': 'Sunday',
                'experience_years': 6,
                'is_verified': True,
            },
            {
                'name': 'Clean Home Services',
                'subcategory': 'House Cleaning',
                'phone': '0300-9988776',
                'whatsapp': '0300-9988776',
                'address': 'Quaid-e-Azam Colony, Sahiwal',
                'area': 'Sahiwal City',
                'description': 'Ghar ki safai, deep cleaning, move-in/out cleaning',
                'available_from': '08:00',
                'available_to': '17:00',
                'off_day': 'Friday',
                'experience_years': 5,
                'is_verified': True,
            },
            {
                'name': 'Hassan Hair Salon',
                'subcategory': 'Barber Shop',
                'phone': '0333-6655443',
                'whatsapp': '0333-6655443',
                'address': 'Nishat Chowk, Sahiwal',
                'area': 'Sahiwal City',
                'description': 'Haircut, shave, facial, kids haircut',
                'available_from': '09:00',
                'available_to': '21:00',
                'off_day': 'Monday',
                'experience_years': 7,
                'is_verified': True,
            },
            {
                'name': 'Al-Noor Catering',
                'subcategory': 'Catering Services',
                'phone': '0322-1100998',
                'whatsapp': '0322-1100998',
                'address': 'Farid Town, Sahiwal',
                'area': 'Sahiwal City',
                'description': 'Shaadi, birthday, events ke liye catering',
                'available_from': '08:00',
                'available_to': '22:00',
                'off_day': '',
                'experience_years': 10,
                'is_verified': True,
            },
        ]

        for p in providers:
            try:
                sub = SubCategory.objects.get(name=p['subcategory'])
                ServiceProvider.objects.get_or_create(
                    name=p['name'],
                    defaults={
                        'subcategory': sub,
                        'phone': p['phone'],
                        'whatsapp': p['whatsapp'],
                        'address': p['address'],
                        'area': p['area'],
                        'description': p['description'],
                        'available_from': p['available_from'],
                        'available_to': p['available_to'],
                        'off_day': p['off_day'],
                        'experience_years': p['experience_years'],
                        'is_verified': p['is_verified'],
                        'availability': 'available',
                        'is_active': True,
                    }
                )
            except SubCategory.DoesNotExist:
                self.stdout.write(f'  ⚠️ SubCategory not found: {p["subcategory"]}')

        self.stdout.write('  ✅ Service providers loaded')