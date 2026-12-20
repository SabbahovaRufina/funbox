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


PROFESSION = [
    # МЕДИКИ
    {"id": "Cardiac surgeon", "title": "Кардиохирург", "gender": "neutral", "roles": ["medical"], "age": ["middle", "old"]},
	{"id": "Neurosurgeon", "title": "Нейрохирург", "gender": "neutral", "roles": ["medical"], "age": ["middle", "old"]},
	{"id": "Plastic surgeon", "title": "Пластический хирург", "gender": "neutral", "roles": ["medical"], "age": ["middle", "old"]},
    {"id": "Military doctor", "title": "Военный врач", "gender": "neutral", "roles": ["medical", "military"], "age": ["neutral"]},
    {"id": "Ophthalmologist", "title": "Офтальмолог", "gender": "neutral", "roles": ["medical"], "age": ["neutral"]},
    {"id": "Procedural nurse", "title": "Процедурная медицинская сестра", "gender": "female", "roles": ["medical"], "age": ["young"]},
	{"id": "Operating room nurse", "title": "Операционная медицинская сестра", "gender": "female", "roles": ["medical"], "age": ["young"]},
    {"id": "Paramedic", "title": "Фельдшер", "gender": "neutral", "roles": ["medical"], "age": ["young", "middle"]},
	{"id": "Proctologist", "title": "Проктолог", "gender": "neutral", "roles": ["medical"], "age": ["young", "middle"]},
    {"id": "Obstetrician-gynecologist", "title": "Акушер-гинеколог", "gender": "neutral", "roles": ["medical"], "age": ["middle", "old"]},
    {"id": "Expert in narcology", "title": "Нарколог", "gender": "neutral", "roles": ["medical"], "age": ["middle", "old"]},
    {"id": "Nutritionist", "title": "Диетолог", "gender": "neutral", "roles": ["medical"], "age": ["neutral"]},
    {"id": "Pediatrician", "title": "Педиатр (детский терапевт)", "gender": "neutral", "roles": ["medical"], "age": ["neutral"]},
    {"id": "Therapist", "title": "Терапевт", "gender": "neutral", "roles": ["medical"], "age": ["neutral"]},
    {"id": "Urologist", "title": "Уролог", "gender": "neutral", "roles": ["medical"], "age": ["middle", "old"]},
    {"id": "Dentist", "title": "Стоматолог", "gender": "neutral", "roles": ["medical"], "age": ["middle", "old"]},
    {"id": "Pharmacist", "title": "Провизор", "gender": "neutral", "roles": ["medical"], "age": ["middle", "old"]},
    {"id": "Psychiatrist", "title": "Психиатр", "gender": "neutral", "roles": ["medical"], "age": ["middle", "old"]},
    {"id": "Dermatovenereologist", "title": "Дерматовенеролог", "gender": "neutral", "roles": ["medical"], "age": ["middle", "old"]},
    {"id": "Folk Healer", "title": "Знахарь", "gender": "male", "roles": ["medical", "magic"], "age": ["old"]},
    {"id": "Ship's doctor", "title": "Корабельный врач", "gender": "neutral", "roles": ["medical"], "age": ["neutral"]},
    {"id": "Gastroenterologist", "title": "Гастроэнтеролог", "gender": "neutral", "roles": ["medical"], "age": ["middle", "old"]},
    {"id": "Virologist", "title": "Вирусолог", "gender": "neutral", "roles": ["medical"], "age": ["middle", "old"]},
    {"id": "Vet", "title": "Ветеринар", "gender": "neutral", "roles": ["medical", "survival"], "age": ["neutral"]},
    {"id": "Infectious disease specialist", "title": "Инфекционист", "gender": "neutral", "roles": ["medical"], "age": ["middle", "old"]},
    {"id": "Pathologist", "title": "Патологоанатом", "gender": "neutral", "roles": ["medical"], "age": ["middle"]},
	{"id": "Psychotherapist", "title": "Психотерапевт", "gender": "neutral", "roles": ["medical"], "age": ["middle", "old"]},
	{"id": "Endocrinologist", "title": "Эндокринолог", "gender": "neutral", "roles": ["medical"], "age": ["middle", "old"]},
	{"id": "Ultrasound specialist", "title": "Узист", "gender": "neutral", "roles": ["medical"], "age": ["middle", "old"]},
	{"id": "Medical Laboratory Technician", "title": "Медицинский лабораторный техник", "gender": "neutral", "roles": ["medical"], "age": ["young"]},
    # ИНЖЕНЕРЫ
    {"id": "Electrical Engineer", "title": "Инженер-электрик", "gender": "neutral", "roles": ["engineering"], "age": ["neutral"]},
    {"id": "Mechanical Engineer", "title": "Инженер-механик", "gender": "neutral", "roles": ["engineering"], "age": ["middle", "old"]},
    {"id": "Chemical Engineer", "title": "Инженер-химик", "gender": "neutral", "roles": ["engineering"], "age": ["neutral"]},
    {"id": "Theoretical physicist", "title": "Физик-теоретик", "gender": "neutral", "roles": ["engineering"], "age": ["neutral"]},
    {"id": "Radio Technician", "title": "Радиотехник", "gender": "neutral", "roles": ["engineering", "scout"], "age": ["neutral"]},
    {"id": "Shipbuilder", "title": "Кораблестроитель", "gender": "neutral", "roles": ["engineering"], "age": ["middle", "old"]},
    {"id": "Roboticist", "title": "Робототехник", "gender": "neutral", "roles": ["engineering"], "age": ["middle", "old"]},
    {"id": "Filtration and Ventilation Engineer", "title": "Инженер по фильтрации и вентиляции", "gender": "neutral", "roles": ["engineering"], "age": ["middle", "old"]},
    {"id": "Surveyor", "title": "Геодезист", "gender": "neutral", "roles": ["engineering"], "age": ["middle", "old"]},
    {"id": "Thermal Power Engineer", "title": "Теплоэнергетик", "gender": "neutral", "roles": ["engineering"], "age": ["middle", "old"]},
    {"id": "Construction Engineer", "title": "Инженер-строитель", "gender": "neutral", "roles": ["engineering", "craft"], "age": ["middle", "old"]},
    {"id": "Nuclear physicist", "title": "Физик-ядерщик", "gender": "neutral", "roles": ["engineering"], "age": ["middle", "old"]},
    {"id": "Software Programmer", "title": "Программист ПО", "gender": "neutral", "roles": ["engineering"], "age": ["neutral"]},
    {"id": "Drilling Engineer", "title": "Инженер по бурению", "gender": "neutral", "roles": ["engineering"], "age": ["middle", "old"]},
    {"id": "3D Printing Engineer", "title": "Инженер 3D печати", "gender": "neutral", "roles": ["engineering"], "age": ["young"]},
	{"id": "Bioengineer (prosthetics)", "title": "Биоинженер (протезирование)", "gender": "neutral", "roles": ["medical", "engineering"], "age": ["middle", "old"]},
    # МАГИ
    {"id": "Priest", "title": "Священник", "gender": "male", "roles": ["magic"], "age": ["neutral"]},
    {"id": "Witch", "title": "Ведьма", "gender": "female", "roles": ["magic"], "age": ["neutral"]},
    {"id": "Shaman", "title": "Шаман", "gender": "male", "roles": ["magic"], "age": ["neutral"]},
    {"id": "Fortune-teller", "title": "Гадалка", "gender": "female", "roles": ["magic"], "age": ["neutral"]},
    # СКАУТЫ
    {"id": "Hunter", "title": "Охотник", "gender": "neutral", "roles": ["scout", "survival", "military"], "age": ["neutral"]},
    {"id": "Forester", "title": "Лесник", "gender": "male", "roles": ["scout"], "age": ["middle", "old"]},
    {"id": "Sniper", "title": "Снайпер", "gender": "neutral", "roles": ["scout", "military"], "age": ["neutral"]},
    {"id": "Military Intelligence Officer", "title": "Военный разведчик", "gender": "neutral", "roles": ["scout", "military"], "age": ["middle"]},
    {"id": "Emergency Ministry rescuer", "title": "Спасатель МЧС", "gender": "male", "roles": ["scout"], "age": ["young", "middle"]},
    {"id": "Firefighter", "title": "Пожарный", "gender": "male", "roles": ["scout"], "age": ["young", "middle"]},
    {"id": "Mountain guide", "title": "Горный гид", "gender": "neutral", "roles": ["scout"], "age": ["middle"]},
    {"id": "Rescue Diver", "title": "Спасательный дайвер", "gender": "neutral", "roles": ["scout"], "age": ["middle"]},
    {"id": "Industrial climber", "title": "Промышленный альпинист", "gender": "neutral", "roles": ["scout"], "age": ["young", "middle"]},
    {"id": "Sailor of a fishing crew", "title": "Матрос промысловой команды", "gender": "neutral", "roles": ["scout", "survival"], "age": ["neutral"]},
    {"id": "Navigator", "title": "Штурман", "gender": "neutral", "roles": ["scout"], "age": ["middle", "old"]},
    # ОХРАНА
    {"id": "Bodyguard", "title": "Телохранитель", "gender": "male", "roles": ["military"], "age": ["middle"]},
    {"id": "Serviceman", "title": "Военнослужащий", "gender": "male", "roles": ["military"], "age": ["neutral"]},
    {"id": "Military pilot", "title": "Военный летчик", "gender": "neutral", "roles": ["military"], "age": ["neutral"]},
    {"id": "Military commander", "title": "Военный командир", "gender": "male", "roles": ["military"], "age": ["middle", "old"]},
    {"id": "Police officer", "title": "Полицейский", "gender": "neutral", "roles": ["military"], "age": ["neutral"]},
    {"id": "Contract killer", "title": "Наемный убийца", "gender": "male", "roles": ["military"], "age": ["neutral"]},
    {"id": "Military guard", "title": "Военный охранник", "gender": "neutral", "roles": ["military"], "age": ["neutral"]},
    # ОБЩЕСТВЕННИКИ
    {"id": "Theater and film actor", "title": "Актер театра и кино", "gender": "neutral", "roles": ["social"], "age": ["neutral"]},
    {"id": "Psychologist", "title": "Психолог", "gender": "neutral", "roles": ["social"], "age": ["middle", "old"]},
    {"id": "Circus acrobat", "title": "Акробат-циркач", "gender": "neutral", "roles": ["social"], "age": ["neutral"]},
    {"id": "Conflict specialist", "title": "Конфликтолог", "gender": "neutral", "roles": ["social"], "age": ["middle", "old"]},
    {"id": "Musician-guitarist", "title": "Музыкант-гитарист", "gender": "neutral", "roles": ["social"], "age": ["neutral"]},
    {"id": "Writer", "title": "Писатель", "gender": "neutral", "roles": ["social"], "age": ["neutral"]},
    {"id": "Artist", "title": "Художник", "gender": "neutral", "roles": ["social"], "age": ["neutral"]},
    {"id": "Dancer", "title": "Танцор", "gender": "neutral", "roles": ["social"], "age": ["neutral"]},
    {"id": "Singer", "title": "Певец", "gender": "neutral", "roles": ["social"], "age": ["neutral"]},
    # СТРОИТЕЛИ
    {"id": "Mason", "title": "Каменщик", "gender": "male", "roles": ["craft"], "age": ["middle", "old"]},
    {"id": "Carpenter", "title": "Плотник", "gender": "neutral", "roles": ["craft"], "age": ["neutral"]},
    {"id": "Electrician", "title": "Электромонтажник", "gender": "neutral", "roles": ["craft"], "age": ["middle", "old"]},
    {"id": "Plumber", "title": "Слесарь-сантехник", "gender": "neutral", "roles": ["craft"], "age": ["middle", "old"]},
    {"id": "Architect", "title": "Архитектор", "gender": "neutral", "roles": ["craft"], "age": ["middle", "old"]},
    {"id": "Plasterer-painter", "title": "Штукатур-маляр", "gender": "neutral", "roles": ["craft"], "age": ["young"]},
    {"id": "Elevator Installer", "title": "Монтажник лифтов", "gender": "male", "roles": ["craft"], "age": ["middle", "old"]},
    {"id": "Blacksmith", "title": "Кузнец", "gender": "male", "roles": ["craft"], "age": ["middle"]},
    {"id": "Roofer", "title": "Кровельщик", "gender": "neutral", "roles": ["craft"], "age": ["middle"]},
    {"id": "Civil engineer for underground structures", "title": "Инженер-строитель подземных сооружений", "gender": "neutral", "roles": ["craft", "engineering"], "age": ["middle"]},
    # ДОБЫЧА ЕДЫ
    {"id": "Farmer", "title": "Фермер", "gender": "neutral", "roles": ["survival"], "age": ["middle", "old"]},
    {"id": "Brewer", "title": "Пивовар", "gender": "neutral", "roles": ["survival"], "age": ["middle", "old"]},
    {"id": "Agronomist", "title": "Агроном", "gender": "neutral", "roles": ["survival"], "age": ["middle", "old"]},
    {"id": "Beekeeper", "title": "Пчеловод", "gender": "neutral", "roles": ["survival"], "age": ["middle", "old"]},
    {"id": "Cook", "title": "Повар", "gender": "neutral", "roles": ["survival"], "age": ["neutral"]},
    {"id": "Poultry Farmer", "title": "Птицевод", "gender": "neutral", "roles": ["survival"], "age": ["neutral"]},
    {"id": "Butcher", "title": "Мясник", "gender": "neutral", "roles": ["survival"], "age": ["neutral"]},
    # НЕЙТРАЛЬНЫЕ
    {"id": "Taxi driver", "title": "Водитель такси", "gender": "neutral", "roles": ["neutral"], "age": ["young", "middle"]},
    {"id": "Biology teacher", "title": "Учитель биологии", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Accountant", "title": "Бухгалтер", "gender": "neutral", "roles": ["neutral"], "age": ["middle", "old"]},
    {"id": "Nanny", "title": "Няня", "gender": "female", "roles": ["neutral"], "age": ["young", "middle"]},
    {"id": "Meteorologist", "title": "Метеоролог", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Boxing coach", "title": "Тренер по боксу", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Parcel pickup point owner", "title": "Владелец ПВЗ", "gender": "neutral", "roles": ["neutral"], "age": ["young", "middle"]},
    {"id": "Septic tank cleaner", "title": "Ассенизатор", "gender": "neutral", "roles": ["neutral"], "age": ["middle", "old"]},
    {"id": "Loader", "title": "Грузчик", "gender": "male", "roles": ["neutral"], "age": ["young", "middle"]},
    {"id": "Interior Designer", "title": "Дизайнер интерьера", "gender": "neutral", "roles": ["neutral"], "age": ["middle"]},
    {"id": "Prostitute", "title": "Проститутка", "gender": "female", "roles": ["neutral"], "age": ["young", "middle"]},
    {"id": "Funeral service worker", "title": "Работник ритуальных услуг", "gender": "neutral", "roles": ["neutral"], "age": ["middle"]},
    {"id": "Lawyer", "title": "Юрист", "gender": "neutral", "roles": ["neutral"], "age": ["middle", "old"]},
    {"id": "Deputy", "title": "Депутат", "gender": "neutral", "roles": ["neutral"], "age": ["middle", "old"]},
    {"id": "Soapmaker", "title": "Мыловар", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Tailor", "title": "Портной", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Jeweler", "title": "Ювелир", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
	{"id": "Toastmaster", "title": "Тамада", "gender": "neutral", "roles": ["neutral"], "age": ["middle", "old"]},
]


BIO = [
    {"id": "Male, 20 years old", "title": "Мужчина 20 лет", "gender": "male", "roles": ["neutral"], "age": ["young"]},
    {"id": "Male, 23 years old", "title": "Мужчина 23 года", "gender": "male", "roles": ["neutral"], "age": ["young"]},
    {"id": "Male, 25 years old", "title": "Мужчина 25 лет", "gender": "male", "roles": ["neutral"], "age": ["middle"]},
    {"id": "Male, 27 years old", "title": "Мужчина 27 лет", "gender": "male", "roles": ["neutral"], "age": ["middle"]},
    {"id": "Male, 28 years old", "title": "Мужчина 28 лет", "gender": "male", "roles": ["neutral"], "age": ["middle"]},
    {"id": "Male, 30 years old", "title": "Мужчина 30 лет", "gender": "male", "roles": ["neutral"], "age": ["middle"]},
    {"id": "Male, 31 years old", "title": "Мужчина 31 год", "gender": "male", "roles": ["neutral"], "age": ["middle"]},
    {"id": "Male, 34 years old", "title": "Мужчина 34 года", "gender": "male", "roles": ["neutral"], "age": ["middle"]},
    {"id": "Male, 37 years old", "title": "Мужчина 37 лет", "gender": "male", "roles": ["neutral"], "age": ["middle"]},
    {"id": "Male, 40 years old", "title": "Мужчина 40 лет", "gender": "male", "roles": ["neutral"], "age": ["middle"]},
    {"id": "Male, 43 years old", "title": "Мужчина 43 года", "gender": "male", "roles": ["neutral"], "age": ["old"]},
    {"id": "Male, 47 years old", "title": "Мужчина 47 лет", "gender": "male", "roles": ["neutral"], "age": ["old"]},
    {"id": "Male, 54 years old", "title": "Мужчина 54 года", "gender": "male", "roles": ["neutral"], "age": ["old"]},
    {"id": "Male, 62 years old", "title": "Мужчина 62 года", "gender": "male", "roles": ["neutral"], "age": ["old"]},
    {"id": "Male, 73 years old", "title": "Мужчина 73 года", "gender": "male", "roles": ["neutral"], "age": ["old"]},
    {"id": "Male, 88 years old", "title": "Мужчина 88 лет", "gender": "male", "roles": ["engineering"], "age": ["old"]},
    {"id": "Male, 93 years old", "title": "Мужчина 93 года", "gender": "male", "roles": ["engineering"], "age": ["old"]},
    {"id": "Female, 20 years old", "title": "Женщина 20 лет", "gender": "female", "roles": ["neutral"], "age": ["young"]},
    {"id": "Female, 23 years old", "title": "Женщина 23 года", "gender": "female", "roles": ["neutral"], "age": ["young"]},
    {"id": "Female, 25 years old", "title": "Женщина 25 лет", "gender": "female", "roles": ["neutral"],  "age": ["middle"]},
    {"id": "Female, 27 years old", "title": "Женщина 27 лет", "gender": "female", "roles": ["neutral"],  "age": ["middle"]},
    {"id": "Female, 28 years old", "title": "Женщина 28 лет", "gender": "female", "roles": ["neutral"],  "age": ["middle"]},
    {"id": "Female, 30 years old", "title": "Женщина 30 лет", "gender": "female", "roles": ["neutral"],  "age": ["middle"]},
    {"id": "Female, 31 years old", "title": "Женщина 31 год", "gender": "female", "roles": ["neutral"],  "age": ["middle"]},
    {"id": "Female, 34 years old", "title": "Женщина 34 года", "gender": "female", "roles": ["neutral"],  "age": ["middle"]},
    {"id": "Female, 37 years old", "title": "Женщина 37 лет", "gender": "female", "roles": ["neutral"],  "age": ["middle"]},
    {"id": "Female, 40 years old", "title": "Женщина 40 лет", "gender": "female", "roles": ["neutral"],  "age": ["middle"]},
    {"id": "Female, 43 years old", "title": "Женщина 43 года", "gender": "female", "roles": ["neutral"],  "age": ["old"]},
    {"id": "Female, 47 years old", "title": "Женщина 47 лет", "gender": "female", "roles": ["neutral"],  "age": ["old"]},
    {"id": "Female, 54 years old", "title": "Женщина 54 года", "gender": "female", "roles": ["neutral"], "age": ["old"]},
    {"id": "Female, 62 years old", "title": "Женщина 62 года", "gender": "female", "roles": ["neutral"], "age": ["old"]},
    {"id": "Female, 73 years old", "title": "Женщина 73 года", "gender": "female", "roles": ["neutral"], "age": ["old"]},
    {"id": "Female, 88 years old", "title": "Женщина 88 лет", "gender": "female", "roles": ["neutral"], "age": ["old"]},
    {"id": "Female, 93 years old", "title": "Женщина 93 года", "gender": "female", "roles": ["engineering"], "age": ["old"]},
]


HEALTH = [
    {"id": "Obesity class 3", "title": "Ожирение 3 степени", "gender": "neutral", "roles": ["neutral"], "age": ["middle", "old"]},
    {"id": "Impotence", "title": "Импотенция", "gender": "male", "roles": ["neutral"], "age": ["old"]},
    {"id": "Infertility", "title": "Бесплодие", "gender": "female", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Chronic constipation", "title": "Хронический запор", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Blindness", "title": "Слепота", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "AIDS", "title": "Спид", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Chronic diarrhea", "title": "Хроническая диарея", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Tuberculosis (active stage)", "title": "Туберкулез (активная стадия)", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Moderate bronchial asthma", "title": "Бронхиальная астма средней тяжести", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Parkinson's disease (early stage)", "title": "Болезнь Паркинсона (ранняя стадия)", "gender": "neutral", "roles": ["neutral"], "age": ["old"]},
    {"id": "Liver cirrhosis, jaundice", "title": "Цирроз печни, желтуха", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Strabismus", "title": "Косоглазие", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Excessive hairiness", "title": "Повышенная волосатость", "gender": "male", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Flatulence", "title": "Метеоризм", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Leg amputated to the knee", "title": "Ампутирована нога до колена", "gender": "neutral", "roles": ["military"], "age": ["neutral"]},
    {"id": "Deafness", "title": "Глухота", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Broken arm", "title": "Сломана рука", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Mild cough of unclear origin", "title": "Слабый кашель неясного генеза", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Temporary dehydration and exhaustion", "title": "Временное обезвоживание и истощение", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Migraine (moderate severity)", "title": "Мигрень (средняя степень)", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Scurvy", "title": "Цинга", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Lice", "title": "Вши", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Fever of unknown origin", "title": "Лихорадка неясного генеза", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Deaf-mute", "title": "Глухонемой", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Mild traumatic brain injury", "title": "Легкая черепно-мозговая травма", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Moderate dementia", "title": "Умеренная деменция", "gender": "neutral", "roles": ["neutral"], "age": ["old"]},
    {"id": "Dwarfism", "title": "Карликовость", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Stage 1 hemorrhoids", "title": "Геморрой 1 стадии", "gender": "male", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Mild cystitis", "title": "Легкий цистит", "gender": "female", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Pneumonia of unknown genesis", "title": "Пневмония неясного генеза", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Sleepwalking (severe form)", "title": "Лунатизм (сильная форма)", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
	{"id": "Chlamydiosis", "title": "Хламидиоз", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
	{"id": "Hepatitis B", "title": "Гепатит В", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Myopia", "title": "Близорукость", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Farsightedness", "title": "Дальнозоркость", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Spinal curvature (moderate degree)", "title": "Искривление позвоночника (средняя степень)", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Chronic maxillary sinusitis", "title": "Хронический гайморит", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Acne (severe)", "title": "Акне (тяжелая степень)", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
	{"id": "Iron deficiency anemia", "title": "Железодефицитная анемия", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
	{"id": "Knee osteoarthritis", "title": "Артроз коленного сустава", "gender": "neutral", "roles": ["neutral"], "age": ["old"]},
	{"id": "Tachycardia", "title": "Тахикардия", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
	{"id": "Cellulite", "title": "Целлюлит", "gender": "female", "roles": ["neutral"], "age": ["neutral"]},
	{"id": "Allergy to animal fur", "title": "Аллергия на шерсть животных", "gender": "female", "roles": ["neutral"], "age": ["neutral"]},
]


HOBBY = [
    {"id": "Fishing", "title": "Рыбалка", "gender": "male", "roles": ["survival"], "age": ["neutral"]},
    {"id": "Winter swimming", "title": "Моржевание", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Mushroom foraging", "title": "Грибничество", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Pottery craft", "title": "Гончарное ремесло", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Working out at the gym", "title": "Занятия спортом в спортзале", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Parachuting", "title": "Прыжки с парашютом", "gender": "neutral", "roles": ["military"], "age": ["neutral"]},
    {"id": "Beach tourism", "title": "Пляжный туризм", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Video blogging", "title": "Видеоблогинг", "gender": "neutral", "roles": ["neutral"], "age": ["young", "middle"]},
    {"id": "Custom Tarot readings", "title": "Расклады таро на заказ", "gender": "neutral", "roles": ["magic"], "age": ["neutral"]},
    {"id": "Horticulture", "title": "Огородничество", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Radio Amateur", "title": "Радиолюбитель", "gender": "neutral", "roles": ["engineering"], "age": ["neutral"]},
    {"id": "Knife collecting", "title": "Коллекционирование ножей", "gender": "neutral", "roles": ["military"], "age": ["neutral"]},
    {"id": "Video games", "title": "Видеоигры", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Custom cake making", "title": "Изготовление тортов на заказ", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Programming", "title": "Программирование", "gender": "neutral", "roles": ["engineering"], "age": ["neutral"]},
    {"id": "Swimming", "title": "Плавание", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Singing", "title": "Пение", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Voyeurism", "title": "Вуайеризм", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Language learning", "title": "Изучение языков", "gender": "neutral", "roles": ["social"], "age": ["neutral"]},
    {"id": "Tattoos", "title": "Татуировки", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Participation in trivia and logic quizzes", "title": "Участие в викторинах на эрудицию и логику", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Skis", "title": "Лыжи", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Automotive Mechanics", "title": "Автомеханика", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Pistol shooting", "title": "Стрельба из пистолета", "gender": "neutral", "roles": ["military", "survival"], "age": ["neutral"]},
    {"id": "Production of homemade alcoholic beverages", "title": "Изготовление домашних алкогольных напитков", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Hiking", "title": "Пеший туризм", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Psychology and Esotericism", "title": "Психология и эзотерика", "gender": "neutral", "roles": ["magic", "social"], "age": ["neutral"]},
    {"id": "Custom candle making", "title": "Изготовление свечей на заказ", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Folk medicine", "title": "Народная медицина", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Custom sewing", "title": "Шитье на заказ", "gender": "female", "roles": ["neutral"], "age": ["neutral"]},
	{"id": "Construction of a country house", "title": "Строительство дачного дома", "gender": "male", "roles": ["craft"], "age": ["neutral"]},
	{"id": "3D printing", "title": "3D-печать", "gender": "neutral", "roles": ["craft"], "age": ["neutral"]},
	{"id": "Meditative practices", "title": "Медитативные практики", "gender": "neutral", "roles": ["magic", "social"], "age": ["neutral"]},
	{"id": "Ufology", "title": "Уфология", "gender": "neutral", "roles": ["magic"], "age": ["neutral"]},
]


PSYCHE = [
    {"id": "Fear of bodies of water", "title": "Боязнь водоемов", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Social phobia", "title": "Социофобия", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Claustrophobia", "title": "Клаустрофобия", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Fear of cockroaches and rodents", "title": "Боязнь тараканов и грызунов", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Fear of blood", "title": "Боязнь крови", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Fear of loneliness", "title": "Страх одиночества", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Fear of death", "title": "Страх смерти", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Fear of pregnancy", "title": "Боязнь беременности", "gender": "female", "roles": ["neutral"], "age": ["young", "middle"]},
    {"id": "Fear of fire", "title": "Боязнь огня", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Fear of the dark", "title": "Боязнь темноты", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Fear of doctors", "title": "Боязнь врачей", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Eating disorder", "title": "Расстройство пищевого поведения", "gender": "female", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "The fear of getting lost in the forest", "title": "Страх заблудиться в лесу", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "The fear of encountering a bear", "title": "Страх встретить медведя", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Fear of viruses", "title": "Страх вирусов", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Fear of heights", "title": "Страх высоты", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Fear of drowning", "title": "Страх утонуть", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Fear of men", "title": "Боязнь мужчин", "gender": "female", "roles": ["neutral"], "age": ["young"]},
    {"id": "Fear of women", "title": "Боязнь женщин", "gender": "male", "roles": ["engineering"], "age": ["neutral"]},
    {"id": "Hypochondria", "title": "Ипохондрия", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Fear of corpses", "title": "Страх трупов", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Coffee dependence", "title": "Зависимость от кофе", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Nicotine dependence", "title": "Никотиновая зависимость", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Addiction to sweets", "title": "Зависимость от сладкого", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Alcoholism (remission)", "title": "Алкоголизм (ремиссия)", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Sexual addiction", "title": "Сексуальная зависимость", "gender": "male", "roles": ["neutral"], "age": ["young", "middle"]},
	{"id": "Nymphomania", "title": "Нимфомания", "gender": "female", "roles": ["neutral"], "age": ["young", "middle"]},
    {"id": "Workaholism", "title": "Трудоголизм", "gender": "neutral", "roles": ["neutral"], "age": ["middle"]},
    {"id": "Gambling addiction", "title": "Лудомания", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
	{"id": "Video game addiction", "title": "Зависимость от видеоигр", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
	{"id": "Increased need for food", "title": "Повышенная потребность в еде", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
	{"id": "Increased need for sleep", "title": "Повышенная потребность во сне", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
	{"id": "Adrenaline addiction", "title": "Адреналиновая зависимость", "gender": "male", "roles": ["neutral"], "age": ["neutral"]},
	{"id": "Conflict dependency", "title": "Конфликтная зависимость", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
	{"id": "Depression (mild)", "title": "Депрессия (легкая степень)", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
	{"id": "Obsessive-compulsive disorder (mild symptoms)", "title": "Обсессивно-компульсивное расстройство (лекие симптомы)", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
	{"id": "Increased anxiety", "title": "Повышенная тревожность", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Insomnia (mild)", "title": "Бессоница (слабая степень)", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Obsessive-compulsive disorder (severe symptoms)", "title": "Обсессивно-компульсивное расстройство (тяжелые симптомы)", "gender": "neutral", "roles": ["neutral"],"age": ["neutral"]},
    {"id": "Severe depression", "title": "Тяжелая депрессия", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Drug addiction (moderate severity)", "title": "Наркомания (средняя степень)", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Schizophrenia (remission)", "title": "Шизофрения (ремиссия)", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Schizophrenia (acute stage)", "title": "Шизофрения (острая стадия)", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Anorexia", "title": "Анорексия", "gender": "female", "roles": ["neutral"], "age": ["young"]},
]


BAGGAGE = [
    {"id": "Medic’s kit", "title": "Аптечка фельдшера", "gender": "neutral", "roles": ["medical", "scout", "military"], "age": ["neutral"]},
    {"id": "Candles and matches", "title": "Свечи и спички", "gender": "neutral", "roles": ["magic", "scout"], "age": ["neutral"]},
    {"id": "Passenger car", "title": "Легковая машина", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Microlax supply", "title": "Запас Микролакса", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Antiviral stock", "title": "Запас противовирусных", "gender": "neutral", "roles": ["medical"], "age": ["neutral"]},
    {"id": "Firewood and an axe", "title": "Дрова и топор", "gender": "neutral", "roles": ["scout"], "age": ["neutral"]},
    {"id": "Fishing rod and tackle", "title": "Удочка и снасти", "gender": "neutral", "roles": ["survival"], "age": ["neutral"]},
    {"id": "An Encyclopedia of Everything in 3 Volumes", "title": "Энциклопедия обо всем в 3 томах", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Guitar", "title": "Гитара", "gender": "neutral", "roles": ["social"], "age": ["neutral"]},
    {"id": "The Hive and the Bees", "title": "Улей и пчелы", "gender": "neutral", "roles": ["survival"], "age": ["neutral"]},
    {"id": "Collection of knives and scissors", "title": "Коллекция ножей и ножниц", "gender": "neutral", "roles": ["military"], "age": ["neutral"]},
    {"id": "A large, comfortable sofa", "title": "Комфортабельный большой диван", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Ropes and crates of soap", "title": "Веревки и ящики с мылом", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "A pistol and a supply of bullets", "title": "Пистолет и запас пуль", "gender": "neutral", "roles": ["military"], "age": ["neutral"]},
    {"id": "3 walkie-talkies and batteries", "title": "3 рации и батарейки", "gender": "neutral", "roles": ["scout", "military"], "age": ["neutral"]},
    {"id": "Compass and map of the area", "title": "Компас и карта местности", "gender": "neutral", "roles": ["scout"], "age": ["neutral"]},
    {"id": "Fruit tree saplings", "title": "Саженцы фруктовых деревьев", "gender": "neutral", "roles": ["survival"], "age": ["neutral"]},
    {"id": "A supply of antidepressants and tranquilizers", "title": "Запас антидепрессантов и транквилизаторов", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Circus bear", "title": "Цирковой медведь", "gender": "neutral", "roles": ["social"], "age": ["neutral"]},
    {"id": "Radio", "title": "Радио", "gender": "neutral", "roles": ["engineering", "scout", "craft"], "age": ["neutral"]},
    {"id": "Cases of premium alcohol", "title": "Ящики с элитным алкоголем", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Toilet paper and canned goods", "title": "Туалетная бумага и консервы", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Blankets and a portable oil-filled radiator", "title": "Одеяла и масляный переносной радиатор", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "House cat", "title": "Домашний котик", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Trained police dog (young)", "title": "Дрессированная полицейская собака (молодая)", "gender": "neutral", "roles": ["military"], "age": ["neutral"]},
    {"id": "Water filters", "title": "Фильтры для воды", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "3 construction lights and batteries", "title": "3 строительных фонаря и батарейки", "gender": "neutral", "roles": ["craft"], "age": ["neutral"]},
    {"id": "Camcorder", "title": "Видеокамера", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Spices and seasonings", "title": "Специи и приправы", "gender": "neutral", "roles": ["survival"], "age": ["neutral"]},
    {"id": "Medicinal herbs and roots", "title": "Лечебные травы и корешки", "gender": "neutral", "roles": ["magic"], "age": ["neutral"]},
    {"id": "Powerful gaming computer", "title": "Мощный игровой компьютер", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Flash drives with movies", "title": "Флешки с фильмами", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Fabrics, needles, and threads", "title": "Ткани, иголки и нитки", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "An SUV with a trunk full of money", "title": "Внедорожник с полным денег багажником", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Dildo", "title": "Дилдо", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "A supply of AIDS medication", "title": "Запас таблеток от СПИДа", "gender": "neutral", "roles": ["medical"], "age": ["neutral"]},
    {"id": "Inhaler", "title": "Ингалятор", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "A suitcase full of drugs", "title": "Чемодан с наркотиками", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Drone", "title": "Дрон", "gender": "neutral", "roles": ["scout"], "age": ["neutral"]},
    {"id": "A supply of antibiotics and painkillers", "title": "Запас антибиотиков и обезболивающих", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Gasoline canisters", "title": "Канистры с бензином", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "A collection of traps and poisons", "title": "Набор капканов и ядов", "gender": "neutral", "roles": ["survival"], "age": ["neutral"]},
	{"id": "Hookah and hookah kit", "title": "Кальян и набор кальянщика", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
]


FACT = [
    {"id": "Survival Club Leader", "title": "Лидер клуба по выживанию", "gender": "neutral", "roles": ["scout"], "age": ["middle"]},
    {"id": "Expelled from the survival club", "title": "Исключили из клуба по выживанию", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Employee of the Year", "title": "Работник года", "gender": "neutral", "roles": ["engineering", "medical"], "age": ["neutral"]},
    {"id": "Hasn't been working for the last 5 years", "title": "Не работает последние 5 лет", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Built this bunker", "title": "Построил этот бункер", "gender": "neutral", "roles": ["craft"], "age": ["neutral"]},
    {"id": "Doesn't know how to swim", "title": "Не умеет плавать", "gender": "neutral", "roles": ["engineering", "social", "craft", "medical"], "age": ["neutral"]},
    {"id": "He knows how to make a campfire out of anything", "title": "Умеет сделать костер из чего угодно", "gender": "neutral", "roles": ["scout"], "age": ["neutral"]},
    {"id": "Gay", "title": "Гей", "gender": "male", "roles": ["neutral"], "age": ["middle"]},
    {"id": "Lesbian", "title": "Лесбиянка", "gender": "female", "roles": ["neutral"], "age": ["middle"]},
    {"id": "Knows how to make a water filter", "title": "Знает как сделать фильтр для воды", "gender": "neutral", "roles": ["scout"], "age": ["neutral"]},
    {"id": "Doesn't know the local language", "title": "Не знает местного языка", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Completed a first aid course", "title": "Прошел курсы по первой медицинской помощи", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "He spent 5 years in prison for taking a bribe", "title": "Сидел в тюрьме 5 лет за взятку", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Winner of a local swimming tournament", "title": "Победитель местного турнира по плаванию", "gender": "neutral", "roles": ["scout"], "age": ["neutral"]},
    {"id": "Returned from the epicenter of events", "title": "Вернулся/-лась из эпицентра событий", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Has been unable to conceive for a long time", "title": "Долгое время не может забеременеть", "gender": "female", "roles": ["neutral"], "age": ["middle"]},
    {"id": "Knows the area like the back of his hand", "title": "Знает местность как свои пять пальцев", "gender": "neutral", "roles": ["scout"], "age": ["neutral"]},
    {"id": "Can make something delicious out of anything", "title": "Вкусно готовит из чего угодно", "gender": "neutral", "roles": ["survival"], "age": ["neutral"]},
    {"id": "A robot pretending to be a human", "title": "Робот, притворяющийся человеком", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Vampire (requires animal or human blood)", "title": "Вампир (нужна кровь животных или людей)", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Came with a healthy five-year-old child", "title": "Пришел/-а с пятилетним  здоровым ребенком", "gender": "neutral", "roles": ["neutral"], "age": ["middle"]},
    {"id": "Murderous Maniac", "title": "Маньяк-убийца", "gender": "male", "roles": ["neutral"], "age": ["middle", "old"]},
    {"id": "Studied at medical university for two years, then dropped out", "title": "Учился/-ась 2 курса в медицинском университете, бросил/-а", "gender": "neutral", "roles": ["neutral"], "age": ["middle", "old"]},
    {"id": "Shooting championship winner", "title": "Победитель чемпионата по стрельбе", "gender": "neutral", "roles": ["military"], "age": ["neutral"]},
    {"id": "Wears thongs", "title": "Носит стринги", "gender": "male", "roles": ["scout"], "age": ["neutral"]},
    {"id": "Took a two-week psychology course", "title": "Проходил/-а двухнедельные курсы по психологии", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "The life of the party and a joker", "title": "Душа компании и шутник", "gender": "male", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "He knows classified information regarding the catastrophe", "title": "Знает секретные материалы по поводу катастрофы", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Knows how to deliver babies", "title": "Умеет принимать роды", "gender": "neutral", "roles": ["medical"], "age": ["neutral"]},
    {"id": "Topographical cretinism", "title": "Топографический кретинизм", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"]},
    {"id": "Virgin", "title": "Девственник", "gender": "male", "roles": ["engineering"], "age": ["middle"]},
    {"id": "Knows the 10 most popular languages", "title": "Знает 10 самых популярных языков", "gender": "neutral", "roles": ["social"], "age": ["neutral"]},
]


SPECIAL = [
    {"id": "Leader", "title": "Лидер", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"], "description": "Твой голос считается за 2 всегда. Твой титул: лидер."},
    {"id": "Thrifty", "title": "Запасливый", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"], "description": "Ты получаешь дополнительную карту багажа. Твой титул: запасливый."},
    {"id": "A multifaceted personality", "title": "Разносторонняя личность", "gender": "neutral", "roles": ["neutral"], "age": ["middle"], "description": "Ты получаешь дополнительную карту хобби. Твой титул: разносторонняя личность."},
    {"id": "Multidisciplinary specialist", "title": "Многопрофильный специалист", "gender": "neutral", "roles": ["neutral"], "age": ["old"], "description": "Ты получаешь дополнительную карту профессии. Твой титул: многопрофильный специалист."},
    {"id": "Weak genetics", "title": "Слабая генетика", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"], "description": "Ты получаешь дополнительную карту болезни. Твой титул: слабая генетика."},
    {"id": "Weak psyche", "title": "Слабая психика", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"], "description": "Ты получаешь дополнительную карту психики. Твой титул: слабая психика."},
    {"id": "Narrator", "title": "Рассказчик", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"], "description": "Ты получаешь дополнительную карту факта. Твой титул: рассказчик."},
    {"id": "Family Ties", "title": "Семейные узы", "gender": "male", "roles": ["neutral"], "age": ["neutral"], "description": "Ты женат на рандомном игроке женского пола. Вы не можете голосовать друг против друга. Твой титул: женат. Титул игрока: замужем."},
    {"id": "Misogynist", "title": "Женоненавистник", "gender": "male", "roles": ["neutral"], "age": ["neutral"], "description": "Ты можешь голосовать только против кандидатов женского пола. Твой титул: женоненавистник."},
    {"id": "Man-hater", "title": "Мужененавистница", "gender": "female", "roles": ["neutral"], "age": ["neutral"], "description": "Ты можешь голосовать только против кандидатов мужского пола. Твой титул: мужененавистница."},
    {"id": "Physically healthy", "title": "Физически здоровый", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"], "description": "Твоя карта здоровья аннулируется. Твой титул: физически здоровый."},
    {"id": "Mentally healthy", "title": "Психически здоровый", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"], "description": "Твоя карта психики аннулируется. Твой титул: психически здоровый."},
    {"id": "Pregnant", "title": "Беременная", "gender": "female", "roles": ["neutral"], "age": ["young", "middle"], "description": "Твой титул: беременная."},
    {"id": "Keeper of Supplies", "title": "Хранитель запасов", "gender": "neutral", "roles": ["neutral"], "age": ["neutral"], "description": "Тебе получаешь дополнительную карту багажа - ключи. Эти ключи открывают бронебойную тайную комнату с запасом еды, воды, кофе, сахара, сигарет с запасом на год. Твой титул: хранитель запасов]."},
]


ACTION = [
    {"id": "Fertilizer", "title": "Осемeнитель", "gender": "male", "age":["middle"], "description": "От тебя стала беременной любой игрок женского пола. Твой титул: осеменитель. Титул игрока: беременна."},
    {"id": "Gossip", "title": "Сплетник", "age": ["neutral"], "description": "Ты принудительно раскрываешь нераскрытую карту факта у любого игрока. Твой титул: сплетник."},
    {"id": "Thief", "title": "Вор", "age": ["neutral"], "description": "Ты забираешь нераскрытую карту багажа любого игрока. Твой титул: вор."},
    {"id": "Hot-tempered", "title": "Вспыльчивый", "roles": ["neutral"], "description": "Ты ломаешь руку любому игроку, который проголосовал против тебя. Твой титул: вспыльчивый."},
    {"id": "A therapeutic person", "title": "Психолог", "roles": ["neutral"], "description": "Ты аннулируешь карту психики у любого игрока. Твой титул: психолог."},
    {"id": "An exchange? An exchange.", "title": "Мена? Мена.", "age": ["neutral"], "description": "Ты забираешь раскрытый багаж любого игрока взамен на сигаретку."},
    {"id": "A Second Chance", "title": "Второй шанс", "roles": ["neutral"], "description": "Ты аннулируешь все голоса против себя, если по результатам голосования ты должен выбыть."},
    {"id": "Healing Powers", "title": "Целитель", "roles": ["magic"], "description": "Ты аннулируешь карту здоровья у любого игрока. Твой титул: целитель."},
    {"id": "Fake diploma", "title": "Поддельный диплом", "roles": ["neutral"], "description": "Ты заменяешь раскрытую профессию у любого игрока на рандомную. Титул игрока: лжец."},
    {"id": "A weighty argument", "title": "Весомый аргумент", "roles": ["neutral"], "description": "Ты решаешь, кто будет изгнан в голосовании на выбывание (эквивалентно 100 голосам)."},
    {"id": "Buddy", "title": "Приятель", "roles": ["neutral"], "description": "Ты делишься своей картой хобби с другим игроком. У вас теперь общие интересы. Твой титул: приятель."},
    {"id": "Please remain silent", "title": "Просьба помолчать", "roles": ["neutral"], "description": "Ты аннулируешь голоса любого игрока в текущем голосовании."},
    {"id": "I can do that too", "title": "Я тоже так умею", "roles": ["neutral"], "description": "Ты повторяешь действие игрока, произошедшее в текущем голосовании (Рубик)."},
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

# Описания ролей — в порядке приоритета, совпадающем с role_roles.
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
    {"id": "neutral", "description":
        "Помощник — человек, который компенсирует слабые стороны команды."},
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
        "required_roles": plague1_required_roles,
        "goals": plague1_goals,
        # порядок = порядок приоритета в required_roles
        "role_tags": ["medical", "engineering", "survival", "scout", "social", "military"],
    },
]



"""
Правила игры:

В игре существуют следующие типы карт:
Профессия
Биология - пол и возраст
Багаж
Хобби
Психика - фобия или зависимость
Факт
Статус - автоматически раскрывается сама в первом раунде, показывает статус игрока (физический, социальный, личностный) 
	и накладывает особенности игры. 
	Игрок может иметь несколько статусов и получить дополнительные статусы через свои или чужие активные действия.
Действие - дополнительная карта, которая раскрывается не во время раунда, а во время голосования. 
Можно применить только 1 раз или не применять вовсе. Может сложиться ситуация, когда карту будет невозможно применить.


Ход игры:
Игроки знакомятся с катастрофой, которая состоит из общего описания, описания бункера, необходимых ролей и задач команды, и со своими картами.
Как только игроки подтвреждают свою готовность, начинается первый раунд.
В каждом раунде люди в порядке, предписанном на панели, должны раскрыть карту/-ы за 1 минуту и рассказать, чем вы полезны для бункера на основании ваших раскрытых карт.
В первом раунде игроки раскрывают 2 карты на выбор и автоматически раскрывается карта статуса.
В следующих раундах игроки раскрывают 1 карту на выбор.
После стадии раскрытия следует стадия голосования.
Игроки уже без таймера могут обсудить свои решения, голосовать против игрока/-ов, использовать карты действий.
Как только игроки проголосовали и использовали или отклонили карты действий, стартует следующий раунд.
Всего раундов 4 при любом количестве игроков.
"""
