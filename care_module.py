
"""
Plant InformaTree - Disease Information and FAQ Module

Public interface:
    get_disease_info(disease_name) -> dict | None

Accepts exact PlantVillage/MobileNetV2 labels, for example:
    Tomato___Early_blight
    Potato___Late_blight
    Apple___Black_rot
    Tomato___healthy

Also accepts unambiguous human-readable disease names.
"""

DISEASE_DATABASE = {
    "apple|apple scab": {
        "plant_name": "Apple",
        "disease_name": "Apple scab",
        "scientific_cause": "Venturia inaequalis (fungus)",
        "symptoms": [
            "Olive-green to dark irregular spots on leaves.",
            "Infected leaves may yellow and fall early.",
            "Fruit may develop dark, scabby or corky lesions."
        ],
        "causes": [
            "Infection by Venturia inaequalis.",
            "Wet foliage and humid weather favour disease development."
        ],
        "remedies": [
            "Remove fallen infected leaves.",
            "Prune appropriately to improve airflow.",
            "Consult a local horticulture officer about registered treatments."
        ],
        "prevention": [
            "Choose resistant varieties where available.",
            "Maintain an open canopy.",
            "Collect and dispose of fallen leaves."
        ],
        "faqs": [
            {"question": "Can apple scab spread?", "answer": "Yes. Spores from infected leaf litter can infect new foliage during wet conditions."},
            {"question": "Should infected leaves be composted?", "answer": "Follow local green-waste guidance; avoid cool home composting of heavily infected leaves."}
        ]
    },

    "apple|black rot": {
        "plant_name": "Apple",
        "disease_name": "Black rot",
        "scientific_cause": "Botryosphaeria obtusa (fungus)",
        "symptoms": [
            "Round leaf spots with purple margins and tan centres.",
            "Fruit may develop brown concentric rot.",
            "Branches may show sunken or cracked cankers."
        ],
        "causes": ["Fungal infection associated with infected wood and mummified fruit."],
        "remedies": [
            "Remove mummified fruit and diseased branches.",
            "Prune cankered wood to healthy tissue using clean tools.",
            "Seek local orchard-management advice."
        ],
        "prevention": [
            "Remove dead wood and fruit mummies.",
            "Avoid tree stress.",
            "Disinfect pruning tools."
        ],
        "faqs": [
            {"question": "Does black rot affect only fruit?", "answer": "No. It can affect leaves, fruit and branches."}
        ]
    },

    "apple|cedar apple rust": {
        "plant_name": "Apple",
        "disease_name": "Cedar apple rust",
        "scientific_cause": "Gymnosporangium species (fungus)",
        "symptoms": [
            "Yellow-orange leaf spots.",
            "Raised structures may appear underneath leaves.",
            "Fruit may develop rough irregular spots."
        ],
        "causes": ["A rust fungus that alternates between apple and certain juniper hosts."],
        "remedies": [
            "Remove severely affected fallen leaves where practical.",
            "Seek local advice about alternate hosts.",
            "Use treatments only when locally recommended."
        ],
        "prevention": [
            "Select resistant apple varieties where available.",
            "Follow local horticultural guidance."
        ],
        "faqs": [
            {"question": "Does it spread from apple to apple only?", "answer": "No. Its life cycle involves apple and certain juniper relatives."}
        ]
    },

    "cherry|powdery mildew": {
        "plant_name": "Cherry",
        "disease_name": "Powdery mildew",
        "scientific_cause": "Powdery mildew fungi, commonly Podosphaera species",
        "symptoms": [
            "White or grey powder-like growth on leaves.",
            "Leaves may curl or become distorted.",
            "Young growth may become stunted."
        ],
        "causes": ["Fungal infection favoured by humid air and crowded growth."],
        "remedies": [
            "Remove badly affected plant parts.",
            "Improve spacing and airflow.",
            "Avoid excessive nitrogen fertiliser."
        ],
        "prevention": [
            "Provide suitable spacing and sunlight.",
            "Monitor young leaves.",
            "Avoid excessive fertiliser."
        ],
        "faqs": [
            {"question": "Is powdery mildew just dust?", "answer": "No. It is fungal growth that can spread to new leaves."}
        ]
    },

    "corn|cercospora leaf spot": {
        "plant_name": "Corn (maize)",
        "disease_name": "Cercospora leaf spot (gray leaf spot)",
        "scientific_cause": "Cercospora species, including Cercospora zeae-maydis",
        "symptoms": [
            "Long narrow rectangular grey-to-tan lesions.",
            "Lesions may merge and cause large areas of dead leaf tissue."
        ],
        "causes": ["Fungal infection favoured by prolonged leaf wetness and susceptible varieties."],
        "remedies": [
            "Follow locally recommended integrated disease management.",
            "Manage crop residue and rotation according to local guidance.",
            "Consult an agricultural officer before applying fungicides."
        ],
        "prevention": [
            "Use resistant hybrids where available.",
            "Follow crop rotation recommendations.",
            "Scout fields during humid weather."
        ],
        "faqs": [
            {"question": "Is gray leaf spot a nutrient deficiency?", "answer": "It is a fungal disease. Nutrient problems should be checked separately."}
        ]
    },

    "corn|common rust": {
        "plant_name": "Corn (maize)",
        "disease_name": "Common rust",
        "scientific_cause": "Puccinia sorghi (fungus)",
        "symptoms": [
            "Small raised reddish-brown pustules on leaves.",
            "Pustules release rusty spores."
        ],
        "causes": ["Fungal infection spread through airborne spores."],
        "remedies": [
            "Check crop susceptibility with local agricultural guidance.",
            "Ask an extension officer whether treatment is justified."
        ],
        "prevention": [
            "Grow resistant hybrids where available.",
            "Monitor crops during favourable conditions."
        ],
        "faqs": [
            {"question": "Can rust spread between leaves?", "answer": "Yes. Airborne spores can spread the disease."}
        ]
    },

    "corn|northern leaf blight": {
        "plant_name": "Corn (maize)",
        "disease_name": "Northern leaf blight",
        "scientific_cause": "Exserohilum turcicum (fungus)",
        "symptoms": [
            "Long elliptical grey-green to tan lesions.",
            "Lesions can enlarge and merge."
        ],
        "causes": ["Fungal infection favoured by extended humid or wet conditions."],
        "remedies": [
            "Use resistant hybrids where available.",
            "Consult local agricultural officers about field management."
        ],
        "prevention": [
            "Choose resistant hybrids.",
            "Follow local crop rotation and residue-management advice."
        ],
        "faqs": [
            {"question": "Does it affect only old leaves?", "answer": "It can begin on lower leaves and progress to other foliage."}
        ]
    },

    "grape|black rot": {
        "plant_name": "Grape",
        "disease_name": "Black rot",
        "scientific_cause": "Guignardia bidwellii (fungus)",
        "symptoms": [
            "Brown circular leaf lesions.",
            "Berries may turn brown, shrivel and become black mummies."
        ],
        "causes": ["Fungal infection associated with infected berries and plant debris."],
        "remedies": [
            "Remove mummified berries and infected clusters.",
            "Prune to improve airflow.",
            "Follow local grape-production guidance."
        ],
        "prevention": [
            "Remove old fruit mummies.",
            "Maintain an open canopy.",
            "Monitor during wet periods."
        ],
        "faqs": [
            {"question": "Why remove dried black berries?", "answer": "They can carry the pathogen and contribute to future infections."}
        ]
    },

    "grape|esca": {
        "plant_name": "Grape",
        "disease_name": "Esca (black measles)",
        "scientific_cause": "A complex of wood-infecting fungi",
        "symptoms": [
            "Yellow or red patterns between leaf veins.",
            "Berries may develop dark spots.",
            "Vines may decline or wilt."
        ],
        "causes": ["A grapevine trunk disease associated with a complex of fungi."],
        "remedies": [
            "Have suspected vines assessed by a grape specialist.",
            "Follow local pruning and sanitation guidance.",
            "Do not assume a leaf spray will cure infected trunk wood."
        ],
        "prevention": [
            "Use healthy planting material.",
            "Protect pruning wounds according to local guidance.",
            "Remove severely diseased wood as advised."
        ],
        "faqs": [
            {"question": "Can esca be cured with a simple spray?", "answer": "No single spray should be assumed to cure this complex trunk disease."}
        ]
    },

    "grape|leaf blight": {
        "plant_name": "Grape",
        "disease_name": "Leaf blight (Isariopsis leaf spot)",
        "scientific_cause": "Pseudocercospora vitis (fungus)",
        "symptoms": [
            "Brown or dark leaf spots.",
            "Affected leaves may yellow and dry prematurely."
        ],
        "causes": ["Fungal infection favoured by humidity and leaf wetness."],
        "remedies": [
            "Remove heavily affected fallen leaves.",
            "Improve canopy airflow.",
            "Seek local viticulture advice."
        ],
        "prevention": [
            "Keep the vine canopy open.",
            "Monitor leaves during humid weather."
        ],
        "faqs": [
            {"question": "Can leaf blight reduce vine vigour?", "answer": "Severe leaf loss can reduce the plant's ability to produce energy."}
        ]
    },

    "orange|huanglongbing": {
        "plant_name": "Orange",
        "disease_name": "Huanglongbing (citrus greening)",
        "scientific_cause": "Candidatus Liberibacter species (bacterium)",
        "symptoms": [
            "Uneven yellowing or blotchy mottling of leaves.",
            "Fruit may be small or misshapen.",
            "Trees may decline over time."
        ],
        "causes": ["A bacterial disease associated with infected planting material and spread by Asian citrus psyllids."],
        "remedies": [
            "There is no simple home cure.",
            "Contact a local horticulture or plant-health authority.",
            "Do not move suspected infected citrus plants."
        ],
        "prevention": [
            "Use certified disease-free nursery plants.",
            "Monitor for citrus psyllids.",
            "Follow official local management guidance."
        ],
        "faqs": [
            {"question": "Can citrus greening be cured with fertiliser?", "answer": "No. Fertiliser does not eliminate the bacterial infection."}
        ]
    },

    "peach|bacterial spot": {
        "plant_name": "Peach",
        "disease_name": "Bacterial spot",
        "scientific_cause": "Xanthomonas species (bacterium)",
        "symptoms": [
            "Small dark water-soaked leaf spots.",
            "Leaves may become ragged or drop.",
            "Fruit may develop sunken spots."
        ],
        "causes": ["Bacterial infection spread through rain splash and infected plant material."],
        "remedies": [
            "Remove badly affected fallen leaves and fruit.",
            "Avoid working among wet plants.",
            "Seek local extension advice."
        ],
        "prevention": [
            "Use healthy nursery stock.",
            "Maintain airflow.",
            "Sanitise tools."
        ],
        "faqs": [
            {"question": "Is bacterial spot a fungal disease?", "answer": "No. It is caused by bacteria."}
        ]
    },

    "pepper|bacterial spot": {
        "plant_name": "Bell pepper",
        "disease_name": "Bacterial spot",
        "scientific_cause": "Xanthomonas species (bacterium)",
        "symptoms": [
            "Small water-soaked spots that become dark.",
            "Leaf spots may have yellow halos.",
            "Fruit may develop rough or scabby spots."
        ],
        "causes": ["Bacterial infection spread through infected seed, transplants and water splash."],
        "remedies": [
            "Remove badly affected plant debris.",
            "Avoid handling plants when wet.",
            "Use clean seed and transplants."
        ],
        "prevention": [
            "Start with healthy seed.",
            "Rotate crops as locally advised.",
            "Clean tools."
        ],
        "faqs": [
            {"question": "Should I save seeds from an infected pepper?", "answer": "Avoid saving seed from affected plants."}
        ]
    },

    "potato|early blight": {
        "plant_name": "Potato",
        "disease_name": "Early blight",
        "scientific_cause": "Alternaria solani (fungus)",
        "symptoms": [
            "Brown leaf spots with concentric target-like rings.",
            "Older lower leaves are commonly affected first.",
            "Lesions may enlarge and cause leaf drop."
        ],
        "causes": ["Fungal infection favoured by stressed plants, leaf wetness and warm conditions."],
        "remedies": [
            "Remove badly affected leaves where practical.",
            "Avoid overhead irrigation.",
            "Maintain suitable nutrition."
        ],
        "prevention": [
            "Use healthy seed tubers.",
            "Rotate crops.",
            "Remove infected crop debris."
        ],
        "faqs": [
            {"question": "How is early blight different from late blight?", "answer": "Early blight often has dry target-like rings; late blight can cause rapidly expanding water-soaked lesions."}
        ]
    },

    "potato|late blight": {
        "plant_name": "Potato",
        "disease_name": "Late blight",
        "scientific_cause": "Phytophthora infestans (oomycete)",
        "symptoms": [
            "Irregular dark water-soaked leaf lesions.",
            "White growth may appear at lesion edges in humid conditions.",
            "Stems and tubers can also be affected."
        ],
        "causes": ["Infection by Phytophthora infestans, favoured by cool wet weather."],
        "remedies": [
            "Treat suspected late blight as urgent.",
            "Contact a local agriculture officer or plant clinic.",
            "Dispose of infected material according to local guidance.",
            "Use only locally registered products according to their labels."
        ],
        "prevention": [
            "Use healthy certified seed tubers.",
            "Avoid overhead irrigation.",
            "Monitor during cool wet weather."
        ],
        "faqs": [
            {"question": "Can late blight spread quickly?", "answer": "Yes. Under favourable wet conditions it can spread rapidly."}
        ]
    },

    "squash|powdery mildew": {
        "plant_name": "Squash",
        "disease_name": "Powdery mildew",
        "scientific_cause": "Powdery mildew fungi, commonly Podosphaera xanthii",
        "symptoms": [
            "White powdery patches on leaves.",
            "Leaves may yellow or dry.",
            "Severe infection can reduce fruit production."
        ],
        "causes": ["Fungal infection favoured by dense growth and suitable humidity."],
        "remedies": [
            "Remove severely affected leaves where practical.",
            "Improve spacing and airflow.",
            "Avoid excessive nitrogen."
        ],
        "prevention": [
            "Choose resistant varieties.",
            "Inspect older leaves regularly.",
            "Maintain suitable spacing."
        ],
        "faqs": [
            {"question": "Does powdery mildew always need rain?", "answer": "No. Powdery mildew can develop without free water on the leaf surface."}
        ]
    },

    "strawberry|leaf scorch": {
        "plant_name": "Strawberry",
        "disease_name": "Leaf scorch",
        "scientific_cause": "Diplocarpon earlianum (fungus)",
        "symptoms": [
            "Small dark purple or reddish leaf spots.",
            "Spots may develop tan or brown centres.",
            "Severely affected leaves may dry."
        ],
        "causes": ["Fungal infection that can persist in plant debris."],
        "remedies": [
            "Remove old infected leaves.",
            "Avoid overhead watering.",
            "Improve airflow."
        ],
        "prevention": [
            "Use healthy plants.",
            "Maintain suitable spacing.",
            "Avoid prolonged leaf wetness."
        ],
        "faqs": [
            {"question": "Can leaf scorch be confused with drought?", "answer": "Yes. Check for characteristic spots and review watering and root conditions."}
        ]
    },

    "tomato|bacterial spot": {
        "plant_name": "Tomato",
        "disease_name": "Bacterial spot",
        "scientific_cause": "Xanthomonas species (bacterium)",
        "symptoms": [
            "Small dark water-soaked leaf spots.",
            "Spots can merge and cause leaves to brown.",
            "Fruit may develop raised rough spots."
        ],
        "causes": ["Bacterial infection favoured by warm wet conditions and splashing water."],
        "remedies": [
            "Remove badly affected leaves and plant debris.",
            "Water at the soil line.",
            "Use healthy seed and transplants."
        ],
        "prevention": [
            "Start with disease-free seed.",
            "Provide spacing and airflow.",
            "Clean tools and rotate crops."
        ],
        "faqs": [
            {"question": "Can bacterial spot be treated like early blight?", "answer": "No. They have different causes and require different management."}
        ]
    },

    "tomato|early blight": {
        "plant_name": "Tomato",
        "disease_name": "Early blight",
        "scientific_cause": "Alternaria species, commonly Alternaria linariae",
        "symptoms": [
            "Brown lesions with concentric target-like rings.",
            "Yellow halos may surround spots.",
            "Lower older leaves are often affected first.",
            "Lesions can enlarge and cause leaf drop."
        ],
        "causes": ["Fungal infection favoured by wet foliage, rain splash and stressed plants."],
        "remedies": [
            "Remove badly affected lower leaves.",
            "Water at the base and avoid wetting foliage.",
            "Mulch soil to reduce soil splash.",
            "Maintain balanced plant nutrition.",
            "Seek local extension advice for severe disease."
        ],
        "prevention": [
            "Rotate tomato crops.",
            "Remove infected plant debris.",
            "Stake or space plants to improve airflow.",
            "Avoid overhead irrigation."
        ],
        "faqs": [
            {"question": "Does early blight start at the bottom?", "answer": "It commonly appears first on older lower leaves."},
            {"question": "Can I keep the plant?", "answer": "Limited infection may be managed by removing affected leaves and improving growing conditions."}
        ]
    },

    "tomato|late blight": {
        "plant_name": "Tomato",
        "disease_name": "Late blight",
        "scientific_cause": "Phytophthora infestans (oomycete)",
        "symptoms": [
            "Irregular dark water-soaked lesions.",
            "Lesions may enlarge quickly.",
            "White growth may appear at lesion edges.",
            "Stems and fruit may develop dark lesions."
        ],
        "causes": ["Infection by Phytophthora infestans, favoured by cool wet weather."],
        "remedies": [
            "Seek prompt advice from a local plant clinic.",
            "Dispose of affected material according to local guidance.",
            "Avoid moving potentially infected plants.",
            "Use only locally registered products."
        ],
        "prevention": [
            "Use healthy transplants.",
            "Remove volunteer tomato and potato plants.",
            "Provide airflow.",
            "Monitor during cool wet periods."
        ],
        "faqs": [
            {"question": "Is late blight serious?", "answer": "It can progress rapidly in favourable weather."}
        ]
    },

    "tomato|leaf mold": {
        "plant_name": "Tomato",
        "disease_name": "Leaf mold",
        "scientific_cause": "Passalora fulva (fungus)",
        "symptoms": [
            "Pale green or yellow patches on upper leaf surfaces.",
            "Olive-green to brown velvety growth underneath.",
            "Leaves may curl, dry and fall."
        ],
        "causes": ["Fungal infection favoured by high humidity and poor airflow."],
        "remedies": [
            "Remove affected leaves carefully.",
            "Increase ventilation and spacing.",
            "Avoid wetting leaves.",
            "Reduce excessive humidity where possible."
        ],
        "prevention": [
            "Use resistant varieties.",
            "Ventilate protected growing spaces.",
            "Remove crop debris."
        ],
        "faqs": [
            {"question": "Where should I check for leaf mold?", "answer": "Check leaf undersides for olive or brown velvety growth."}
        ]
    },

    "tomato|septoria leaf spot": {
        "plant_name": "Tomato",
        "disease_name": "Septoria leaf spot",
        "scientific_cause": "Septoria lycopersici (fungus)",
        "symptoms": [
            "Small round spots with tan or grey centres.",
            "Spots have dark margins.",
            "Spots often begin on lower leaves.",
            "Severe infection can cause defoliation."
        ],
        "causes": ["The fungus survives in infected debris and spreads by rain splash."],
        "remedies": [
            "Remove infected lower leaves.",
            "Mulch around plants.",
            "Water at the base.",
            "Remove infected crop debris."
        ],
        "prevention": [
            "Rotate crops.",
            "Remove volunteer tomato plants.",
            "Provide adequate spacing.",
            "Avoid overhead irrigation."
        ],
        "faqs": [
            {"question": "How is Septoria different from early blight?", "answer": "Septoria usually has many smaller spots with pale centres; early blight often has larger target-like rings."}
        ]
    },

    "tomato|spider mites": {
        "plant_name": "Tomato",
        "disease_name": "Spider mites (two-spotted spider mite)",
        "scientific_cause": "Tetranychus urticae (pest, not a disease)",
        "symptoms": [
            "Fine pale or yellow stippling on leaves.",
            "Fine webbing may appear underneath leaves.",
            "Severe feeding can cause bronzing and leaf drop."
        ],
        "causes": ["Mites feed on plant cells; hot dry and dusty conditions can favour outbreaks."],
        "remedies": [
            "Inspect leaf undersides with a hand lens.",
            "Remove heavily infested leaves where practical.",
            "Wash leaf undersides with a gentle stream of water.",
            "Avoid unnecessary broad-spectrum insecticides.",
            "Use crop-labelled soap or oil products only according to their labels."
        ],
        "prevention": [
            "Monitor leaf undersides regularly.",
            "Reduce dust and avoid water stress.",
            "Encourage beneficial insects."
        ],
        "faqs": [
            {"question": "Are spider mites insects?", "answer": "No. They are arachnids related to spiders and ticks."}
        ]
    },

    "tomato|target spot": {
        "plant_name": "Tomato",
        "disease_name": "Target spot",
        "scientific_cause": "Corynespora cassiicola (fungus)",
        "symptoms": [
            "Brown leaf spots that may show concentric rings.",
            "Spots can merge and cause leaf yellowing.",
            "Fruit may develop sunken circular lesions."
        ],
        "causes": ["Fungal infection favoured by warm humid conditions and prolonged leaf wetness."],
        "remedies": [
            "Remove severely affected leaves.",
            "Improve airflow.",
            "Water at the base.",
            "Seek local extension advice."
        ],
        "prevention": [
            "Use healthy transplants.",
            "Maintain spacing.",
            "Avoid prolonged leaf wetness.",
            "Remove infected debris."
        ],
        "faqs": [
            {"question": "Can target spot look like early blight?", "answer": "Yes. Their symptoms can overlap, so a photo prediction is not a confirmed diagnosis."}
        ]
    },

    "tomato|tomato yellow leaf curl virus": {
        "plant_name": "Tomato",
        "disease_name": "Tomato yellow leaf curl virus",
        "scientific_cause": "Tomato yellow leaf curl virus complex (virus)",
        "symptoms": [
            "Leaves may become small, yellow and curled upward.",
            "Plants may become stunted.",
            "Flower drop and reduced fruit set may occur."
        ],
        "causes": ["A viral disease transmitted mainly by whiteflies."],
        "remedies": [
            "There is no curative treatment that removes the virus.",
            "Seek local guidance about suspected infected plants.",
            "Manage whiteflies using integrated pest management."
        ],
        "prevention": [
            "Use healthy seedlings.",
            "Monitor whiteflies.",
            "Remove volunteer tomato plants.",
            "Use locally recommended resistant varieties."
        ],
        "faqs": [
            {"question": "Can fertiliser cure yellow leaf curl virus?", "answer": "No. Fertiliser cannot cure a viral infection."}
        ]
    },

    "tomato|tomato mosaic virus": {
        "plant_name": "Tomato",
        "disease_name": "Tomato mosaic virus",
        "scientific_cause": "Tomato mosaic virus (ToMV)",
        "symptoms": [
            "Mottled light and dark green leaf patterns.",
            "Leaves may be distorted or narrow.",
            "Plants may become stunted."
        ],
        "causes": ["A virus spread through contaminated hands, tools, plant contact and infected seed."],
        "remedies": [
            "There is no curative chemical treatment.",
            "Seek local guidance about suspected infected plants.",
            "Clean hands and tools before handling healthy plants."
        ],
        "prevention": [
            "Use certified virus-free seed.",
            "Clean tools and wash hands.",
            "Avoid handling plants after using tobacco products."
        ],
        "faqs": [
            {"question": "Can tomato mosaic virus be cured?", "answer": "No curative treatment is available; prevention and sanitation are important."}
        ]
    }
}


# All 38 original PlantVillage class labels
PLANTVILLAGE_LABELS = {
    "Apple___Apple_scab": ("Apple", "Apple scab"),
    "Apple___Black_rot": ("Apple", "Black rot"),
    "Apple___Cedar_apple_rust": ("Apple", "Cedar apple rust"),
    "Apple___healthy": ("Apple", "healthy"),
    "Blueberry___healthy": ("Blueberry", "healthy"),
    "Cherry_(including_sour)___Powdery_mildew": ("Cherry", "Powdery mildew"),
    "Cherry_(including_sour)___healthy": ("Cherry", "healthy"),
    "Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot": ("Corn (maize)", "Cercospora leaf spot"),
    "Corn_(maize)___Common_rust_": ("Corn (maize)", "Common rust"),
    "Corn_(maize)___Northern_Leaf_Blight": ("Corn (maize)", "Northern leaf blight"),
    "Corn_(maize)___healthy": ("Corn (maize)", "healthy"),
    "Grape___Black_rot": ("Grape", "Black rot"),
    "Grape___Esca_(Black_Measles)": ("Grape", "Esca"),
    "Grape___Leaf_blight_(Isariopsis_Leaf_Spot)": ("Grape", "Leaf blight"),
    "Grape___healthy": ("Grape", "healthy"),
    "Orange___Haunglongbing_(Citrus_greening)": ("Orange", "Huanglongbing"),
    "Peach___Bacterial_spot": ("Peach", "Bacterial spot"),
    "Peach___healthy": ("Peach", "healthy"),
    "Pepper,_bell___Bacterial_spot": ("Bell pepper", "Bacterial spot"),
    "Pepper,_bell___healthy": ("Bell pepper", "healthy"),
    "Potato___Early_blight": ("Potato", "Early blight"),
    "Potato___Late_blight": ("Potato", "Late blight"),
    "Potato___healthy": ("Potato", "healthy"),
    "Raspberry___healthy": ("Raspberry", "healthy"),
    "Soybean___healthy": ("Soybean", "healthy"),
    "Squash___Powdery_mildew": ("Squash", "Powdery mildew"),
    "Strawberry___Leaf_scorch": ("Strawberry", "Leaf scorch"),
    "Strawberry___healthy": ("Strawberry", "healthy"),
    "Tomato___Bacterial_spot": ("Tomato", "Bacterial spot"),
    "Tomato___Early_blight": ("Tomato", "Early blight"),
    "Tomato___Late_blight": ("Tomato", "Late blight"),
    "Tomato___Leaf_Mold": ("Tomato", "Leaf mold"),
    "Tomato___Septoria_leaf_spot": ("Tomato", "Septoria leaf spot"),
    "Tomato___Spider_mites Two-spotted_spider_mite": ("Tomato", "Spider mites"),
    "Tomato___Target_Spot": ("Tomato", "Target spot"),
    "Tomato___Tomato_Yellow_Leaf_Curl_Virus": ("Tomato", "Tomato yellow leaf curl virus"),
    "Tomato___Tomato_mosaic_virus": ("Tomato", "Tomato mosaic virus"),
    "Tomato___healthy": ("Tomato", "healthy")
}


LABEL_ALIASES = {
    "Orange___Huanglongbing_(Citrus_greening)": "Orange___Haunglongbing_(Citrus_greening)",
    "Corn___Cercospora_leaf_spot Gray_leaf_spot": "Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot",
    "Corn___Common_rust": "Corn_(maize)___Common_rust_",
    "Corn___Northern_Leaf_Blight": "Corn_(maize)___Northern_Leaf_Blight",
    "Pepper___Bacterial_spot": "Pepper,_bell___Bacterial_spot",
    "Pepper___healthy": "Pepper,_bell___healthy",
    "Tomato___Spider_mites": "Tomato___Spider_mites Two-spotted_spider_mite"
}


HEALTHY_INFO = {
    "status": "healthy",
    "plant_name": None,
    "disease_name": None,
    "message": "The model classified this image as healthy. Continue routine care and monitor new growth.",
    "note": "A healthy prediction does not guarantee that the whole plant is disease-free."
}


GENERAL_NAME_MAP = {
    "apple scab": "apple|apple scab",
    "cedar apple rust": "apple|cedar apple rust",
    "cercospora leaf spot": "corn|cercospora leaf spot",
    "gray leaf spot": "corn|cercospora leaf spot",
    "common rust": "corn|common rust",
    "northern leaf blight": "corn|northern leaf blight",
    "esca": "grape|esca",
    "black measles": "grape|esca",
    "leaf blight": "grape|leaf blight",
    "huanglongbing": "orange|huanglongbing",
    "citrus greening": "orange|huanglongbing",
    "leaf mold": "tomato|leaf mold",
    "septoria leaf spot": "tomato|septoria leaf spot",
    "spider mites": "tomato|spider mites",
    "two spotted spider mite": "tomato|spider mites",
    "target spot": "tomato|target spot",
    "tomato yellow leaf curl virus": "tomato|tomato yellow leaf curl virus",
    "yellow leaf curl virus": "tomato|tomato yellow leaf curl virus",
    "tomato mosaic virus": "tomato|tomato mosaic virus",
    "leaf scorch": "strawberry|leaf scorch"
}


def _clean(value):
    """Normalise a label or name."""
    return " ".join(
        str(value).strip().lower().replace("-", " ").split()
    )


def _make_result(profile):
    """Return a fresh result dictionary."""
    result = {
        key: (
            [dict(item) if isinstance(item, dict) else item for item in value]
            if isinstance(value, list)
            else value
        )
        for key, value in profile.items()
    }

    result["status"] = "disease"

    result["diagnosis_notice"] = (
        "This information is based on a model prediction or name lookup, "
        "not a confirmed diagnosis. Compare symptoms and consult a local "
        "agricultural expert or plant clinic if uncertain."
    )

    return result


def _healthy_result(plant_name=None):
    """Return healthy information with a diagnosis notice."""
    result = dict(HEALTHY_INFO)
    result["plant_name"] = plant_name

    result["diagnosis_notice"] = (
        "A healthy prediction is not a guarantee that the whole plant "
        "is disease-free. Continue monitoring new growth."
    )

    return result


def get_disease_info(disease_name):
    """
    Look up a PlantVillage label or disease name.

    Returns a dictionary containing disease information,
    or None if the name is unknown or ambiguous.
    """

    if not isinstance(disease_name, str) or not disease_name.strip():
        return None

    raw = disease_name.strip()

    # 1. Exact PlantVillage label
    label = LABEL_ALIASES.get(raw, raw)

    if label in PLANTVILLAGE_LABELS:

        plant, condition = PLANTVILLAGE_LABELS[label]

        if condition.lower() == "healthy":
            return _healthy_result(plant)

        key = f"{_clean(plant)}|{_clean(condition)}"

        key = (
            key.replace("corn (maize)", "corn")
            .replace("bell pepper", "pepper")
        )

        profile = DISEASE_DATABASE.get(key)

        return _make_result(profile) if profile else None

    # 2. Modified PlantVillage label
    if "___" in raw:

        crop_part, condition_part = raw.split("___", 1)

        crop = _clean(
            crop_part.replace("_", " ").replace(",", "")
        )

        condition = _clean(
            condition_part.replace("_", " ")
        )

        crop = crop.replace("(including sour)", "")
        crop = crop.replace("(maize)", "")
        crop = crop.strip()
        crop = crop.replace("pepper bell", "pepper")
        crop = crop.replace("bell pepper", "pepper")

        condition = condition.replace(
            "two spotted spider mite",
            "spider mites"
        )

        condition = condition.replace(
            "black measles",
            "esca"
        )

        condition = condition.replace(
            "citrus greening",
            "huanglongbing"
        )

        if condition == "healthy":
            return _healthy_result(crop.title())

        profile = DISEASE_DATABASE.get(
            f"{crop}|{condition}"
        )

        if profile:
            return _make_result(profile)

    # 3. Human-readable Plant - Disease or Plant: Disease
    for separator in (" - ", ":"):

        if separator in raw:

            crop_part, condition_part = raw.split(
                separator, 1
            )

            crop = _clean(crop_part)
            condition = _clean(condition_part)

            crop = crop.replace("bell pepper", "pepper")
            crop = crop.replace("corn maize", "corn")
            condition = condition.replace(
                "black measles",
                "esca"
            )

            profile = DISEASE_DATABASE.get(
                f"{crop}|{condition}"
            )

            if profile:
                return _make_result(profile)

    # 4. General disease-only lookup
    name = _clean(raw.replace("_", " "))

    if name in ("healthy", "plant healthy"):
        return _healthy_result()

    key = GENERAL_NAME_MAP.get(name)

    if key is None:
        return None

    profile = DISEASE_DATABASE.get(key)

    return _make_result(profile) if profile else None


if __name__ == "__main__":

    tests = [
        "Tomato___Early_blight",
        "Potato___Late_blight",
        "Apple___Black_rot",
        "Tomato___healthy",
        "Orange___Haunglongbing_(Citrus_greening)",
        "Tomato___Spider_mites Two-spotted_spider_mite",
        "Septoria leaf spot",
        "Early blight",
        "unknown disease",
        None
    ]

    print("\nPLANT INFORMATREE - CARE MODULE TEST\n")

    for item in tests:

        info = get_disease_info(item)

        if info is None:
            print(f"{item!r}: NOT FOUND / AMBIGUOUS")

        else:
            print(
                f"{item!r}: "
                f"{info['status']} - "
                f"{info.get('plant_name')} - "
                f"{info.get('disease_name')}"
            )

    print("\nTest completed.")
