from app import create_app, db
from app.models.models import User, Plant, Disease

app = create_app()

with app.app_context():
    db.create_all()

    if not User.query.filter_by(email='admin@plantguard.com').first():
        admin = User(username='admin', email='admin@plantguard.com', role='admin', full_name='System Admin')
        admin.set_password('admin123')
        db.session.add(admin)

    if not User.query.filter_by(email='expert@plantguard.com').first():
        expert = User(username='expert1', email='expert@plantguard.com', role='expert', full_name='Dr. Agricultural Expert')
        expert.set_password('expert123')
        db.session.add(expert)

    plants_data = [
        {'name': 'Apple',      'scientific_name': 'Malus domestica',           'description': 'A popular deciduous fruit tree.'},
        {'name': 'Blueberry',  'scientific_name': 'Vaccinium corymbosum',       'description': 'A small fruit shrub.'},
        {'name': 'Cherry',     'scientific_name': 'Prunus avium',               'description': 'A stone fruit tree.'},
        {'name': 'Corn',       'scientific_name': 'Zea mays',                   'description': 'A major cereal grain crop.'},
        {'name': 'Grape',      'scientific_name': 'Vitis vinifera',             'description': 'A fruit vine crop.'},
        {'name': 'Orange',     'scientific_name': 'Citrus sinensis',            'description': 'A citrus fruit tree.'},
        {'name': 'Peach',      'scientific_name': 'Prunus persica',             'description': 'A stone fruit tree.'},
        {'name': 'Pepper',     'scientific_name': 'Capsicum annuum',            'description': 'A spice and vegetable crop.'},
        {'name': 'Potato',     'scientific_name': 'Solanum tuberosum',          'description': 'A staple root vegetable crop.'},
        {'name': 'Raspberry',  'scientific_name': 'Rubus idaeus',               'description': 'A small berry shrub.'},
        {'name': 'Soybean',    'scientific_name': 'Glycine max',                'description': 'A legume crop.'},
        {'name': 'Squash',     'scientific_name': 'Cucurbita pepo',             'description': 'A gourd vegetable crop.'},
        {'name': 'Strawberry', 'scientific_name': 'Fragaria ananassa',          'description': 'A small fruit plant.'},
        {'name': 'Tomato',     'scientific_name': 'Solanum lycopersicum',       'description': 'A widely grown vegetable crop.'},
    ]

    for p in plants_data:
        if not Plant.query.filter_by(name=p['name']).first():
            db.session.add(Plant(**p))
    db.session.commit()

    def get(name):
        return Plant.query.filter_by(name=name).first()

    diseases_data = [
        # Apple
        {'plant': 'Apple', 'name': 'Apple Scab', 'model_label': 'Apple___Apple_scab', 'severity': 'medium',
         'description': 'A fungal disease causing scabby lesions on leaves and fruit.',
         'symptoms': 'Olive-green to brown scabby spots on leaves and fruit surface. Leaves may curl and drop early.',
         'causes': 'Caused by Venturia inaequalis fungus. Spreads in cool, wet spring weather.',
         'treatment': 'Apply fungicides (captan or myclobutanil) at bud break. Remove fallen leaves.',
         'prevention': 'Plant resistant varieties, prune for air circulation, rake and destroy fallen leaves.'},
        {'plant': 'Apple', 'name': 'Black Rot', 'model_label': 'Apple___Black_rot', 'severity': 'high',
         'description': 'A fungal disease affecting fruit, leaves, and bark of apple trees.',
         'symptoms': 'Purple spots on leaves, rotting fruit with black concentric rings, cankers on branches.',
         'causes': 'Caused by Botryosphaeria obtusa. Enters through wounds and dead wood.',
         'treatment': 'Remove mummified fruit and dead wood. Apply copper-based fungicides.',
         'prevention': 'Prune dead branches, avoid wounding trees, maintain tree vigor.'},
        {'plant': 'Apple', 'name': 'Cedar Apple Rust', 'model_label': 'Apple___Cedar_apple_rust', 'severity': 'medium',
         'description': 'A fungal disease requiring both apple and cedar/juniper trees to complete its life cycle.',
         'symptoms': 'Bright orange-yellow spots on upper leaf surface, tube-like structures on leaf undersides.',
         'causes': 'Caused by Gymnosporangium juniperi-virginianae. Spores spread from nearby cedar trees.',
         'treatment': 'Apply fungicides (myclobutanil) from pink bud stage through cover sprays.',
         'prevention': 'Remove nearby cedar/juniper trees, plant resistant apple varieties.'},
        {'plant': 'Apple', 'name': 'Healthy', 'model_label': 'Apple___healthy', 'severity': 'low',
         'description': 'The apple plant appears healthy with no signs of disease.',
         'symptoms': 'No visible symptoms. Leaves are green and vibrant.',
         'causes': 'N/A', 'treatment': 'No treatment needed.', 'prevention': 'Maintain good agricultural practices.'},

        # Blueberry
        {'plant': 'Blueberry', 'name': 'Healthy', 'model_label': 'Blueberry___healthy', 'severity': 'low',
         'description': 'The blueberry plant appears healthy.',
         'symptoms': 'No visible symptoms.', 'causes': 'N/A',
         'treatment': 'No treatment needed.', 'prevention': 'Maintain proper soil pH (4.5-5.5) and drainage.'},

        # Cherry
        {'plant': 'Cherry', 'name': 'Powdery Mildew', 'model_label': 'Cherry_(including_sour)___Powdery_mildew', 'severity': 'medium',
         'description': 'A fungal disease causing white powdery coating on leaves.',
         'symptoms': 'White powdery patches on young leaves and shoots. Leaves may curl and distort.',
         'causes': 'Caused by Podosphaera clandestina. Favored by warm days and cool nights.',
         'treatment': 'Apply sulfur-based or potassium bicarbonate fungicides.',
         'prevention': 'Prune for air circulation, avoid excess nitrogen fertilizer.'},
        {'plant': 'Cherry', 'name': 'Healthy', 'model_label': 'Cherry_(including_sour)___healthy', 'severity': 'low',
         'description': 'The cherry plant appears healthy.',
         'symptoms': 'No visible symptoms.', 'causes': 'N/A',
         'treatment': 'No treatment needed.', 'prevention': 'Regular pruning and proper irrigation.'},

        # Corn
        {'plant': 'Corn', 'name': 'Cercospora Leaf Spot / Gray Leaf Spot', 'model_label': 'Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot', 'severity': 'high',
         'description': 'A fungal disease causing rectangular gray lesions on corn leaves.',
         'symptoms': 'Long, narrow, rectangular gray to tan lesions running parallel to leaf veins.',
         'causes': 'Caused by Cercospora zeae-maydis. Favored by warm, humid conditions with heavy dew.',
         'treatment': 'Apply foliar fungicides (strobilurins or triazoles) at early disease onset.',
         'prevention': 'Plant resistant hybrids, rotate crops, till crop residue.'},
        {'plant': 'Corn', 'name': 'Common Rust', 'model_label': 'Corn_(maize)___Common_rust_', 'severity': 'medium',
         'description': 'A fungal disease producing rust-colored pustules on corn leaves.',
         'symptoms': 'Small, oval, brick-red to brown pustules scattered on both leaf surfaces.',
         'causes': 'Caused by Puccinia sorghi. Spores spread by wind from tropical regions.',
         'treatment': 'Apply fungicides if infection is severe before tasseling.',
         'prevention': 'Plant resistant hybrids, early planting to avoid peak spore periods.'},
        {'plant': 'Corn', 'name': 'Northern Leaf Blight', 'model_label': 'Corn_(maize)___Northern_Leaf_Blight', 'severity': 'high',
         'description': 'A fungal disease causing large cigar-shaped lesions on corn leaves.',
         'symptoms': 'Long, elliptical, grayish-green to tan lesions (1-6 inches) on leaves.',
         'causes': 'Caused by Exserohilum turcicum. Favored by moderate temperatures and high humidity.',
         'treatment': 'Apply fungicides at early disease detection, especially before tasseling.',
         'prevention': 'Plant resistant hybrids, crop rotation, deep tillage of crop debris.'},
        {'plant': 'Corn', 'name': 'Healthy', 'model_label': 'Corn_(maize)___healthy', 'severity': 'low',
         'description': 'The corn plant appears healthy.',
         'symptoms': 'No visible symptoms.', 'causes': 'N/A',
         'treatment': 'No treatment needed.', 'prevention': 'Balanced fertilization and proper spacing.'},

        # Grape
        {'plant': 'Grape', 'name': 'Black Rot', 'model_label': 'Grape___Black_rot', 'severity': 'high',
         'description': 'A fungal disease that destroys grape berries and infects leaves.',
         'symptoms': 'Brown circular spots on leaves with dark borders. Berries shrivel into black mummies.',
         'causes': 'Caused by Guignardia bidwellii. Spreads in warm, wet weather.',
         'treatment': 'Apply fungicides (myclobutanil or mancozeb) from bud break through veraison.',
         'prevention': 'Remove mummified berries, prune for air circulation, avoid overhead irrigation.'},
        {'plant': 'Grape', 'name': 'Esca (Black Measles)', 'model_label': 'Grape___Esca_(Black_Measles)', 'severity': 'high',
         'description': 'A complex fungal disease causing internal wood decay and leaf symptoms.',
         'symptoms': 'Tiger-stripe pattern on leaves, dark spots on berries, internal wood discoloration.',
         'causes': 'Caused by multiple fungi including Phaeomoniella chlamydospora.',
         'treatment': 'No effective chemical cure. Remove and destroy infected wood.',
         'prevention': 'Avoid large pruning wounds, apply wound sealants, use clean pruning tools.'},
        {'plant': 'Grape', 'name': 'Leaf Blight', 'model_label': 'Grape___Leaf_blight_(Isariopsis_Leaf_Spot)', 'severity': 'medium',
         'description': 'A fungal disease causing dark spots and blight on grape leaves.',
         'symptoms': 'Dark brown irregular spots on leaves, often with yellow halos. Premature leaf drop.',
         'causes': 'Caused by Pseudocercospora vitis. Favored by warm, humid conditions.',
         'treatment': 'Apply copper-based fungicides or mancozeb.',
         'prevention': 'Improve canopy air circulation, avoid wetting foliage.'},
        {'plant': 'Grape', 'name': 'Healthy', 'model_label': 'Grape___healthy', 'severity': 'low',
         'description': 'The grape plant appears healthy.',
         'symptoms': 'No visible symptoms.', 'causes': 'N/A',
         'treatment': 'No treatment needed.', 'prevention': 'Regular pruning and canopy management.'},

        # Orange
        {'plant': 'Orange', 'name': 'Huanglongbing (Citrus Greening)', 'model_label': 'Orange___Haunglongbing_(Citrus_greening)', 'severity': 'high',
         'description': 'A devastating bacterial disease with no known cure.',
         'symptoms': 'Yellow mottling on leaves (asymmetric), small lopsided bitter fruit, twig dieback.',
         'causes': 'Caused by Candidatus Liberibacter bacteria, spread by Asian citrus psyllid insect.',
         'treatment': 'No cure. Remove and destroy infected trees to prevent spread.',
         'prevention': 'Control psyllid populations with insecticides, use certified disease-free nursery stock.'},

        # Peach
        {'plant': 'Peach', 'name': 'Bacterial Spot', 'model_label': 'Peach___Bacterial_spot', 'severity': 'medium',
         'description': 'A bacterial disease causing spots on leaves and fruit.',
         'symptoms': 'Small, water-soaked spots on leaves that turn brown with yellow halos. Fruit cracking.',
         'causes': 'Caused by Xanthomonas arboricola pv. pruni. Spreads in warm, wet, windy conditions.',
         'treatment': 'Apply copper-based bactericides during dormancy and early season.',
         'prevention': 'Plant resistant varieties, avoid overhead irrigation, prune for air circulation.'},
        {'plant': 'Peach', 'name': 'Healthy', 'model_label': 'Peach___healthy', 'severity': 'low',
         'description': 'The peach plant appears healthy.',
         'symptoms': 'No visible symptoms.', 'causes': 'N/A',
         'treatment': 'No treatment needed.', 'prevention': 'Regular pruning and proper fertilization.'},

        # Pepper
        {'plant': 'Pepper', 'name': 'Bacterial Spot', 'model_label': 'Pepper,_bell___Bacterial_spot', 'severity': 'medium',
         'description': 'A bacterial disease causing spots on pepper leaves and fruit.',
         'symptoms': 'Small, water-soaked spots on leaves turning brown with yellow margins. Fruit lesions.',
         'causes': 'Caused by Xanthomonas campestris. Spreads through rain splash and infected seed.',
         'treatment': 'Apply copper-based bactericides. Remove infected plant material.',
         'prevention': 'Use certified disease-free seed, avoid overhead watering, crop rotation.'},
        {'plant': 'Pepper', 'name': 'Healthy', 'model_label': 'Pepper,_bell___healthy', 'severity': 'low',
         'description': 'The pepper plant appears healthy.',
         'symptoms': 'No visible symptoms.', 'causes': 'N/A',
         'treatment': 'No treatment needed.', 'prevention': 'Proper spacing and balanced fertilization.'},

        # Potato
        {'plant': 'Potato', 'name': 'Early Blight', 'model_label': 'Potato___Early_blight', 'severity': 'medium',
         'description': 'A fungal disease causing dark spots with concentric rings on potato leaves.',
         'symptoms': 'Dark brown spots with concentric rings (target-board pattern) on older leaves.',
         'causes': 'Caused by Alternaria solani. Favored by warm temperatures and high humidity.',
         'treatment': 'Apply fungicides (chlorothalonil or mancozeb). Remove infected leaves.',
         'prevention': 'Crop rotation, use certified seed, avoid overhead irrigation.'},
        {'plant': 'Potato', 'name': 'Late Blight', 'model_label': 'Potato___Late_blight', 'severity': 'high',
         'description': 'A devastating disease that caused the Irish Potato Famine.',
         'symptoms': 'Water-soaked lesions on leaves, white mold on undersides, rapid plant collapse.',
         'causes': 'Caused by Phytophthora infestans. Spreads rapidly in cool, wet weather.',
         'treatment': 'Apply fungicides (metalaxyl or chlorothalonil). Destroy infected plants.',
         'prevention': 'Use certified disease-free seed, plant resistant varieties, improve drainage.'},
        {'plant': 'Potato', 'name': 'Healthy', 'model_label': 'Potato___healthy', 'severity': 'low',
         'description': 'The potato plant appears healthy.',
         'symptoms': 'No visible symptoms.', 'causes': 'N/A',
         'treatment': 'No treatment needed.', 'prevention': 'Use certified seed potatoes and proper hilling.'},

        # Raspberry
        {'plant': 'Raspberry', 'name': 'Healthy', 'model_label': 'Raspberry___healthy', 'severity': 'low',
         'description': 'The raspberry plant appears healthy.',
         'symptoms': 'No visible symptoms.', 'causes': 'N/A',
         'treatment': 'No treatment needed.', 'prevention': 'Annual pruning of old canes and proper trellising.'},

        # Soybean
        {'plant': 'Soybean', 'name': 'Healthy', 'model_label': 'Soybean___healthy', 'severity': 'low',
         'description': 'The soybean plant appears healthy.',
         'symptoms': 'No visible symptoms.', 'causes': 'N/A',
         'treatment': 'No treatment needed.', 'prevention': 'Crop rotation and proper plant spacing.'},

        # Squash
        {'plant': 'Squash', 'name': 'Powdery Mildew', 'model_label': 'Squash___Powdery_mildew', 'severity': 'medium',
         'description': 'A fungal disease causing white powdery coating on squash leaves.',
         'symptoms': 'White powdery spots on upper leaf surfaces, yellowing and browning of affected leaves.',
         'causes': 'Caused by Podosphaera xanthii. Favored by warm dry days and cool nights.',
         'treatment': 'Apply potassium bicarbonate, neem oil, or sulfur-based fungicides.',
         'prevention': 'Plant resistant varieties, ensure good air circulation, avoid overhead watering.'},

        # Strawberry
        {'plant': 'Strawberry', 'name': 'Leaf Scorch', 'model_label': 'Strawberry___Leaf_scorch', 'severity': 'medium',
         'description': 'A fungal disease causing purple spots and leaf scorch on strawberry plants.',
         'symptoms': 'Small, dark purple spots on leaves that enlarge and cause leaf edges to appear scorched.',
         'causes': 'Caused by Diplocarpon earlianum. Spreads in warm, wet conditions.',
         'treatment': 'Apply fungicides (captan or myclobutanil). Remove infected leaves.',
         'prevention': 'Avoid overhead irrigation, remove old leaves after harvest, plant resistant varieties.'},
        {'plant': 'Strawberry', 'name': 'Healthy', 'model_label': 'Strawberry___healthy', 'severity': 'low',
         'description': 'The strawberry plant appears healthy.',
         'symptoms': 'No visible symptoms.', 'causes': 'N/A',
         'treatment': 'No treatment needed.', 'prevention': 'Proper mulching and runner management.'},

        # Tomato
        {'plant': 'Tomato', 'name': 'Bacterial Spot', 'model_label': 'Tomato___Bacterial_spot', 'severity': 'medium',
         'description': 'A bacterial disease causing spots on tomato leaves, stems, and fruit.',
         'symptoms': 'Small, water-soaked spots on leaves turning brown with yellow halos. Raised scabby fruit spots.',
         'causes': 'Caused by Xanthomonas species. Spreads through rain splash and infected transplants.',
         'treatment': 'Apply copper-based bactericides. Remove infected plant debris.',
         'prevention': 'Use certified disease-free seed, avoid overhead watering, crop rotation.'},
        {'plant': 'Tomato', 'name': 'Early Blight', 'model_label': 'Tomato___Early_blight', 'severity': 'medium',
         'description': 'A fungal disease causing dark spots with concentric rings on tomato leaves.',
         'symptoms': 'Dark brown spots with concentric rings on older leaves. Yellowing around spots. Defoliation.',
         'causes': 'Caused by Alternaria solani. Favored by warm, humid conditions.',
         'treatment': 'Apply copper-based fungicides. Remove infected leaves immediately.',
         'prevention': 'Rotate crops, avoid overhead watering, use disease-resistant varieties.'},
        {'plant': 'Tomato', 'name': 'Late Blight', 'model_label': 'Tomato___Late_blight', 'severity': 'high',
         'description': 'A serious disease that can destroy entire tomato crops rapidly.',
         'symptoms': 'Water-soaked lesions on leaves, white mold on undersides, brown stem lesions.',
         'causes': 'Caused by Phytophthora infestans. Spreads rapidly in cool, wet weather.',
         'treatment': 'Apply fungicides containing chlorothalonil or mancozeb. Destroy infected plants.',
         'prevention': 'Plant certified disease-free seeds, improve air circulation, avoid wet foliage.'},
        {'plant': 'Tomato', 'name': 'Leaf Mold', 'model_label': 'Tomato___Leaf_Mold', 'severity': 'medium',
         'description': 'A fungal disease causing mold growth on tomato leaves in humid conditions.',
         'symptoms': 'Pale green to yellow spots on upper leaf surface, olive-green to gray mold on undersides.',
         'causes': 'Caused by Passalora fulva. Thrives in high humidity (above 85%) and moderate temperatures.',
         'treatment': 'Improve ventilation, apply fungicides (chlorothalonil or mancozeb).',
         'prevention': 'Reduce humidity in greenhouses, avoid overhead watering, plant resistant varieties.'},
        {'plant': 'Tomato', 'name': 'Septoria Leaf Spot', 'model_label': 'Tomato___Septoria_leaf_spot', 'severity': 'medium',
         'description': 'A fungal disease causing numerous small spots on tomato leaves.',
         'symptoms': 'Small circular spots with dark borders and light gray centers, often with dark specks inside.',
         'causes': 'Caused by Septoria lycopersici. Spreads by rain splash in warm, wet weather.',
         'treatment': 'Apply fungicides (chlorothalonil or copper). Remove infected lower leaves.',
         'prevention': 'Mulch around plants, avoid overhead watering, crop rotation.'},
        {'plant': 'Tomato', 'name': 'Spider Mites / Two-spotted Spider Mite', 'model_label': 'Tomato___Spider_mites Two-spotted_spider_mite', 'severity': 'medium',
         'description': 'A pest infestation causing stippling and bronzing of tomato leaves.',
         'symptoms': 'Tiny yellow or white stippling on leaves, bronze discoloration, fine webbing on undersides.',
         'causes': 'Caused by Tetranychus urticae mites. Favored by hot, dry conditions.',
         'treatment': 'Apply miticides or insecticidal soap. Spray water on undersides of leaves.',
         'prevention': 'Maintain adequate moisture, avoid dusty conditions, encourage natural predators.'},
        {'plant': 'Tomato', 'name': 'Target Spot', 'model_label': 'Tomato___Target_Spot', 'severity': 'medium',
         'description': 'A fungal disease causing target-like spots on tomato leaves and fruit.',
         'symptoms': 'Brown spots with concentric rings on leaves and fruit. Premature defoliation.',
         'causes': 'Caused by Corynespora cassiicola. Favored by warm, humid conditions.',
         'treatment': 'Apply fungicides (azoxystrobin or chlorothalonil).',
         'prevention': 'Improve air circulation, avoid overhead irrigation, remove crop debris.'},
        {'plant': 'Tomato', 'name': 'Yellow Leaf Curl Virus', 'model_label': 'Tomato___Tomato_Yellow_Leaf_Curl_Virus', 'severity': 'high',
         'description': 'A viral disease transmitted by whiteflies causing severe yield loss.',
         'symptoms': 'Upward curling and yellowing of leaves, stunted growth, flower drop, reduced fruit set.',
         'causes': 'Caused by Tomato yellow leaf curl virus (TYLCV), transmitted by Bemisia tabaci whitefly.',
         'treatment': 'No cure. Remove and destroy infected plants. Control whitefly populations.',
         'prevention': 'Use reflective mulches, insect-proof nets, plant resistant varieties, control whiteflies.'},
        {'plant': 'Tomato', 'name': 'Mosaic Virus', 'model_label': 'Tomato___Tomato_mosaic_virus', 'severity': 'high',
         'description': 'A viral disease causing mosaic patterns and distortion on tomato leaves.',
         'symptoms': 'Light and dark green mosaic pattern on leaves, leaf distortion, stunted growth.',
         'causes': 'Caused by Tomato mosaic virus (ToMV). Spreads through contact, tools, and infected seed.',
         'treatment': 'No cure. Remove infected plants. Disinfect tools with bleach solution.',
         'prevention': 'Use certified virus-free seed, wash hands before handling plants, control aphids.'},
        {'plant': 'Tomato', 'name': 'Healthy', 'model_label': 'Tomato___healthy', 'severity': 'low',
         'description': 'The tomato plant appears healthy with no signs of disease.',
         'symptoms': 'No visible symptoms. Leaves are green and vibrant.',
         'causes': 'N/A', 'treatment': 'No treatment needed.',
         'prevention': 'Maintain good agricultural practices, regular watering and fertilization.'},
    ]

    for d in diseases_data:
        if not Disease.query.filter_by(model_label=d['model_label']).first():
            plant = get(d['plant'])
            if plant:
                disease = Disease(
                    plant_id=plant.id,
                    name=d['name'],
                    model_label=d['model_label'],
                    severity=d['severity'],
                    description=d['description'],
                    symptoms=d['symptoms'],
                    causes=d['causes'],
                    treatment=d['treatment'],
                    prevention=d['prevention']
                )
                db.session.add(disease)

    db.session.commit()
    print('[OK] All 38 disease classes seeded with full information!')
    print('[OK] Admin: admin@plantguard.com / admin123')
    print('[OK] Expert: expert@plantguard.com / expert123')
