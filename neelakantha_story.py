"""First Telugu telling of the ocean-churning episode, in storyboard order."""
TITLE = "Shiva drinks the poison"

def story():
    shots = [
        ("పాలసముద్రంలో విషం పొంగింది!", "Dark poison rises in foam around the turning mountain in the ocean."),
        ("శివుడు ఈ విషాన్ని ఏం చేశాడు?", "Dark swirls spread over the white waves around Mount Mandara."),
        ("అమృతం కోసం దేవతలు రాక్షసులు కలిసి పాలసముద్రాన్ని చిలుకుతున్నారు. కానీ అమృతం కంటే ముందు బయటకొచ్చింది హాలాహలం అనే భయంకరమైన విషం.", "Poison rolls outward across churning waves as the mountain turns."),
        ("చూస్తుండగానే ఆ విషం అన్ని వైపులా వ్యాపించింది. ఆ వేడికి తట్టుకోలేక అక్కడున్న వారంతా భయంతో వెనక్కి తగ్గారు.", "White-bearded sages recoil from the rising purple haze beside the ocean."),
        ("ఇక తమను కాపాడగలిగేది పరమేశ్వరుడేనని దేవతలు ఆయన దగ్గరికి వెళ్లారు. చేతులు జోడించి లోకాలన్నిటినీ కాపాడమని వేడుకున్నారు.", "An elder with folded hands stands before Shiva with his crescent moon and topknot."),
        ("శివుడు వాళ్ల మొర విన్నాడు. ఆ విషం మరింత దూరం వ్యాపిస్తే ఎన్ని ప్రాణాలు ప్రమాదంలో పడతాయో ఆయనకు తెలుసు.", "Shiva inclines his head to hear the pleading elder beside the dark waves."),
        ("ప్రాణులన్నిటి మీద జాలితో ఆ విషాన్ని తానే తీసుకోవాలని నిర్ణయించుకున్నాడు. సముద్రం నుంచి పొంగుతున్న హాలాహలాన్ని తన అరచేతిలోకి తీసుకున్నాడు.", "Shiva gathers the swirling poison in his open palm."),
        ("అందరూ చూస్తుండగా శివుడు ఆ విషాన్ని తాగాడు. లోకాలన్నిటినీ భయపెట్టిన హాలాహలం ఇప్పుడు ఆయన కంఠంలో నిలిచిపోయింది.", "Shiva lifts his cupped hand to his lips and takes the poison."),
        ("విషం తాకిన చోట శివుడి గొంతు నీలంగా మారింది. అందుకే మనం ఆయనను నీలకంఠుడు అని పిలుస్తాం.", "Blue light appears across the throat of Shiva above his rudraksha necklace."),
        ("విషం ముప్పు తొలగిపోయింది. కాసేపటి క్రితం భయంతో వెనక్కి తగ్గిన వారే ఇప్పుడు మళ్లీ పాలసముద్రాన్ని చిలకడానికి ముందుకొచ్చారు.", "The haze clears over the waves as Shiva looks toward the ocean.")
    ]
    return dict(title="శివుడు నీలకంఠుడిగా ఎలా మారాడు?",cover_title="శివుడి కంఠం నీలమెందుకు?",
        description="అమృతం కోసం పాలసముద్రాన్ని చిలికితే ముందుగా హాలాహలం బయటకొచ్చింది. లోకాలను కాపాడేందుకు శివుడు ఆ విషాన్ని స్వీకరించాడు.",
        instagram_hook=shots[0][0],discussion_question="నీలకంఠుడు అనే పేరు విన్నప్పుడు మీకు ఏ ఘట్టం గుర్తొస్తుంది?",
        summary="Shiva takes the poison that rises during the churning of the ocean and his throat turns blue.",
        hashtags=["Shiva","Neelakantha","TeluguStories"],voice_gender="male",mood="devotional",
        characters={"Shiva":"Shiva with matted topknot, crescent moon and rudraksha beads"},
        scenes=[dict(narration=n,image_prompt=p,characters=["Shiva"] if "Shiva" in p else []) for n,p in shots])
