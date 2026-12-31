"""Storyella's first Telugu telling of Bhagavata Purana 8.24."""
TITLE = "Matsya guides the boat"


def story():
    cast = {
        "Satyavrata": "Devout king with a dark topknot, short beard, saffron dhoti and one white shoulder cloth",
        "Matsya": "Radiant golden fish with flowing fins, a single horn emerges only in the flood",
    }
    shots = [
        ("ఈ చేపను వదలొద్దు!", "A tiny golden Matsya trembles in Satyavrata's cupped palms at dawn"),
        ("లేకపోతే పెద్ద చేపలు మింగేస్తాయి!", "Satyavrata lifts tiny Matsya away from the river's dark fish toward a brass water pot"),
        ("నదిలో తర్పణం ఇస్తున్న సత్యవ్రతుడికి ఆ చిన్న చేప మొర వినిపించింది. దాన్ని తన కమండలంలో ఉంచాడు. తెల్లారేసరికి ఆ పాత్రే సరిపోలేదు.", "Satyavrata peers at Matsya filling the brass pot, tail over the rim"),
        ("పెద్ద తొట్టిలోకి మార్చాడు. అదీ చాలలేదు. చెరువులో వదిలితే, చూస్తుండగానే ఆ చెరువంతా నిండిపోయేలా పెరిగింది ఆ చేప!", "Satyavrata on a stone bank watches Matsya rise across the entire lake"),
        ("ఇది సామాన్యమైన చేప కాదని గ్రహించి నమస్కరించాడు సత్యవ్రతుడు. మత్స్యరూపంలో ఉన్న శ్రీహరి, ఏడో రోజున ప్రళయం రాబోతోందని హెచ్చరించాడు.", "Satyavrata bows to divine Matsya under gathering storm clouds"),
        ("దేవుడు చెప్పినట్టే ఒక పెద్ద నావ వచ్చేసింది. సత్యవ్రతుడు విత్తనాలనూ, ఔషధ మొక్కలనూ భద్రపరచి, సప్తర్షులతో కలిసి నావ ఎక్కాడు.", "Satyavrata loads woven baskets of seeds and medicinal plants onto a wooden boat with seven sages"),
        ("కుండపోత వర్షం మొదలైంది. కొండలు కూడా నీటిలో మునిగిపోయాయి. చుట్టూ చీకటి. అలల మధ్య నావ ఎటు పోతోందో తెలియలేదు.", "Satyavrata grips the gunwale as the wooden boat pitches between enormous dark waves"),
        ("అప్పుడే బంగారు కాంతితో కనిపించాడు మత్స్యమూర్తి. వాసుకిని తాడుగా చేసుకుని ఆ మహామత్స్యం కొమ్ముకి నావను కట్టాడు సత్యవ్రతుడు.", "Satyavrata secures a line from the prow to the single horn of giant Matsya"),
        ("అలలు ఎంత ఎత్తుకు ఎగసినా నావ ఇక దారి తప్పలేదు. మత్స్యమూర్తి ముందుకు సాగుతూ ఆ నావను నడిపించాడు.", "Matsya pulls the boat through high swells, Satyavrata follows the golden path"),
        ("ఒకప్పుడు సత్యవ్రతుడి అరచేతుల్లో ఆశ్రయం పొందిన చిన్న చేపే, ఇప్పుడు సత్యవ్రతుణ్ణీ, సప్తర్షుల్నీ, కొత్త సృష్టికి కావాల్సిన విత్తనాల్నీ కాపాడింది.", "Matsya guides the boat into golden dawn, Satyavrata kneels beside the precious seed baskets"),
    ]
    scenes = [dict(narration=line, image_prompt=prompt, characters=[n for n in cast if n in prompt])
              for line, prompt in shots]
    return dict(title="సత్యవ్రతుడు కాపాడిన చేప ప్రళయంలో ఏం చేసింది?",
                cover_title="చిన్న చేపే రక్షకుడు", instagram_hook=shots[0][0],
                description="చిన్న చేపను కాపాడిన సత్యవ్రతుడికి ప్రళయంలో ఆ చేపే దారి చూపింది. భాగవతంలోని మత్స్యావతార కథ.",
                discussion_question="సత్యవ్రతుడు తన నావలో విత్తనాలను ఎందుకు భద్రపరిచాడు?",
                hashtags=["MatsyaAvatar", "SriHari", "TeluguStories"], mood="devotional",
                characters=cast, scenes=scenes, voice_gender="male", storyboard_only=True)
