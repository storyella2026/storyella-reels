"""Telugu opening episode matched to the ten Govardhana storyboard shots."""
def story():
    shots = [
        ("వ్రజాన్ని వాన ముంచెత్తింది!", "Driving rain bends the trees beside thatched houses in Vraja."),
        ("కృష్ణుడు వీళ్లందరినీ ఎలా కాపాడతాడు?", "A mother runs through rain with her child on the village path."),
        ("అప్పటిదాకా ఆవులు మేత మేసిన పచ్చిక బయళ్లలోకి నీళ్లు వచ్చేశాయి. కాసేపట్లోనే ఆ దారులన్నీ కనుమరుగయ్యాయి.", "Water rushes across the green pasture and covers a narrow footpath."),
        ("చలిగాలికి వణుకుతూ ఆవులన్నీ ఒకచోట చేరాయి. చిన్న దూడలు తల్లుల కాళ్ల మధ్య తల దాచుకున్నాయి.", "A shivering calf nestles close beneath a white cow in the storm."),
        ("ఇళ్లలోనూ బయటా తల దాచుకునే చోటు లేక గోపాలకులంతా కృష్ణుడి దగ్గరికి పరుగెత్తారు. తమ పశువుల్ని కూడా కాపాడమని వేడుకున్నారు.", "A drenched herdsman folds his hands before young blue Krishna wearing yellow silk."),
        ("తన చుట్టూ గుమిగూడిన వారినీ, వానలో తడుస్తున్న ఆవుల్నీ చూసి కృష్ణుడు ఎదురుగా ఉన్న గోవర్ధన గిరి వైపు తిరిగాడు.", "Young Krishna in yellow turns toward the forested hill across the rain."),
        ("కొండ దగ్గరికి నడిచాడు. ఆ చిన్నవాడు కొండ అంచు కింద తన ఎడమ చెయ్యి పెట్టాడు. అందరూ చూస్తుండిపోయారు.", "Blue Krishna places his left hand beneath a rocky ledge at the foot of Govardhana."),
        ("ఒక్క చేత్తో గోవర్ధన గిరిని పైకెత్తాడు కృష్ణుడు! అంత పెద్ద కొండ ఇప్పుడు ఊరంతటికీ గొడుగులా నిలిచింది.", "Krishna lifts the entire green Govardhana hill overhead with one hand, villagers gaze upward."),
        ("ఆవుల్ని, దూడల్ని వెంటబెట్టుకుని అందరూ కొండ కిందికి చేరారు. బయట వాన కురుస్తూనే ఉంది. లోపల ఒక్క చుక్క కూడా పడలేదు.", "A herdsman leads a calf into dry shelter under the mountain held by Krishna."),
        ("వాన వెలిసింది. అందరూ క్షేమంగా బయటికి వచ్చాక కృష్ణుడు కొండను మెల్లగా దింపాడు. దూడలు మళ్లీ పచ్చిక బయళ్ల వైపు పరుగులు తీశాయి.", "Krishna gently lowers Govardhana to its place as calves return to sunlit grass.")
    ]
    return dict(title="కృష్ణుడు గోవర్ధన గిరిని ఎందుకు ఎత్తాడు?",cover_title="కృష్ణుడి చేతిలో గోవర్ధనం",
        description="వానలో చిక్కుకున్న వ్రజవాసులకు కృష్ణుడు కొండనే గొడుగుగా పట్టాడు. ఆ నీడలో ఆవులకూ దూడలకూ చోటు దొరికింది.",
        instagram_hook=shots[0][0], discussion_question="గోవర్ధన గిరి కథలో మీకు గుర్తుండిపోయిన దృశ్యం ఏది?",
        summary="Krishna shelters the people and cattle of Vraja under Govardhana until the rain ends.",
        hashtags=["Krishna","Govardhana","TeluguStories"],voice_gender="male",mood="devotional",
        characters={"Krishna":"Young blue cowherd, yellow silk dhoti, peacock feather in dark curls"},
        scenes=[dict(narration=n,image_prompt=p,characters=["Krishna"] if "Krishna" in p else []) for n,p in shots])
