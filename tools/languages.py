"""Language metadata for the quiz.

Each entry: (id, udhr_files, name, family, branch, script, countries)

- udhr_files: file names (without .txt) in the NLTK "udhr2" corpus. Several files are merged.
- countries: where the language is official or commonly seen on signs. A region in
  parentheses is fine: "Spain (Catalonia)". The part before " (" is matched against
  STREET_VIEW_COUNTRIES to decide whether the language counts as "seen in Street View".
"""

# Countries/territories with official Google Street View coverage.
# Best effort, from memory -- coverage changes, so edit freely.
STREET_VIEW_COUNTRIES = {
    # Europe
    "Albania", "Andorra", "Austria", "Belgium", "Bulgaria", "Croatia", "Czechia", "Denmark",
    "Estonia", "Faroe Islands", "Finland", "France", "Germany", "Gibraltar", "Greece", "Hungary",
    "Iceland", "Ireland", "Isle of Man", "Italy", "Jersey", "Latvia", "Liechtenstein",
    "Lithuania", "Luxembourg", "Malta", "Monaco", "Montenegro", "Netherlands", "North Macedonia",
    "Norway", "Poland", "Portugal", "Romania", "Russia", "San Marino", "Serbia", "Slovakia",
    "Slovenia", "Spain", "Sweden", "Switzerland", "Turkey", "Ukraine", "United Kingdom",
    "Vatican City",
    # Asia & Middle East
    "Japan", "South Korea", "Taiwan", "Hong Kong", "Macau", "Mongolia", "Thailand", "Cambodia",
    "Laos", "Malaysia", "Singapore", "Indonesia", "Philippines", "Vietnam", "India", "Bangladesh",
    "Sri Lanka", "Bhutan", "Nepal", "Israel", "Palestine", "Jordan", "Lebanon",
    "United Arab Emirates", "Qatar", "Oman", "Kyrgyzstan", "Kazakhstan",
    # Africa
    "South Africa", "Botswana", "Lesotho", "Eswatini", "Namibia", "Kenya", "Uganda", "Rwanda",
    "Nigeria", "Ghana", "Senegal", "Tunisia", "Madagascar", "Réunion",
    # Americas
    "United States", "Canada", "Mexico", "Guatemala", "Panama", "Costa Rica",
    "Dominican Republic", "Puerto Rico", "US Virgin Islands", "Bermuda", "Curaçao", "Colombia",
    "Ecuador", "Peru", "Bolivia", "Chile", "Argentina", "Uruguay", "Brazil", "Paraguay",
    "Greenland",
    # Oceania
    "Australia", "New Zealand", "Guam", "Northern Mariana Islands", "American Samoa",
    "Christmas Island",
}

IE = "Indo-European"
LANGUAGES = [
    # ---------------- Indo-European: Germanic ----------------
    ("eng", ["eng"], "English", IE, "Germanic", "Latin",
     ["United Kingdom", "Ireland", "United States", "Canada", "Australia", "New Zealand",
      "South Africa", "India", "Nigeria", "Ghana", "Kenya", "Uganda", "Philippines", "Singapore", "Malta"]),
    ("deu", ["deu"], "German", IE, "Germanic", "Latin",
     ["Germany", "Austria", "Switzerland", "Liechtenstein", "Luxembourg", "Belgium (east)", "Italy (South Tyrol)"]),
    ("nld", ["nld"], "Dutch", IE, "Germanic", "Latin",
     ["Netherlands", "Belgium (Flanders)", "Suriname", "Curaçao"]),
    ("fry", ["fri"], "West Frisian", IE, "Germanic", "Latin", ["Netherlands (Friesland)"]),
    ("ltz", ["ltz"], "Luxembourgish", IE, "Germanic", "Latin", ["Luxembourg"]),
    ("nds", ["nds"], "Low German", IE, "Germanic", "Latin", ["Germany (north)", "Netherlands (northeast)"]),
    ("sco", ["sco"], "Scots", IE, "Germanic", "Latin", ["United Kingdom (Scotland)"]),
    ("afr", ["afr"], "Afrikaans", IE, "Germanic", "Latin", ["South Africa", "Namibia"]),
    ("dan", ["dan"], "Danish", IE, "Germanic", "Latin", ["Denmark", "Faroe Islands", "Greenland"]),
    ("swe", ["swe"], "Swedish", IE, "Germanic", "Latin", ["Sweden", "Finland"]),
    ("nob", ["nob"], "Norwegian (Bokmål)", IE, "Germanic", "Latin", ["Norway"]),
    ("nno", ["nno"], "Norwegian (Nynorsk)", IE, "Germanic", "Latin", ["Norway (west)"]),
    ("isl", ["isl"], "Icelandic", IE, "Germanic", "Latin", ["Iceland"]),
    ("fao", ["fao"], "Faroese", IE, "Germanic", "Latin", ["Faroe Islands"]),
    ("ydd", ["ydd"], "Yiddish", IE, "Germanic", "Hebrew", ["Israel (communities)", "United States (communities)"]),

    # ---------------- Indo-European: Romance ----------------
    ("fra", ["fra"], "French", IE, "Romance", "Latin",
     ["France", "Belgium (Wallonia, Brussels)", "Switzerland", "Luxembourg", "Monaco", "Canada (Quebec)",
      "Senegal", "Madagascar", "Réunion", "Rwanda", "Tunisia"]),
    ("spa", ["spa"], "Spanish", IE, "Romance", "Latin",
     ["Spain", "Mexico", "Guatemala", "Costa Rica", "Panama", "Dominican Republic", "Puerto Rico",
      "Colombia", "Ecuador", "Peru", "Bolivia", "Chile", "Argentina", "Uruguay", "Paraguay", "Venezuela", "Cuba"]),
    ("por", ["por_PT", "por_BR"], "Portuguese", IE, "Romance", "Latin",
     ["Portugal", "Brazil", "Angola", "Mozambique", "Cape Verde", "São Tomé and Príncipe", "East Timor", "Macau"]),
    ("ita", ["ita"], "Italian", IE, "Romance", "Latin", ["Italy", "San Marino", "Vatican City", "Switzerland (Ticino)"]),
    ("ron", ["ron"], "Romanian", IE, "Romance", "Latin", ["Romania", "Moldova"]),
    ("cat", ["cat"], "Catalan", IE, "Romance", "Latin",
     ["Spain (Catalonia, Valencia, Balearic Islands)", "Andorra", "France (Roussillon)", "Italy (Alghero)"]),
    ("glg", ["glg"], "Galician", IE, "Romance", "Latin", ["Spain (Galicia)"]),
    ("ast", ["ast"], "Asturian", IE, "Romance", "Latin", ["Spain (Asturias)"]),
    ("oci", ["prv"], "Occitan (Provençal)", IE, "Romance", "Latin",
     ["France (south)", "Spain (Val d'Aran)", "Italy (Occitan Valleys)"]),
    ("cos", ["cos"], "Corsican", IE, "Romance", "Latin", ["France (Corsica)"]),
    ("srd", ["src"], "Sardinian", IE, "Romance", "Latin", ["Italy (Sardinia)"]),
    ("fur", ["fur"], "Friulian", IE, "Romance", "Latin", ["Italy (Friuli)"]),
    ("vec", ["vec"], "Venetian", IE, "Romance", "Latin", ["Italy (Veneto)"]),
    ("roh", ["roh"], "Romansh", IE, "Romance", "Latin", ["Switzerland (Graubünden)"]),
    ("wln", ["wln"], "Walloon", IE, "Romance", "Latin", ["Belgium (Wallonia)"]),
    ("lad", ["lad"], "Ladino", IE, "Romance", "Latin", ["Israel (communities)", "Turkey (communities)"]),
    ("lat", ["lat"], "Latin", IE, "Romance", "Latin", ["Vatican City"]),

    # ---------------- Indo-European: Slavic ----------------
    ("rus", ["rus"], "Russian", IE, "Slavic", "Cyrillic",
     ["Russia", "Belarus", "Kazakhstan", "Kyrgyzstan", "Ukraine (some regions)"]),
    ("ukr", ["ukr"], "Ukrainian", IE, "Slavic", "Cyrillic", ["Ukraine"]),
    ("bel", ["bel"], "Belarusian", IE, "Slavic", "Cyrillic", ["Belarus"]),
    ("pol", ["pol"], "Polish", IE, "Slavic", "Latin", ["Poland"]),
    ("ces", ["ces"], "Czech", IE, "Slavic", "Latin", ["Czechia"]),
    ("slk", ["slk"], "Slovak", IE, "Slavic", "Latin", ["Slovakia"]),
    ("slv", ["slv"], "Slovenian", IE, "Slavic", "Latin", ["Slovenia", "Italy (Friuli-Venezia Giulia)"]),
    ("hrv", ["hrv"], "Croatian", IE, "Slavic", "Latin", ["Croatia", "Bosnia and Herzegovina"]),
    ("bos", ["bos_latn"], "Bosnian", IE, "Slavic", "Latin", ["Bosnia and Herzegovina"]),
    ("srp_cyrl", ["srp_cyrl"], "Serbian (Cyrillic)", IE, "Slavic", "Cyrillic",
     ["Serbia", "Bosnia and Herzegovina (Republika Srpska)", "Montenegro"]),
    ("srp_latn", ["srp_latn"], "Serbian (Latin)", IE, "Slavic", "Latin", ["Serbia", "Montenegro"]),
    ("mkd", ["mkd"], "Macedonian", IE, "Slavic", "Cyrillic", ["North Macedonia"]),
    ("bul", ["bul"], "Bulgarian", IE, "Slavic", "Cyrillic", ["Bulgaria"]),
    ("hsb", ["hsb"], "Upper Sorbian", IE, "Slavic", "Latin", ["Germany (Lusatia)"]),

    # ---------------- Indo-European: Baltic ----------------
    ("lit", ["lit"], "Lithuanian", IE, "Baltic", "Latin", ["Lithuania"]),
    ("lav", ["lav"], "Latvian", IE, "Baltic", "Latin", ["Latvia"]),

    # ---------------- Indo-European: Celtic ----------------
    ("gle", ["gle"], "Irish", IE, "Celtic", "Latin", ["Ireland", "United Kingdom (Northern Ireland)"]),
    ("gla", ["gla"], "Scottish Gaelic", IE, "Celtic", "Latin", ["United Kingdom (Scotland)"]),
    ("cym", ["cym"], "Welsh", IE, "Celtic", "Latin", ["United Kingdom (Wales)"]),
    ("bre", ["bre"], "Breton", IE, "Celtic", "Latin", ["France (Brittany)"]),

    # ---------------- Indo-European: small branches ----------------
    ("ell", ["ell_monotonic"], "Greek", IE, "Hellenic", "Greek", ["Greece", "Cyprus"]),
    ("sqi", ["als"], "Albanian", IE, "Albanian", "Latin", ["Albania", "Kosovo", "North Macedonia", "Montenegro"]),
    ("hye", ["hye"], "Armenian", IE, "Armenian", "Armenian", ["Armenia"]),

    # ---------------- Indo-European: Indo-Aryan ----------------
    ("hin", ["hin"], "Hindi", IE, "Indo-Aryan", "Devanagari", ["India"]),
    ("mar", ["mar"], "Marathi", IE, "Indo-Aryan", "Devanagari", ["India (Maharashtra)"]),
    ("nep", ["nep"], "Nepali", IE, "Indo-Aryan", "Devanagari", ["Nepal", "India (Sikkim, Darjeeling)", "Bhutan"]),
    ("mai", ["mai"], "Maithili", IE, "Indo-Aryan", "Devanagari", ["India (Bihar)", "Nepal"]),
    ("bho", ["bho"], "Bhojpuri", IE, "Indo-Aryan", "Devanagari", ["India (Bihar, Uttar Pradesh)", "Nepal"]),
    ("san", ["san"], "Sanskrit", IE, "Indo-Aryan", "Devanagari", ["India"]),
    ("ben", ["ben"], "Bengali", IE, "Indo-Aryan", "Bengali", ["Bangladesh", "India (West Bengal, Tripura, Assam)"]),
    ("guj", ["guj"], "Gujarati", IE, "Indo-Aryan", "Gujarati", ["India (Gujarat)"]),
    ("pan", ["pan"], "Punjabi (Gurmukhi)", IE, "Indo-Aryan", "Gurmukhi", ["India (Punjab)"]),
    ("pnb", ["pnb"], "Punjabi (Shahmukhi)", IE, "Indo-Aryan", "Arabic", ["Pakistan (Punjab)"]),
    ("urd", ["urd"], "Urdu", IE, "Indo-Aryan", "Arabic", ["Pakistan", "India"]),
    ("div", ["div"], "Dhivehi", IE, "Indo-Aryan", "Thaana", ["Maldives"]),

    # ---------------- Indo-European: Iranian ----------------
    ("fas", ["pes_1"], "Persian", IE, "Iranian", "Arabic", ["Iran", "Afghanistan (as Dari)"]),
    ("tgk", ["tgk"], "Tajik", IE, "Iranian", "Cyrillic", ["Tajikistan"]),
    ("pus", ["pbu"], "Pashto", IE, "Iranian", "Arabic", ["Afghanistan", "Pakistan"]),
    ("ckb", ["ckb"], "Kurdish (Sorani)", IE, "Iranian", "Arabic", ["Iraq (Kurdistan Region)", "Iran"]),
    ("oss", ["oss"], "Ossetian", IE, "Iranian", "Cyrillic", ["Russia (North Ossetia)", "Georgia (South Ossetia)"]),

    # ---------------- Uralic ----------------
    ("fin", ["fin"], "Finnish", "Uralic", "Finnic", "Latin", ["Finland", "Sweden"]),
    ("est", ["est"], "Estonian", "Uralic", "Finnic", "Latin", ["Estonia"]),
    ("krl", ["krl"], "Karelian", "Uralic", "Finnic", "Latin", ["Russia (Karelia)"]),
    ("hun", ["hun"], "Hungarian", "Uralic", "Ugric", "Latin",
     ["Hungary", "Romania (Transylvania)", "Slovakia (south)", "Serbia (Vojvodina)"]),
    ("sme", ["sme"], "Northern Sámi", "Uralic", "Sámi", "Latin", ["Norway (north)", "Sweden (north)", "Finland (north)"]),

    # ---------------- Turkic ----------------
    ("tur", ["tur"], "Turkish", "Turkic", "Oghuz", "Latin", ["Turkey", "Cyprus (north)"]),
    ("aze", ["azj_latn"], "Azerbaijani", "Turkic", "Oghuz", "Latin", ["Azerbaijan", "Iran (northwest)"]),
    ("tuk", ["tuk_latn"], "Turkmen", "Turkic", "Oghuz", "Latin", ["Turkmenistan"]),
    ("gag", ["gag"], "Gagauz", "Turkic", "Oghuz", "Latin", ["Moldova (Gagauzia)"]),
    ("kaz", ["kaz"], "Kazakh", "Turkic", "Kipchak", "Cyrillic", ["Kazakhstan"]),
    ("kir", ["kir"], "Kyrgyz", "Turkic", "Kipchak", "Cyrillic", ["Kyrgyzstan"]),
    ("tat", ["tat"], "Tatar", "Turkic", "Kipchak", "Cyrillic", ["Russia (Tatarstan)"]),
    ("alt", ["alt"], "Altai", "Turkic", "Kipchak", "Cyrillic", ["Russia (Altai Republic)"]),
    ("uzb", ["uzn_latn"], "Uzbek", "Turkic", "Karluk", "Latin", ["Uzbekistan"]),
    ("uig", ["uig_arab"], "Uyghur", "Turkic", "Karluk", "Arabic", ["China (Xinjiang)"]),
    ("sah", ["sah"], "Yakut (Sakha)", "Turkic", "Siberian", "Cyrillic", ["Russia (Sakha)"]),
    ("tyv", ["tyv"], "Tuvan", "Turkic", "Siberian", "Cyrillic", ["Russia (Tuva)"]),
    ("kjh", ["kjh"], "Khakas", "Turkic", "Siberian", "Cyrillic", ["Russia (Khakassia)"]),

    # ---------------- Mongolic ----------------
    ("mon", ["khk"], "Mongolian (Cyrillic)", "Mongolic", "Mongolic", "Cyrillic", ["Mongolia"]),
    ("mon_mong", ["khk_mong"], "Mongolian (traditional script)", "Mongolic", "Mongolic", "Mongolian",
     ["China (Inner Mongolia)", "Mongolia (ceremonial)"]),

    # ---------------- Sino-Tibetan ----------------
    ("zho_hans", ["cmn_hans"], "Chinese (Simplified)", "Sino-Tibetan", "Sinitic", "Han (Simplified)",
     ["China", "Singapore", "Malaysia"]),
    ("zho_hant", ["cmn_hant"], "Chinese (Traditional)", "Sino-Tibetan", "Sinitic", "Han (Traditional)",
     ["Taiwan", "Hong Kong", "Macau"]),
    ("bod", ["bod"], "Tibetan", "Sino-Tibetan", "Tibeto-Burman", "Tibetan", ["China (Tibet)", "India (Ladakh, Sikkim)", "Nepal"]),
    ("dzo", ["dzo"], "Dzongkha", "Sino-Tibetan", "Tibeto-Burman", "Tibetan", ["Bhutan"]),
    ("mya", ["mya"], "Burmese", "Sino-Tibetan", "Tibeto-Burman", "Burmese", ["Myanmar"]),
    ("iii", ["iii"], "Nuosu (Yi)", "Sino-Tibetan", "Tibeto-Burman", "Yi", ["China (Sichuan, Yunnan)"]),
    ("lus", ["lus"], "Mizo", "Sino-Tibetan", "Tibeto-Burman", "Latin", ["India (Mizoram)"]),

    # ---------------- Japonic / Koreanic ----------------
    ("jpn", ["jpn"], "Japanese", "Japonic", "Japonic", "Kanji + Kana", ["Japan"]),
    ("kor", ["kor"], "Korean", "Koreanic", "Koreanic", "Hangul", ["South Korea", "North Korea"]),

    # ---------------- Austroasiatic ----------------
    ("vie", ["vie"], "Vietnamese", "Austroasiatic", "Vietic", "Latin", ["Vietnam"]),
    ("khm", ["khm"], "Khmer", "Austroasiatic", "Khmeric", "Khmer", ["Cambodia"]),
    ("kha", ["kha"], "Khasi", "Austroasiatic", "Khasian", "Latin", ["India (Meghalaya)"]),

    # ---------------- Kra-Dai ----------------
    ("tha", ["tha"], "Thai", "Kra-Dai", "Tai", "Thai", ["Thailand"]),
    ("lao", ["lao"], "Lao", "Kra-Dai", "Tai", "Lao", ["Laos"]),

    # ---------------- Austronesian ----------------
    ("msa", ["mly_latn"], "Malay", "Austronesian", "Malayic", "Latin", ["Malaysia", "Brunei", "Singapore"]),
    ("ind", ["ind"], "Indonesian", "Austronesian", "Malayic", "Latin", ["Indonesia"]),
    ("min", ["min"], "Minangkabau", "Austronesian", "Malayic", "Latin", ["Indonesia (West Sumatra)"]),
    ("tgl", ["tgl"], "Filipino (Tagalog)", "Austronesian", "Philippine", "Latin", ["Philippines"]),
    ("ceb", ["ceb"], "Cebuano", "Austronesian", "Philippine", "Latin", ["Philippines (Visayas, Mindanao)"]),
    ("ilo", ["ilo"], "Ilocano", "Austronesian", "Philippine", "Latin", ["Philippines (northern Luzon)"]),
    ("hil", ["hil"], "Hiligaynon", "Austronesian", "Philippine", "Latin", ["Philippines (Western Visayas)"]),
    ("war", ["war"], "Waray", "Austronesian", "Philippine", "Latin", ["Philippines (Eastern Visayas)"]),
    ("bcl", ["bcl"], "Bikol", "Austronesian", "Philippine", "Latin", ["Philippines (Bicol)"]),
    ("pam", ["pam"], "Kapampangan", "Austronesian", "Philippine", "Latin", ["Philippines (Pampanga)"]),
    ("jav", ["jav"], "Javanese", "Austronesian", "Other Western Malayo-Polynesian", "Latin", ["Indonesia (Java)"]),
    ("sun", ["sun"], "Sundanese", "Austronesian", "Other Western Malayo-Polynesian", "Latin", ["Indonesia (West Java)"]),
    ("ban", ["ban"], "Balinese", "Austronesian", "Other Western Malayo-Polynesian", "Latin", ["Indonesia (Bali)"]),
    ("mad", ["mad"], "Madurese", "Austronesian", "Other Western Malayo-Polynesian", "Latin", ["Indonesia (Madura)"]),
    ("bug", ["bug"], "Buginese", "Austronesian", "Other Western Malayo-Polynesian", "Latin", ["Indonesia (South Sulawesi)"]),
    ("ace", ["ace"], "Acehnese", "Austronesian", "Other Western Malayo-Polynesian", "Latin", ["Indonesia (Aceh)"]),
    ("cha", ["cha"], "Chamorro", "Austronesian", "Other Western Malayo-Polynesian", "Latin",
     ["Guam", "Northern Mariana Islands"]),
    ("pau", ["pau"], "Palauan", "Austronesian", "Other Western Malayo-Polynesian", "Latin", ["Palau"]),
    ("mlg", ["plt"], "Malagasy", "Austronesian", "Barito (Malagasy)", "Latin", ["Madagascar"]),
    ("tet", ["tet"], "Tetum", "Austronesian", "Timor", "Latin", ["East Timor"]),
    ("fij", ["fij"], "Fijian", "Austronesian", "Fijian", "Latin", ["Fiji"]),
    ("mri", ["mri"], "Māori", "Austronesian", "Polynesian", "Latin", ["New Zealand"]),
    ("smo", ["smo"], "Samoan", "Austronesian", "Polynesian", "Latin", ["Samoa", "American Samoa"]),
    ("ton", ["ton"], "Tongan", "Austronesian", "Polynesian", "Latin", ["Tonga"]),
    ("tah", ["tah"], "Tahitian", "Austronesian", "Polynesian", "Latin", ["French Polynesia"]),
    ("haw", ["haw"], "Hawaiian", "Austronesian", "Polynesian", "Latin", ["United States (Hawaii)"]),
    ("rar", ["rar"], "Cook Islands Māori", "Austronesian", "Polynesian", "Latin", ["Cook Islands"]),
    ("mah", ["mah"], "Marshallese", "Austronesian", "Micronesian", "Latin", ["Marshall Islands"]),
    ("chk", ["chk"], "Chuukese", "Austronesian", "Micronesian", "Latin", ["Micronesia (Chuuk)"]),
    ("pon", ["pon"], "Pohnpeian", "Austronesian", "Micronesian", "Latin", ["Micronesia (Pohnpei)"]),

    # ---------------- Dravidian ----------------
    ("tam", ["tam"], "Tamil", "Dravidian", "South Dravidian", "Tamil", ["India (Tamil Nadu)", "Sri Lanka", "Singapore"]),
    ("kan", ["kan"], "Kannada", "Dravidian", "South Dravidian", "Kannada", ["India (Karnataka)"]),
    ("mal", ["mal"], "Malayalam", "Dravidian", "South Dravidian", "Malayalam", ["India (Kerala)"]),

    # ---------------- Afro-Asiatic ----------------
    ("ara", ["arb"], "Arabic", "Afro-Asiatic", "Semitic", "Arabic",
     ["United Arab Emirates", "Qatar", "Oman", "Jordan", "Lebanon", "Palestine", "Israel", "Tunisia",
      "Egypt", "Saudi Arabia", "Morocco", "Algeria", "Iraq"]),
    ("heb", ["heb"], "Hebrew", "Afro-Asiatic", "Semitic", "Hebrew", ["Israel"]),
    ("mlt", ["mlt"], "Maltese", "Afro-Asiatic", "Semitic", "Latin", ["Malta"]),
    ("amh", ["amh"], "Amharic", "Afro-Asiatic", "Semitic", "Ge'ez (Ethiopic)", ["Ethiopia"]),
    ("tir", ["tir"], "Tigrinya", "Afro-Asiatic", "Semitic", "Ge'ez (Ethiopic)", ["Eritrea", "Ethiopia (Tigray)"]),
    ("som", ["som"], "Somali", "Afro-Asiatic", "Cushitic", "Latin", ["Somalia", "Djibouti", "Ethiopia", "Kenya (northeast)"]),
    ("orm", ["gax"], "Oromo", "Afro-Asiatic", "Cushitic", "Latin", ["Ethiopia", "Kenya (north)"]),
    ("hau", ["hau_NG"], "Hausa", "Afro-Asiatic", "Chadic", "Latin", ["Nigeria (north)", "Niger", "Ghana (north)"]),
    ("zgh", ["tzm_tfng"], "Tamazight (Tifinagh)", "Afro-Asiatic", "Berber", "Tifinagh", ["Morocco", "Algeria"]),

    # ---------------- Niger-Congo ----------------
    ("swa", ["swh"], "Swahili", "Niger-Congo", "Bantu", "Latin", ["Kenya", "Tanzania", "Uganda", "Rwanda", "DR Congo (east)"]),
    ("kin", ["kin"], "Kinyarwanda", "Niger-Congo", "Bantu", "Latin", ["Rwanda"]),
    ("run", ["run"], "Kirundi", "Niger-Congo", "Bantu", "Latin", ["Burundi"]),
    ("lug", ["lug"], "Luganda", "Niger-Congo", "Bantu", "Latin", ["Uganda"]),
    ("nyn", ["nyn"], "Runyankore", "Niger-Congo", "Bantu", "Latin", ["Uganda (southwest)"]),
    ("zul", ["zul"], "Zulu", "Niger-Congo", "Bantu", "Latin", ["South Africa"]),
    ("xho", ["xho"], "Xhosa", "Niger-Congo", "Bantu", "Latin", ["South Africa"]),
    ("nbl", ["nbl"], "Southern Ndebele", "Niger-Congo", "Bantu", "Latin", ["South Africa"]),
    ("ssw", ["ssw"], "Swazi (siSwati)", "Niger-Congo", "Bantu", "Latin", ["Eswatini", "South Africa"]),
    ("nso", ["nso"], "Northern Sotho (Sepedi)", "Niger-Congo", "Bantu", "Latin", ["South Africa"]),
    ("sot", ["sot"], "Sesotho", "Niger-Congo", "Bantu", "Latin", ["Lesotho", "South Africa"]),
    ("tsn", ["tsn"], "Setswana", "Niger-Congo", "Bantu", "Latin", ["Botswana", "South Africa"]),
    ("tso", ["tso_MZ"], "Tsonga", "Niger-Congo", "Bantu", "Latin", ["South Africa", "Mozambique"]),
    ("ven", ["ven"], "Venda", "Niger-Congo", "Bantu", "Latin", ["South Africa"]),
    ("sna", ["sna"], "Shona", "Niger-Congo", "Bantu", "Latin", ["Zimbabwe"]),
    ("nya", ["nya_chechewa"], "Chichewa", "Niger-Congo", "Bantu", "Latin", ["Malawi", "Zambia", "Mozambique"]),
    ("bem", ["bem"], "Bemba", "Niger-Congo", "Bantu", "Latin", ["Zambia"]),
    ("loz", ["loz"], "Lozi", "Niger-Congo", "Bantu", "Latin", ["Zambia", "Namibia (Zambezi)"]),
    ("ndo", ["ndo"], "Ndonga (Oshiwambo)", "Niger-Congo", "Bantu", "Latin", ["Namibia (north)"]),
    ("lin", ["lin"], "Lingala", "Niger-Congo", "Bantu", "Latin", ["DR Congo", "Republic of the Congo"]),
    ("kon", ["kng"], "Kikongo", "Niger-Congo", "Bantu", "Latin", ["DR Congo", "Republic of the Congo", "Angola"]),
    ("lua", ["lua"], "Tshiluba", "Niger-Congo", "Bantu", "Latin", ["DR Congo"]),
    ("umb", ["umb"], "Umbundu", "Niger-Congo", "Bantu", "Latin", ["Angola"]),
    ("kmb", ["kmb"], "Kimbundu", "Niger-Congo", "Bantu", "Latin", ["Angola"]),
    ("vmw", ["vmw"], "Makhuwa", "Niger-Congo", "Bantu", "Latin", ["Mozambique"]),
    ("twi", ["aka_asante"], "Twi (Akan)", "Niger-Congo", "Kwa", "Latin", ["Ghana"]),
    ("ewe", ["ewe"], "Ewe", "Niger-Congo", "Kwa", "Latin", ["Ghana (Volta)", "Togo"]),
    ("gaa", ["gaa"], "Ga", "Niger-Congo", "Kwa", "Latin", ["Ghana (Accra)"]),
    ("fon", ["fon"], "Fon", "Niger-Congo", "Kwa", "Latin", ["Benin"]),
    ("yor", ["yor"], "Yoruba", "Niger-Congo", "Volta-Niger", "Latin", ["Nigeria (southwest)", "Benin"]),
    ("ibo", ["ibo"], "Igbo", "Niger-Congo", "Volta-Niger", "Latin", ["Nigeria (southeast)"]),
    ("bin", ["bin"], "Edo", "Niger-Congo", "Volta-Niger", "Latin", ["Nigeria (Edo State)"]),
    ("tiv", ["tiv"], "Tiv", "Niger-Congo", "Benue-Congo (non-Bantu)", "Latin", ["Nigeria (Benue State)"]),
    ("wol", ["wol"], "Wolof", "Niger-Congo", "Atlantic", "Latin", ["Senegal", "Gambia"]),
    ("fuc", ["fuc"], "Pulaar (Fula)", "Niger-Congo", "Atlantic", "Latin", ["Senegal", "Mauritania", "Guinea"]),
    ("srr", ["srr"], "Serer", "Niger-Congo", "Atlantic", "Latin", ["Senegal"]),
    ("tem", ["tem"], "Temne", "Niger-Congo", "Atlantic", "Latin", ["Sierra Leone"]),
    ("bam", ["bam"], "Bambara", "Niger-Congo", "Mande", "Latin", ["Mali"]),
    ("men", ["men"], "Mende", "Niger-Congo", "Mande", "Latin", ["Sierra Leone"]),
    ("sus", ["sus"], "Susu", "Niger-Congo", "Mande", "Latin", ["Guinea"]),
    ("snk", ["snk"], "Soninke", "Niger-Congo", "Mande", "Latin", ["Mali", "Senegal", "Mauritania"]),
    ("mos", ["mos"], "Mossi (Mooré)", "Niger-Congo", "Gur", "Latin", ["Burkina Faso"]),
    ("dag", ["dag"], "Dagbani", "Niger-Congo", "Gur", "Latin", ["Ghana (north)"]),
    ("sag", ["sag"], "Sango", "Niger-Congo", "Ubangian", "Latin", ["Central African Republic"]),

    # ---------------- Smaller families ----------------
    ("kau", ["knc"], "Kanuri", "Nilo-Saharan", "Saharan", "Latin", ["Nigeria (Borno)", "Niger", "Chad"]),
    ("kat", ["kat"], "Georgian", "Kartvelian", "Kartvelian", "Georgian", ["Georgia"]),
    ("abk", ["abk"], "Abkhaz", "Northwest Caucasian", "Northwest Caucasian", "Cyrillic", ["Georgia (Abkhazia)"]),
    ("eus", ["eus"], "Basque", "Language isolates", "Isolate", "Latin",
     ["Spain (Basque Country, Navarre)", "France (Northern Basque Country)"]),

    # ---------------- Indigenous languages of the Americas & Arctic ----------------
    ("kal", ["kal"], "Greenlandic", "Eskimo-Aleut", "Inuit", "Latin", ["Greenland"]),
    ("iku", ["ike"], "Inuktitut", "Eskimo-Aleut", "Inuit", "Canadian Syllabics", ["Canada (Nunavut, Nunavik)"]),
    ("nav", ["nav"], "Navajo", "Na-Dene", "Athabaskan", "Latin", ["United States (Navajo Nation)"]),
    ("chr", ["chr"], "Cherokee", "Iroquoian", "Iroquoian", "Cherokee", ["United States (Oklahoma, North Carolina)"]),
    ("oji", ["ojb"], "Ojibwe", "Algic", "Algonquian", "Latin", ["Canada", "United States (Great Lakes)"]),
    ("que", ["quz"], "Quechua", "Quechuan", "Quechuan", "Latin", ["Peru", "Bolivia", "Ecuador"]),
    ("aym", ["ayr"], "Aymara", "Aymaran", "Aymaran", "Latin", ["Bolivia", "Peru"]),
    ("grn", ["gug"], "Guarani", "Tupian", "Tupi-Guarani", "Latin", ["Paraguay", "Bolivia", "Argentina (Corrientes)"]),
    ("yua", ["yua"], "Yucatec Maya", "Mayan", "Mayan", "Latin", ["Mexico (Yucatán)"]),
    ("quc", ["quc"], "K'iche'", "Mayan", "Mayan", "Latin", ["Guatemala"]),
    ("kek", ["kek"], "Q'eqchi'", "Mayan", "Mayan", "Latin", ["Guatemala", "Belize"]),
    ("mam", ["mam"], "Mam", "Mayan", "Mayan", "Latin", ["Guatemala", "Mexico (Chiapas)"]),
    ("tzh", ["tzh"], "Tzeltal", "Mayan", "Mayan", "Latin", ["Mexico (Chiapas)"]),
    ("nah", ["nhn"], "Nahuatl", "Uto-Aztecan", "Aztecan", "Latin", ["Mexico"]),
    ("arn", ["arn"], "Mapudungun", "Araucanian", "Araucanian", "Latin", ["Chile", "Argentina"]),

    # ---------------- Creoles & pidgins ----------------
    ("hat", ["hat_kreyol"], "Haitian Creole", "Creoles & pidgins", "French-based", "Latin", ["Haiti"]),
    ("crs", ["crs"], "Seychellois Creole", "Creoles & pidgins", "French-based", "Latin", ["Seychelles"]),
    ("kea", ["kea"], "Cape Verdean Creole", "Creoles & pidgins", "Portuguese-based", "Latin", ["Cape Verde"]),
    ("kri", ["kri"], "Krio", "Creoles & pidgins", "English-based", "Latin", ["Sierra Leone"]),
    ("pcm", ["pcm"], "Nigerian Pidgin", "Creoles & pidgins", "English-based", "Latin", ["Nigeria"]),
    ("tpi", ["tpi"], "Tok Pisin", "Creoles & pidgins", "English-based", "Latin", ["Papua New Guinea"]),
    ("bis", ["bis"], "Bislama", "Creoles & pidgins", "English-based", "Latin", ["Vanuatu"]),
    ("pis", ["pis"], "Pijin", "Creoles & pidgins", "English-based", "Latin", ["Solomon Islands"]),
]
