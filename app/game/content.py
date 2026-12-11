ROLES = [
    {"id": "medical", "title": "Врачевание / медицина "},
    {"id": "engineering", "title": "Инженерия / техника"},
    {"id": "survival", "title": "Охота / сельское хозяйство / пропитание"},
    {"id": "social", "title": "Коммуникация / психология / лидерство"},
    {"id": "military", "title": "Оружие / охрана / защита"},
    {"id": "craft", "title": "Ремесло / строительство"},
    {"id": "scout", "title": "Разведка / наблюдение / связь"},
    {"id": "magic", "title": "Магия / религия / сверхъестественное"},
    {"id": "neutral", "title": "Нейтральная роль"},
]


GENDER_TAGS = {"male", "female", "neutral"}
AGE_TAGS = {"young", "middle", "old", "neutral"}
LABEL_TAGS = {"amoral", "demented", "fatty", "anorexia", "athlete", "physicist", "sex-obs", "non-human", "healthy", "neutral"}


PROFESSION = [
    {"id": "Surgeon", "title": "Хирург", "gender": "neutral", "roles":["medical"], "age":["middle", "old"], "label":["neutral"]},
    {"id": "Military doctor", "title": "Военный врач", "gender": "neutral", "roles":["medical", "military"], "age":["neutral"], "label":["neutral"]},
    {"id": "Ophthalmologist", "title": "Офтальмолог", "gender": "neutral", "roles": ["medical"], "age":["neutral"], "label":["neutral"]},
    {"id": "Nurse", "title": "Медсестра", "gender": "female", "roles": ["medical"], "age":["young"], "label":["neutral"]},
    {"id": "Paramedic", "title": "Фельдшер", "gender": "neutral", "roles": ["medical"], "age":["young", "middle"], "label":["neutral"]},
    {"id": "Gynecologist", "title": "Гинеколог", "gender": "neutral", "roles": ["medical"], "age":["middle", "old"], "label":["neutral"]},
    {"id": "Expert in narcology", "title": "Нарколог", "gender": "neutral", "roles": ["medical"], "age":["middle", "old"], "label":["neutral"]},
    {"id": "Nutritionist", "title": "Диетолог", "gender": "neutral", "roles": ["medical"], "age":["neutral"], "label":["neutral"]},
    {"id": "Pediatrician", "title": "Педиатр", "gender": "neutral", "roles": ["medical"], "age":["neutral"], "label":["neutral"]},
    {"id": "Urologist", "title": "Уролог", "gender": "neutral", "roles": ["medical"], "age":["middle", "old"], "label":["neutral"]},
    {"id": "Dentist", "title": "Стоматолог", "gender": "neutral", "roles": ["medical"], "age":["middle", "old"], "label":["neutral"]},
    {"id": "Pharmacist", "title": "Фармацевт", "gender": "neutral", "roles": ["medical"], "age":["middle", "old"], "label":["neutral"]},
    {"id": "Psychiatrist", "title": "Психиатр", "gender": "neutral", "roles": ["medical"], "age":["middle", "old"], "label":["neutral"]},
    {"id": "Dermatovenereologist", "title": "Дерматовенеролог", "gender": "neutral", "roles": ["medical"], "age":["middle", "old"], "label":["neutral"]},
    {"id": "Bioengineer", "title": "Биоинженер", "gender": "neutral", "roles": ["medical"], "age":["middle", "old"], "label":["neutral"]},
    {"id": "Folk Healer", "title": "Знахарь", "gender": "neutral", "roles": ["medical", "magic"], "age":["old"], "label":["neutral"]},
    {"id": "Ship's doctor", "title": "Корабельный врач", "gender": "neutral", "roles": ["medical"], "age":["neutral"], "label":["neutral"]},
    {"id": "Gastroenterologist", "title": "Гастроэнтеролог", "gender": "neutral", "roles": ["medical"], "age":["middle", "old"], "label":["neutral"]},
    {"id": "Virologist", "title": "Вирусолог", "gender": "neutral", "roles": ["medical"], "age":["middle", "old"], "label":["neutral"]},
    {"id": "Vet", "title": "Ветеринар", "gender": "neutral", "roles": ["medical", "survival"], "age":["neutral"], "label":["neutral"]},
    {"id": "Infectious disease specialist", "title": "Инфекционист", "gender": "neutral", "roles": ["medical"], "age":["middle", "old"], "label":["neutral"]},
    {"id": "Pathologist", "title": "Патологоанатом", "gender": "neutral", "roles": ["medical"], "age":["middle", "old"], "label":["neutral"]},
    {"id": "Electrical specialist", "title": "Специалист по электрике", "gender": "neutral", "roles": ["engineering"], "age":["neutral"], "label":["neutral"]},
    {"id": "Mechanical Engineer", "title": "Инженер-механик", "gender": "neutral", "roles": ["engineering"], "age":["middle", "old"], "label":["neutral"]},
    {"id": "Chemist", "title": "Химик", "gender": "neutral", "roles": ["engineering"], "age":["middle", "old"], "label":["neutral"]},
    {"id": "Theoretical physicist", "title": "Физик-теоретик", "gender": "neutral", "roles": ["engineering"], "age":["neutral"], "label":["neutral"]},
    {"id": "Radio Technician", "title": "Радиотехник", "gender": "neutral", "roles": ["engineering", "scout"], "age":["neutral"], "label":["neutral"]},
    {"id": "Shipbuilder", "title": "Кораблестроитель", "gender": "neutral", "roles": ["engineering"], "age":["middle", "old"], "label":["neutral"]},
    {"id": "Roboticist", "title": "Робототехник", "gender": "neutral", "roles": ["engineering"], "age":["middle", "old"], "label":["neutral"]},
    {"id": "Filtration and Ventilation Engineer", "title": "Инженер по фильтрации и вентиляции", "gender": "neutral", "roles": ["engineering"], "age":["middle", "old"], "label":["neutral"]},
    {"id": "Surveyor", "title": "Геодезист", "gender": "neutral", "roles": ["engineering"], "age":["middle", "old"], "label":["neutral"]},
    {"id": "Thermal Power Engineer", "title": "Теплоэнергетик", "gender": "neutral", "roles": ["engineering"], "age":["middle", "old"], "label":["neutral"]},
    {"id": "Construction Engineer", "title": "Инженер-строитель", "gender": "neutral", "roles": ["engineering", "craft"], "age":["middle", "old"], "label":["neutral"]},
    {"id": "Nuclear physicist", "title": "Физик-ядерщик", "gender": "neutral", "roles": ["engineering"], "age":["middle", "old"], "label":["neutral"]},
    {"id": "Priest", "title": "Священник", "gender": "male", "roles": ["magic"], "age":["neutral"], "label":["neutral"]},
    {"id": "Witch", "title": "Ведьма", "gender": "female", "roles": ["magic"], "age":["neutral"], "label":["neutral"]},
    {"id": "Shaman", "title": "Шаман", "gender": "male", "roles": ["magic"], "age":["neutral"], "label":["neutral"]},
    {"id": "Fortune-teller", "title": "Гадалка", "gender": "female", "roles": ["magic"], "age":["neutral"], "label":["neutral"]},
    {"id": "Hunter", "title": "Охотник", "gender": "neutral", "roles": ["scout", "survival"], "age":["neutral"], "label":["neutral"]},
    {"id": "Forester", "title": "Лесник", "gender": "neutral", "roles": ["scout"], "age":["middle", "old"], "label":["neutral"]},
    {"id": "Sniper", "title": "Снайпер", "gender": "neutral", "roles": ["scout", "military"], "age":["neutral"], "label":["neutral"]},
    {"id": "Military Intelligence Officer", "title": "Военный разведчик", "gender": "neutral", "roles": ["scout", "military"], "age":["neutral"], "label":["neutral"]},
    {"id": "Bodyguard", "title": "Телохранитель", "gender": "male", "roles": ["military"], "age":["middle"], "label":["neutral"]},
    {"id": "Serviceman", "title": "Военнослужащий", "gender": "male", "roles": ["military"], "age":["neutral"], "label":["neutral"]},
    {"id": "Emergency Ministry rescuer", "title": "Спасатель МЧС", "gender": "neutral", "roles": ["scout"], "age":["neutral"], "label":["neutral"]},
    {"id": "Drone operator", "title": "Оператор дронов", "gender": "neutral", "roles": ["scout"], "age":["neutral"], "label":["neutral"]},
    {"id": "Sailor of a fishing crew", "title": "Матрос промысловой команды", "gender": "neutral", "roles": ["scout", "survival"], "age":["neutral"], "label":["neutral"]},
    {"id": "Mountain guide", "title": "Горный гид", "gender": "neutral", "roles": ["scout"], "age":["middle"], "label":["neutral"]},
    {"id": "Rescue Diver", "title": "Спасательный дайвер", "gender": "neutral", "roles": ["scout"], "age":["middle"], "label":["neutral"]},
    {"id": "Farmer", "title": "Фермер", "gender": "neutral", "roles": ["survival"], "age":["middle", "old"], "label":["neutral"]},
    {"id": "Brewer", "title": "Пивовар", "gender": "neutral", "roles": ["survival"], "age":["middle", "old"], "label":["neutral"]},
    {"id": "Agronomist", "title": "Агроном", "gender": "neutral", "roles": ["survival"], "age":["middle", "old"], "label":["neutral"]},
    {"id": "Beekeeper", "title": "Пчеловод", "gender": "neutral", "roles": ["survival"], "age":["middle", "old"], "label":["neutral"]},
    {"id": "Theater and film actor", "title": "Актер театра и кино", "gender": "neutral", "roles": ["social"], "age":["neutral"], "label":["neutral"]},
    {"id": "Psychologist", "title": "Психолог", "gender": "neutral", "roles": ["social"], "age":["middle", "old"], "label":["neutral"]},
    {"id": "Circus acrobat", "title": "Акробат-циркач", "gender": "neutral", "roles": ["social"], "age":["neutral"], "label":["neutral"]},
    {"id": "Conflict specialist", "title": "Конфликтолог", "gender": "neutral", "roles": ["social"], "age":["middle", "old"], "label":["neutral"]},
    {"id": "Musician-guitarist", "title": "Музыкант-гитарист", "gender": "neutral", "roles": ["social"], "age":["neutral"], "label":["neutral"]},
    {"id": "Writer", "title": "Писатель", "gender": "neutral", "roles": ["social"], "age":["neutral"], "label":["neutral"]},
    {"id": "Artist", "title": "Художник", "gender": "neutral", "roles": ["social"], "age":["neutral"], "label":["neutral"]},
    {"id": "Dancer", "title": "Танцор", "gender": "neutral", "roles": ["social"], "age":["neutral"], "label":["neutral"]},
    {"id": "Singer", "title": "Певец", "gender": "neutral", "roles": ["social"], "age":["neutral"], "label":["neutral"]},
    {"id": "Mason", "title": "Каменщик", "gender": "neutral", "roles": ["craft"], "age":["middle", "old"], "label":["neutral"]},
    {"id": "Carpenter", "title": "Плотник", "gender": "neutral", "roles": ["craft"], "age":["neutral"], "label":["neutral"]},
    {"id": "Electrician", "title": "Электромонтажник", "gender": "neutral", "roles": ["craft"], "age":["middle", "old"], "label":["neutral"]},
    {"id": "Plumber", "title": "Слесарь-сантехник", "gender": "neutral", "roles": ["craft"], "age":["middle", "old"], "label":["neutral"]},
    {"id": "Architect", "title": "Архитектор", "gender": "neutral", "roles": ["craft"], "age":["middle", "old"], "label":["neutral"]},
    {"id": "Plasterer-painter", "title": "Штукатур-маляр", "gender": "neutral", "roles": ["craft"], "age":["young"], "label":["neutral"]},
    {"id": "Elevator Installer", "title": "Инженер-монтажник лифтов", "gender": "neutral", "roles": ["craft"], "age":["middle", "old"], "label":["neutral"]},
    {"id": "Blacksmith", "title": "Кузнец", "gender": "male", "roles": ["craft"], "age":["middle"], "label":["neutral"]},
    {"id": "Soapmaker", "title": "Мыловар", "gender": "neutral", "roles": ["craft"], "age":["neutral"], "label":["neutral"]},
    {"id": "Tailor", "title": "Портной", "gender": "neutral", "roles": ["craft"], "age":["neutral"], "label":["neutral"]},
    {"id": "Jeweler", "title": "Ювелир", "gender": "neutral", "roles": ["craft"], "age":["neutral"], "label":["neutral"]},
    {"id": "Civil aviation pilot", "title": "Пилот гражданской авиации", "gender": "neutral", "roles": ["neutral"], "age":["middle", "old"], "label":["neutral"]},
    {"id": "Taxi driver", "title": "Водитель такси", "gender": "neutral", "roles": ["neutral"], "roles": ["neutral"], "age":["young", "middle"], "label":["neutral"]},
    {"id": "Biology teacher", "title": "Учитель биологии", "gender": "neutral", "roles": ["neutral"], "age":["neutral"], "label":["neutral"]},
    {"id": "Navigator", "title": "Штурман", "gender": "neutral", "roles": ["neutral"], "age":["middle", "old"], "label":["neutral"]},
    {"id": "Cook", "title": "Повар", "gender": "neutral", "roles": ["neutral"], "age":["neutral"], "label":["neutral"]},
    {"id": "Programmer", "title": "Программист ПО", "gender": "neutral", "roles": ["neutral"], "age":["neutral"], "label":["neutral"]},
    {"id": "Accountant", "title": "Бухгалтер", "gender": "neutral", "roles": ["neutral"], "age":["middle", "old"], "label":["neutral"]},
    {"id": "Nanny", "title": "Няня", "gender": "female", "roles": ["neutral"], "age":["young", "middle"], "label":["neutral"]},
    {"id": "Meteorologist", "title": "Метеоролог", "gender": "neutral", "roles": ["neutral"], "age":["neutral"], "label":["neutral"]},
    {"id": "Boxing coach", "title": "Тренер по боксу", "gender": "neutral", "roles": ["neutral"], "age":["neutral"], "label":["athlete"]},
    {"id": "Industrial climber", "title": "Промышленный альпинист", "gender": "neutral", "roles": ["neutral"], "age":["young", "middle"], "label":["neutral"]},
    {"id": "Parcel pickup point owner", "title": "Владелец ПВЗ", "gender": "neutral", "roles": ["neutral"], "age":["young", "middle"], "label":["neutral"]},
    {"id": "Septic tank cleaner", "title": "Ассенизатор", "gender": "neutral", "roles": ["neutral"], "age":["middle", "old"], "label":["neutral"]},
    {"id": "Loader", "title": "Грузчик", "gender": "male", "roles": ["neutral"], "age":["young", "middle"], "label":["neutral"]},
    {"id": "Interior Designer", "title": "Дизайнер интерьера", "gender": "neutral", "roles": ["neutral"], "age":["middle"], "label":["neutral"]},
    {"id": "Military commander", "title": "Военный командир", "gender": "male", "roles": ["military"], "age":["old"], "label":["neutral"]},
    {"id": "Prostitute", "title": "Проститутка", "gender": "female", "roles": ["neutral"], "age":["young", "middle"], "label":["amoral"]},
    {"id": "Funeral service worker", "title": "Работник ритуальных услуг", "gender": "neutral", "roles": ["neutral"], "age":["middle"], "label":["neutral"]},
    {"id": "Firefighter", "title": "Пожарный", "gender": "male", "roles": ["military"], "age":["young", "middle"], "label":["neutral"]},
    {"id": "Lawyer", "title": "Юрист", "gender": "neutral", "roles": ["neutral"], "age":["middle", "old"], "label":["neutral"]},
    {"id": "Deputy", "title": "Депутат", "gender": "neutral", "roles": ["neutral"], "age":["middle", "old"], "label":["amoral"]},
    {"id": "Police officer", "title": "Полицейский", "gender": "neutral", "roles": ["military"], "age":["young", "middle"], "label":["amoral"]},
]


BIO = [
    {"id": "Male, 20 years old", "title": "Мужчина 20 лет", "gender": "male", "roles": ["neutral"], "age":["young"], "label":["neutral"]},
    {"id": "Male, 23 years old", "title": "Мужчина 23 года", "gender": "male", "roles": ["neutral"], "age":["young"], "label":["neutral"]},
    {"id": "Male, 25 years old", "title": "Мужчина 25 лет", "gender": "male", "roles": ["neutral"], "age":["middle"], "label":["neutral"]},
    {"id": "Male, 27 years old", "title": "Мужчина 27 лет", "gender": "male", "roles": ["neutral"], "age":["middle"], "label":["neutral"]},
    {"id": "Male, 28 years old", "title": "Мужчина 28 лет", "gender": "male", "roles": ["neutral"], "age":["middle"], "label":["neutral"]},
    {"id": "Male, 30 years old", "title": "Мужчина 30 лет", "gender": "male", "roles": ["neutral"], "age":["middle"], "label":["neutral"]},
    {"id": "Male, 31 years old", "title": "Мужчина 31 год", "gender": "male", "roles": ["neutral"], "age":["middle"], "label":["neutral"]},
    {"id": "Male, 34 years old", "title": "Мужчина 34 года", "gender": "male", "roles": ["neutral"], "age":["middle"], "label":["neutral"]},
    {"id": "Male, 37 years old", "title": "Мужчина 37 лет", "gender": "male", "roles": ["neutral"], "age":["middle"], "label":["neutral"]},
    {"id": "Male, 40 years old", "title": "Мужчина 40 лет", "gender": "male", "roles": ["neutral"], "age":["old"], "label":["neutral"]},
    {"id": "Male, 40 years old", "title": "Мужчина 43 года", "gender": "male", "roles": ["neutral"], "age":["old"], "label":["neutral"]},
    {"id": "Male, 47 years old", "title": "Мужчина 47 лет", "gender": "male", "roles": ["neutral"], "age":["old"], "label":["neutral"]},
    {"id": "Male, 54 years old", "title": "Мужчина 54 года", "gender": "male", "roles": ["neutral"], "age":["old"], "label":["neutral"]},
    {"id": "Male, 62 years old", "title": "Мужчина 62 года", "gender": "male", "roles": ["neutral"], "age":["old"], "label":["neutral"]},
    {"id": "Male, 73 years old", "title": "Мужчина 73 года", "gender": "male", "roles": ["neutral"], "age":["old"], "label":["neutral"]},
    {"id": "Male, 88 years old", "title": "Мужчина 88 лет", "gender": "male", "roles": ["engineering"], "age":["old"], "label":["neutral"]},
    {"id": "Male, 93 years old", "title": "Мужчина 93 года", "gender": "male", "roles": ["engineering"], "age":["old"], "label":["neutral"]},
    {"id": "Female, 20 years old", "title": "Женщина 20 лет", "gender": "female", "roles": ["neutral"], "age":["young"], "label":["neutral"]},
    {"id": "Female, 23 years old", "title": "Женщина 23 года", "gender": "female", "roles": ["neutral"], "age":["young"], "label":["neutral"]},
    {"id": "Female, 25 years old", "title": "Женщина 25 лет", "gender": "female",  "roles": ["neutral"], "age":["middle"], "label":["neutral"]},
    {"id": "Female, 27 years old", "title": "Женщина 27 лет", "gender": "female",  "roles": ["neutral"], "age":["middle"], "label":["neutral"]},
    {"id": "Female, 28 years old", "title": "Женщина 28 лет", "gender": "female",  "roles": ["neutral"], "age":["middle"], "label":["neutral"]},
    {"id": "Female, 30 years old", "title": "Женщина 30 лет", "gender": "female",  "roles": ["neutral"], "age":["middle"], "label":["neutral"]},
    {"id": "Female, 31 years old", "title": "Женщина 31 год", "gender": "female",  "roles": ["neutral"], "age":["middle"], "label":["neutral"]},
    {"id": "Female, 34 years old", "title": "Женщина 34 года", "gender": "female",  "roles": ["neutral"], "age":["middle"], "label":["neutral"]},
    {"id": "Female, 37 years old", "title": "Женщина 37 лет", "gender": "female",  "roles": ["neutral"], "age":["middle"], "label":["neutral"]},
    {"id": "Female, 40 years old", "title": "Женщина 40 лет", "gender": "female",  "roles": ["neutral"], "age":["old"], "label":["neutral"]},
    {"id": "Female, 40 years old", "title": "Женщина 43 года", "gender": "female",  "roles": ["neutral"], "age":["old"], "label":["neutral"]},
    {"id": "Female, 47 years old", "title": "Женщина 47 лет", "gender": "female",  "roles": ["neutral"], "age":["old"], "label":["neutral"]},
    {"id": "Female, 54 years old", "title": "Женщина 54 года", "gender": "female", "roles": ["neutral"], "age":["old"], "label":["neutral"]},
    {"id": "Female, 62 years old", "title": "Женщина 62 года", "gender": "female", "roles": ["neutral"], "age":["old"], "label":["neutral"]},
    {"id": "Female, 73 years old", "title": "Женщина 73 года", "gender": "female", "roles": ["neutral"], "age":["old"], "label":["neutral"]},
    {"id": "Female, 88 years old", "title": "Женщина 88 лет", "gender": "female", "roles": ["neutral"], "age":["old"], "label":["neutral"]},
    {"id": "Female, 93 years old", "title": "Женщина 93 года", "gender": "female", "roles": ["engineering"], "age":["old"], "label":["neutral"]},
]


HEALTH = [
    {"id": "Obesity class 3", "title": "Ожирение 3 степени", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Impotence", "title": "Импотенция", "gender": "male", "tags": ["neutral"]},
    {"id": "Infertility", "title": "Бесплодие", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Chronic constipation", "title": "Хронический запор", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Blindness", "title": "Слепота", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Absolutely healthy", "title": "Абсолютно здоров", "gender": "male", "tags": ["neutral"]},
    {"id": "AIDS", "title": "Спид", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Chronic diarrhea", "title": "Хроническая диарея", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Tuberculosis (active stage)", "title": "Туберкулез (активная стадия)", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Moderate bronchial asthma", "title": "Бронхиальная астма средней тяжести", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Severe depression", "title": "Тяжелая депрессия", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Parkinson's disease (early stage)", "title": "Болезнь Паркинсона (ранняя стадия)", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Alcoholism (moderate stage)", "title": "Алкоголизм (средняя степень)", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Liver cirrhosis, jaundice", "title": "Цирроз печни, желтуха", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Strabismus", "title": "Косоглазие", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Excessive hairiness", "title": "Повышенная волосатость", "gender": "male", "tags": ["neutral"]},
    {"id": "Mild depression", "title": "Легкая депрессия", "gender": "neutral", "tags": ["social"]},
    {"id": "Drug addiction (moderate severity)", "title": "Наркомания (средняя степень)", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Flatulence", "title": "Метеоризм", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Missing a leg below the knee", "title": "Нет ноги до колена", "gender": "neutral", "tags": ["military"]},
    {"id": "Deafness", "title": "Глухота", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Broken arm", "title": "Сломана рука", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Schizophrenia (remission)", "title": "Шизофрения (ремиссия)", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Schizophrenia (acute stage)", "title": "Шизофрения (острая стадия)", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Macropenis", "title": "Макропенис", "gender": "male", "tags": ["neutral"]},
    {"id": "Mild cough of unclear origin", "title": "Слабый кашель неясного генеза", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Temporary dehydration and exhaustion", "title": "Временное обезвоживание и истощение", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Nicotine dependence (severe)", "title": "Никотиновая зависимость (сильная)", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Migraine (moderate severity)", "title": "Мигрень (средняя степень)", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Anorexia", "title": "Анорексия", "gender": "female", "tags": ["neutral"]},
    {"id": "Insomnia (mild)", "title": "Бессоница (слабая степень)", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Scurvy", "title": "Цинга", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Lice", "title": "Вши", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Fever of unknown origin", "title": "Лихорадка неясного генеза", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Deaf-mute", "title": "Глухонемой", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Mild traumatic brain injury", "title": "Легкая черепно-мозговая травма", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Moderate dementia", "title": "Умеренная деменция", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Dwarfism", "title": "Карликовость", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Stage 1 hemorrhoids", "title": "Геморрой 1 стадии", "gender": "male", "tags": ["neutral"]},
    {"id": "Mild cystitis", "title": "Легкий цистит", "gender": "female", "tags": ["neutral"]},
    {"id": "Pneumonia of unknown genesis", "title": "Пневмония неясного генеза", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Sleepwalking (severe form)", "title": "Лунатизм (сильная форма)", "gender": "neutral", "tags": ["neutral"]},
]


HOBBY = [
    {"id": "Fishing", "title": "Рыбалка", "gender": "neutral", "tags": ["survival"]},
    {"id": "Mushroom foraging", "title": "Грибничество", "gender": "neutral", "tags": ["survival"]},
    {"id": "Pottery craft", "title": "Гончарное ремесло", "gender": "neutral", "tags": ["craft"]},
    {"id": "Working out at the gym", "title": "Занятия спортом в спортзале", "gender": "neutral", "tags": ["military", "scout"]},
    {"id": "Parachuting", "title": "Прыжки с парашютом", "gender": "neutral", "tags": ["military"]},
    {"id": "Trips", "title": "Путешествия", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Video blog", "title": "Видео-блог", "gender": "neutral", "tags": ["social"]},
    {"id": "Custom Tarot readings", "title": "Расклады таро на заказ", "gender": "neutral", "tags": ["magic"]},
    {"id": "Horticulture", "title": "Огородничество", "gender": "neutral", "tags": ["survival"]},
    {"id": "Radio Amateur", "title": "Радиолюбитель", "gender": "neutral", "tags": ["engineering"]},
    {"id": "Knife collecting", "title": "Коллекционирование ножей", "gender": "neutral", "tags": ["military"]},
    {"id": "Video games", "title": "Видеоигры", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Custom cake making", "title": "Изготовление тортов на заказ", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Programming calculators (none of which were successful)", "title": "Программирование калькуляторов (ни одного удавшегося)", "gender": "neutral", "tags": ["engineering"]},
    {"id": "Swimming", "title": "Плавание", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Singing", "title": "Пение", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Voyeurism", "title": "Вуайеризм", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Language learning", "title": "Изучение языков", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Tattoos", "title": "Татуировки", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Participation in trivia and logic quizzes", "title": "Участие в викторинах на эрудицию и логику", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Skis", "title": "Лыжи", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Automotive Mechanics", "title": "Автомеханика", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Watching movies and TV series", "title": "Просмотр фильмов и сериалов", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Pistol shooting", "title": "Стрельба из пистолета", "gender": "neutral", "tags": ["military", "survival"]},
    {"id": "Production of homemade alcoholic beverages", "title": "Изготовление домашних алкогольных напитков", "gender": "neutral", "tags": ["military", "survival"]},
    {"id": "Hiking", "title": "Походы", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Psychology and Esotericism", "title": "Психология и эзотерика", "gender": "neutral", "tags": ["magic"]},
    {"id": "Custom candle making", "title": "Изготовление свечей на заказ", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Folk medicine", "title": "Народная медицина", "gender": "neutral", "tags": ["neutral"]},
]


PHOBIA = [
    {"id": "Fear of bodies of water", "title": "Боязнь водоемов", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Social phobia", "title": "Социофобия", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Claustrophobia", "title": "Клаустрофобия", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Fear of rodents", "title": "Боязнь грызунов", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Fear of blood", "title": "Боязнь крови", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Fear of loneliness", "title": "Страх одиночества", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Fear of death", "title": "Страх смерти", "gender": "neutral", "tags": ["neutral"]},
    {"id": "No phobias", "title": "Нет фобий", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Fear of pregnancy", "title": "Боязнь беременности", "gender": "female", "tags": ["neutral"]},
    {"id": "Fear of fire", "title": "Боязнь огня", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Fear of public speaking", "title": "Боязнь выступлений", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Fear of the dark", "title": "Боязнь темноты", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Fear of doctors", "title": "Боязнь врачей", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Fear of the otherworldly", "title": "Страх потустороннего", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Fear of the police", "title": "Страх полицейских", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Fear of getting fat", "title": "Страх потолстеть", "gender": "neutral", "tags": ["neutral"]},
    {"id": "The fear of getting lost in the forest", "title": "Страх заблудиться в лесу", "gender": "neutral", "tags": ["neutral"]},
    {"id": "The fear of encountering a bear", "title": "Страх встретить медведя", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Fear of viruses", "title": "Страх вирусов", "gender": "neutral", "tags": ["neutral"]},
    {"id": "The fear of encountering a ghost", "title": "Страх встретить приведение", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Fear of heights", "title": "Страх высоты", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Fear of being killed", "title": "Страх быть убитым", "gender": "neutral", "tags": ["neutral"]},
]


BAGGAGE = [
    {"id": "Medic’s kit", "title": "Аптечка фельдшера", "gender": "neutral", "tags": ["medical", "scout", "military"]},
    {"id": "Candles and matches", "title": "Свечи и спички", "gender": "neutral", "tags": ["magic", "scout"]},
    {"id": "Passenger car", "title": "Легковая машина", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Microlax supply", "title": "Запас Микролакса", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Antiviral stock", "title": "Запас противовирусных", "gender": "neutral", "tags": ["medical"]},
    {"id": "Firewood and an axe", "title": "Дрова и топор", "gender": "neutral", "tags": ["scout"]},
    {"id": "Fishing rod and tackle", "title": "Удочка и снасти", "gender": "neutral", "tags": ["survival"]},
    {"id": "An Encyclopedia of Everything in 3 Volumes", "title": "Энциклопедия обо всем в 3 томах", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Guitar", "title": "Гитара", "gender": "neutral", "tags": ["social"]},
    {"id": "The Hive and the Bees", "title": "Улей и пчелы", "gender": "neutral", "tags": ["survival"]},
    {"id": "Knife collection", "title": "Коллекция ножей", "gender": "neutral", "tags": ["military"]},
    {"id": "A large, comfortable sofa", "title": "Комфортабельный большой диван", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Ropes and crates of soap", "title": "Веревки и ящики с мылом", "gender": "neutral", "tags": ["craft"]},
    {"id": "A pistol and a supply of bullets", "title": "Пистолет и запас пуль", "gender": "neutral", "tags": ["military"]},
    {"id": "3 walkie-talkies and batteries", "title": "3 рации и батарейки", "gender": "neutral", "tags": ["scout", "military"]},
    {"id": "Compass and map of the area", "title": "Компас и карта местности", "gender": "neutral", "tags": ["scout"]},
    {"id": "Fruit tree saplings", "title": "Саженцы фруктовых деревьев", "gender": "neutral", "tags": ["survival"]},
    {"id": "A supply of antidepressants and tranquilizers", "title": "Запас антидепрессантов и транквилизаторов", "gender": "neutral", "tags": ["medical", "social"]},
    {"id": "Circus bear", "title": "Цирковой медведь", "gender": "neutral", "tags": ["social"]},
    {"id": "Radio", "title": "Радио", "gender": "neutral", "tags": ["social", "engineering", "scout", "craft"]},
    {"id": "Cases of premium alcohol", "title": "Ящики с элитным алкоголем", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Toilet paper and canned goods", "title": "Туалетная бумага и консервы", "gender": "neutral", "tags": ["survival"]},
    {"id": "Blankets and a portable oil-filled radiator", "title": "Одеяла и масляный переносной радиатор", "gender": "neutral", "tags": ["neutral"]},
    {"id": "House cat", "title": "Домашний котик", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Trained police dog (young)", "title": "Дрессированная полицейская собака (молодая)", "gender": "neutral", "tags": ["military"]},
    {"id": "Water filters", "title": "Фильтры для воды", "gender": "neutral", "tags": ["survival"]},
    {"id": "3 construction lights and batteries", "title": "3 строительных фонаря и батарейки", "gender": "neutral", "tags": ["craft"]},
    {"id": "Camcorder", "title": "Видеокамера", "gender": "neutral", "tags": ["social"]},
    {"id": "Spices and seasonings", "title": "Специи и приправы", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Medicinal herbs and roots", "title": "Лечебные травы и корешки", "gender": "neutral", "tags": ["magic"]},
    {"id": "Powerful gaming computer", "title": "Мощный игровой компьютер", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Flash drives with movies", "title": "Флешки с фильмами", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Fabrics, needles, and threads", "title": "Ткани, иголки и нитки", "gender": "neutral", "tags": ["craft"]},
    {"id": "An SUV with a trunk full of money", "title": "Внедорожник с полным денег багажником", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Dildo", "title": "Дилдо", "gender": "neutral", "tags": ["neutral"]},
    {"id": "A supply of AIDS medication", "title": "Запас таблеток от СПИДа", "gender": "neutral", "tags": ["medical"]},
    {"id": "Inhaler", "title": "Ингалятор", "gender": "neutral", "tags": ["medical"]},
    {"id": "A suitcase full of drugs", "title": "Чемодан с наркотиками", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Drone", "title": "Дрон", "gender": "neutral", "tags": ["neutral"]},
    {"id": "A supply of antibiotics and painkillers", "title": "Запас антибиотиков и обезболивающих", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Gasoline canisters", "title": "Канистры с бензином", "gender": "neutral", "tags": ["neutral"]},
    {"id": "A collection of traps and poisons", "title": "Набор капканов и ядов", "gender": "neutral", "tags": ["neutral"]},
]


FACT = [
    {"id": "Survival Club Leader", "title": "Лидер клуба по выживанию", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Expelled from the survival club", "title": "Исключили из клуба по выживанию", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Employee of the Year", "title": "Работник года", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Hasn't been working for the last 5 years", "title": "Не работает последние 5 лет", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Built this bunker", "title": "Построил этот бункер", "gender": "neutral", "tags": ["craft"]},
    {"id": "Doesn't know how to swim", "title": "Не умеет плавать", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Beat cancer", "title": "Победил рак", "gender": "neutral", "tags": ["neutral"]},
    {"id": "He knows how to make a campfire out of anything", "title": "Умеет сделать костер из чего угодно", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Gay", "title": "Гей", "gender": "male", "tags": ["neutral"]},
    {"id": "Lesbian", "title": "Лесбиянка", "gender": "female", "tags": ["neutral"]},
    {"id": "Knows how to make a water filter", "title": "Знает как сделать фильтр для воды", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Doesn't know the local language", "title": "Не знает местного языка", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Completed a first aid course", "title": "Прошел курсы по первой медицинской помощи", "gender": "neutral", "tags": ["neutral"]},
    {"id": "He spent 5 years in prison for taking a bribe", "title": "Сидел в тюрьме 5 лет за взятку", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Winner of a local swimming tournament", "title": "Победитель местного турнира по плаванию", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Returned from the epicenter of events", "title": "Вернулся/-лась из эпицентра событий", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Has been unable to conceive for a long time", "title": "Долгое время не может забеременеть", "gender": "female", "tags": ["neutral"]},
    {"id": "Knows the area like the back of his hand", "title": "Знает местность как свои пять пальцев", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Can make something delicious out of anything", "title": "Вкусно готовит из чего угодно", "gender": "neutral", "tags": ["neutral"]},
    {"id": "A robot pretending to be a human", "title": "Робот, притворяющийся человеком", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Vampire (requires animal or human blood)", "title": "Вампир (нужна кровь животных или людей)", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Came with a healthy five-year-old child", "title": "Пришел/-а с пятилетним  здоровым ребенком", "gender": "neutral", "tags": ["neutral"]},
    {"id": "Murderous Maniac", "title": "Маньяк-убийца", "gender": "male", "tags": ["neutral"]},
    {"id": "It can feed on mice, rats, and pigeons", "title": "Может питаться мышами, крысами и голубями", "gender": "male", "tags": ["neutral"]},
    {"id": "Studied at medical university for two years, then dropped out", "title": "Учился 2 курса в медицинском университете, бросил", "gender": "male", "tags": ["neutral"]},
]


SPECIAL = [
    {"id": "Thief", "title": "Вор", "gender": "neutral", "roles": ["neutral"], "age":["neutral"], "label":["amoral"], "type":"act",
     "description": "Ты забираешь нераскрытую карту багажа любого игрока. Твой титул: вор."},
    {"id": "Leader", "title": "Лидер", "gender": "neutral", "roles": ["neutral"], "age":["neutral"], "label":["neutral"], "type":"pass",
     "description": "Твой голос считается за 2 всегда. Твой титул: лидер."},
    {"id": "Thrifty", "title": "Запасливый", "gender": "neutral", "roles": ["neutral"], "age":["neutral"], "label":["neutral"], "type":"pass",
     "description": "Ты получаешь дополнительную карту багажа. Твой титул: Запасливый."},
    {"id": "A multifaceted personality", "title": "Разносторонняя личность", "gender": "neutral", "roles": ["neutral"], "age":["neutral"], "label":["neutral"], "type":"pass",
     "description": "Ты получаешь дополнительную карту хобби. Твой титул: разносторонняя личность."},
    {"id": "Eternal Student", "title": "Разносторонний профессионал", "gender": "neutral", "roles": ["neutral"], "age":["old"], "label":["neutral"], "type":"pass",
     "description": "Ты получаешь дополнительную карту профессии. Твой титул: разносторонний профессионал."},
    {"id": "Weak genetics", "title": "Слабая генетика", "gender": "neutral", "roles": ["neutral"], "age":["neutral"], "label":["neutral"], "type":"pass",
     "description": "Ты получаешь дополнительную карту болезни. Твой титул: слабая генетика."},
    {"id": "Fearful", "title": "Боязливый", "gender": "neutral", "roles": ["neutral"], "age":["neutral"], "label":["neutral"], "type":"pass",
     "description": "Ты получаешь дополнительную карту фобии. Твой титул: боязливый."},
    {"id": "Gossip", "title": "Сплетник", "gender": "neutral", "roles": ["neutral"], "age":["neutral"], "label":["neutral"], "type":"act",
     "description": "Ты принудительно раскрываешь нераскрытую карту факта у любого игрока. Твой титул: сплетник."},
    {"id": "Fertilizer", "title": "Осемeнитель", "gender": "male", "roles": ["neutral"], "age":["neutral"], "label":["sex-obs"], "type":"act",
     "description": "От тебя стала беременной любой игрок женского пола. Твой титул: осеменитель. Титул игрока: беременна."},
    {"id": "Unexpected pregnancy", "title": "Неожиданная беременность", "gender": "female", "roles": ["neutral"], "age":["neutral"], "label":["neutral"], "type":"act",
     "description": "Ты узнала, что беременна. Твой титул: беременна."},
    {"id": "An exchange? An exchange.", "title": "Мена? Мена.", "gender": "neutral", "roles": ["neutral"], "age":["neutral"], "label":["amoral"], "type":"act",
     "description": "Ты забираешь раскрытый багаж любого игрока взамен на сигаретку. Твой титул: мена? мена."},
    {"id": "Fake diploma", "title": "Поддельный диплом", "gender": "neutral", "tags": ["neutral"],
     "description": "Ты заменяешь раскрытую профессию у любого игрока на рандомную. Титул игрока: лжец."},
    {"id": "Healing Powers", "title": "Целитель", "gender": "neutral", "tags": ["magic"],
     "description": "Ты аннулируешь карту здоровья у любого игрока. Твой титул: целитель."},
    {"id": "A Second Chance", "title": "Второй шанс", "gender": "neutral", "tags": ["neutral"],
     "description": "Ты аннулируешь все голоса против себя, если по результатам голосования ты должен выбыть. Действует 1 раз. Твой титул: второй шанс."},
    {"id": "Narrator", "title": "Рассказчик", "gender": "neutral", "tags": ["neutral"],
     "description": "Ты получаешь дополнительную карту факта. Твой титул: рассказчик."},
    {"id": "A therapeutic person", "title": "Психолог", "gender": "neutral", "tags": ["neutral"],
     "description": "Ты аннулируешь карту фобии у любого игрока. Твой титул: психолог."},
    {"id": "Family Ties", "title": "Семейные узы", "gender": "male", "tags": ["neutral"],
     "description": "Ты женат на рандомном игроке женского пола. Вы не можете голосовать друг против друга. Твой титул: женат. Титул игрока: замужем."},
    {"id": "Misogynist", "title": "Женоненавистник", "gender": "male", "tags": ["neutral"],
     "description": "Ты можешь голосовать только против кандидатов женского пола. Твой титул: женоненавистник."},
    {"id": "Man-hater", "title": "Мужененавистница", "gender": "female", "tags": ["neutral"],
     "description": "Ты можешь голосовать только против кандидатов мужского пола. Твой титул: мужененавистница."},
    {"id": "A weighty argument", "title": "Весомый аргумент", "gender": "neutral", "tags": ["neutral"],
     "description": "Ты единолично решаешь, кто будет изгнан в первом голосовании на выбывание (эквивалентно 100 голосам). Твой титул: весомый аргумент."},
    {"id": "A flash of rage", "title": "Пьяный буян", "gender": "neutral", "tags": ["neutral"],
     "description": "Ты ломаешь руку любому игроку, который проголосовал против тебя. Ты получаешь флягу. Твой титул: пьяный буян."},
    {"id": "Keys to the little room", "title": "Ключи от коморки", "gender": "neutral", "tags": ["neutral"],
     "description": "Ты получаешь дополнительную карту багажа 'ключи от коморки'. Эти ключи открывают бронебойную коморку в бункере с едой и водой запасом на год. Твой титул: хозяин коморки."},
    {"id": "Stubborn", "title": "Упертый", "gender": "neutral", "tags": ["neutral"],
     "description": "Тебя можно изгнать, только если игроки проголосуют против тебя единогласно. Твой титул: упертый."},
]


plague1_description = """
Мир рухнул за 11 дней.
Штамм лёгочной чумы — модифицированный, устойчивый к антибиотикам — вырвался из лаборатории. Воздушно-капельный путь. Инкубационный период — от шести часов до двух суток. Летальность — 94%. Вакцины нет. Лечения нет.
Города умирали целиком. Сначала — мегаполисы: аэропорты, вокзалы, метро стали идеальными инкубаторами. Потом — средние города. Потом — посёлки. Через неделю после первых сообщений в новостях улицы были завалены телами, а те, кто ещё дышал, прятались по подвалам и ждали, кто умрёт первым — они или сосед.
Правительства пали. Военные кордоны сгнили изнутри — солдаты болели так же, как все. Связь оборвалась на третий день. Электричество — на пятый. Вода — на седьмой.
К одиннадцатому дню не осталось ни государств, ни городов. Только очаги. И те, кто успел спрятаться.
"""

plague1_bunker = """
Вы находитесь в посёлке, у которого есть собственный благоустроенный бункер. Посёлок маленький, находится в лесной зоне севера России, специализируется на научных наблюдениях и в последнее время сюда никто не заезжал. Это одно из немногих мест на планете, куда чума, предположительно, не проникла — но всё это лишь расчёты, и правды не знает никто.

В бункере есть выходы к подземным водоочистным сооружениям и к электростанции на солнечных батареях. Здесь имеются все инструкции и инструменты для их починки и обслуживания. Однако запасы еды и медикаментов скудные.
Интернета нет — связь доступна только по радио, и иногда по нему слышны сигналы и обрывки речи от соседнего бункера с радиовышкой. Говорят, там живёт хороший медик — и он даст советы по лечению, если, конечно, выживет.
Передвижение между этажами по лестнице. В бункере холодно. Из оружия десяток метательных ножей.
Комнаты: небольшая кухня с электроплитой, столовая, туалет, душевые, спальни, комната при входе переоборудована в карантинный отсек, небольшая наблюдательная башня для наблюдений за небесными явлениями.

Впереди зима, вы решили собраться в бункере, чтобы экономить электричество и помочь друг другу выжить в суровых условиях.
"""

# Описания ролей — в порядке приоритета, совпадающем с role_tags.
# В игру пойдут только первые `capacity` из этого списка.
plague1_required_roles = [
    {"id": "medical", "description":
        "Медик — требуются знания по оказанию первой помощи и общие знания "
        "для первичной диагностики. Лечить нечем, приветствуются знания "
        "народной медицины."},
    {"id": "engineering", "description":
        "Инженер — человек, который разберётся в инструкциях и будет "
        "обслуживать сооружения."},
    {"id": "survival", "description":
        "Охотник — ответственный за добычу еды. В окрестности много медведей. "
        "Приветствуются знания в съедобных травах, ягодах и грибах."},
    {"id": "scout", "description":
        "Связист — человек, ответственный за разведку и связь. Требуются "
        "знания в радиотехнике. Возможный курьер между бункерами после того, "
        "как угроза заражения спадёт."},
    {"id": "social", "description":
        "Лидер — ответственный за хорошие отношения между членами команды, "
        "развлекательные мероприятия и справедливую награду за работу каждому."},
    {"id": "military", "description":
        "Охрана — человек, ответственный за самооборону бункера. "
        "Преимущественно нужен, когда кто-то на вылазке и двери бункера "
        "открыты. В этих местах это редкость, но всё же найдутся ещё кучки "
        "мародёров, которые попытаются убить жителей бункера ради хороших "
        "условий жизни. Ведь им нечего терять. Приветствуется огнестрельное "
        "оружие для бесконтактного боя."},
]

plague1_goals = """
Цель: прожить в бункере год. Не допустить в команду людей с признаками чумы или контактировавших с заражёнными. В команде должна быть хотя бы одна женщина детородного возраста и мужчины, способные к зачатию. Для разнообразия генофонда допускается, чтобы женщина рожала от разных мужчин (если женщина согласна).
После карантина начать поиск выживших или формировать собственное общество.
"""

sweet_dreams_description = """
Секретная химическая лаборатория тайно разрабатывала специальный газ — вещество, погружающее человека в сон. Весной из-за аварии отходы производства слили в озеро Кабанное. В воде вещество вступило в реакцию с промышленными стоками, образовало стабильное соединение и вместе с грунтовыми водами попало в почву. Деревья впитали его корнями — и запустился биосинтез: теперь лес выделяет невидимый газ без запаха. 
К утру перестал выходить на связь ближайший посёлок Бивис: спасатели нашли людей спящими на улицах, в машинах и домах, и только один человек с бессонницей выжил, сейчас с ним работают психологи. Оказалось, что вещество сильно повышает мелатонин - гормон сна, но не действует на людей, у которых выработка мелатонина подавлена.
Зона поражения расширяется из-за ветра и разрастания корней, военные оцепили периметр в 12 км, а власти твердят про «локальную утечку аммиака». По прогнозам на сегодня, 20 мая, до заражения вашего региона осталось 2 дня. По оценкам некоторых, действие газа спадет до минимума уже этой осенью, а зимой прекратится.
"""

sweet_dreams_bunker = """
Вы находитесь в 60 км от утечки в военном посёлке Мыгеи-12. Дороги парализованы, люди засыпают прямо за рулем. Здесь находится бункер со специализированным фильтром воздуха.Есть противогазы для выхода на улицу.
Фильтры засоряются и их необходимо заменять каждый месяц. Фильтров хватит на 4 месяца.
Бутилированной воды в бункере хватит на месяц. Вода из крана и ближайшего ручейка небезопасные.
Запас медикаментов широкий: от базовых вещей до ингаляторов, терапии при ВИЧ и даже некоторые виды наркотических веществ. До зимы хватит в избытке.
Запас еды представляет из себя мясные, рыбные, овощные консервы, кофе, чай, сухари. Витамины можно добрать из запасов медикаментов. Хватит до зимы при сильной экономии.
В мастерской есть вещи, которые пригодятся для изготовления фильтров: синтетические волокна, бумага, металл, вата, активированный уголь. В избытке.
Генератор работает на пропане. Хватит до зимы при умеренной экономии.
"""

CATASTROPHES = [
    {
        "id": "plague1",
        "title": "Чума",
        "description": plague1_description,
        "bunker": plague1_bunker,
        "required_roles": plague1_required_roles,   # список, не строка
        "goals": plague1_goals,
        # порядок = порядок приоритета в required_roles
        "role_tags": ["medical", "engineering", "survival", "scout", "social", "military"],
    },
]

