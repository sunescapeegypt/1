import os
import urllib.parse

base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'articles'))
logo_url = 'https://z-cdn-media.chatglm.cn/files/2cad6afc-89dc-41d7-8c39-8b923db14da0.png?auth_key=1878969099-f10420ff4ea94384b90d401ea38b34cf-0-99fa6b0856cca215b98eb5a45830c314'

languages = {
    'ar': {
        'dir': 'rtl',
        'locale': 'ar_EG',
        'home': 'الرئيسية',
        'articles': 'المقالات',
        'back_to_articles': 'العودة إلى المقالات',
        'share_text': 'شارك هذا المقال',
        'section1_title': 'لمحة عن الرحلة',
        'section2_title': 'أبرز ما ستشاهده',
        'section3_title': 'نصائح مهمة',
        'home_url_text': 'الرئيسية',
        'articles_url_text': 'المقالات',
        'btn_back': 'العودة للمقالات',
        'book_label': 'احجز عبر واتساب'
    },
    'en': {
        'dir': 'ltr',
        'locale': 'en_US',
        'home': 'Home',
        'articles': 'Articles',
        'back_to_articles': 'Back to Articles',
        'share_text': 'Share this article',
        'section1_title': 'Trip Overview',
        'section2_title': 'Highlights',
        'section3_title': 'Travel Tips',
        'home_url_text': 'Home',
        'articles_url_text': 'Articles',
        'btn_back': 'Back to Articles',
        'book_label': 'Book via WhatsApp'
    },
    'fr': {
        'dir': 'ltr',
        'locale': 'fr_FR',
        'home': 'Accueil',
        'articles': 'Articles',
        'back_to_articles': 'Retour aux articles',
        'share_text': 'Partager cet article',
        'section1_title': 'Aperçu du voyage',
        'section2_title': 'Points forts',
        'section3_title': 'Conseils de voyage',
        'home_url_text': 'Accueil',
        'articles_url_text': 'Articles',
        'btn_back': 'Retour aux articles',
        'book_label': 'Réserver sur WhatsApp'
    },
    'de': {
        'dir': 'ltr',
        'locale': 'de_DE',
        'home': 'Start',
        'articles': 'Artikel',
        'back_to_articles': 'Zurück zu den Artikeln',
        'share_text': 'Diesen Artikel teilen',
        'section1_title': 'Reiseübersicht',
        'section2_title': 'Highlights',
        'section3_title': 'Reisetipps',
        'home_url_text': 'Start',
        'articles_url_text': 'Artikel',
        'btn_back': 'Zurück zu den Artikeln',
        'book_label': 'Via WhatsApp buchen'
    }
}

pages = [
    {
        'slug': 'alexandria',
        'image': 'https://images.unsplash.com/photo-1518308845775-39f7b1b3f0a1?q=80&w=1200&h=630&fit=crop',
        'titles': {
            'ar': 'الإسكندرية: عروس البحر المتوسط',
            'en': 'Alexandria: Bride of the Mediterranean',
            'fr': 'Alexandrie : Reine de la Méditerranée',
            'de': 'Alexandria: Die Königin des Mittelmeers'
        },
        'description': {
            'ar': 'رحلة يوم كامل إلى الإسكندرية تشمل قلعة قايتباي والكورنيش ومكتبة الإسكندرية في أجواء بحرية أنيقة.',
            'en': 'A full-day Alexandria trip including Qaitbay Citadel, the Corniche, and the Alexandria Library with sea views.',
            'fr': 'Une excursion d’une journée à Alexandrie avec la citadelle de Qaitbay, la Corniche et la Bibliothèque.',
            'de': 'Ein Tagesausflug nach Alexandria mit Qaitbay-Zitadelle, Corniche und Bibliothek mit Meerblick.'
        },
        'keywords': {
            'ar': 'رحلة الإسكندرية, سياحة الإسكندرية, الكورنيش, قلعة قايتباي, مكتبة الإسكندرية',
            'en': 'Alexandria trip, Qaitbay Citadel, Alexandria Library, Mediterranean tour',
            'fr': 'article Alexandrie, citadelle Qaitbay, bibliothèque d’Alexandrie, voyage en Méditerranée',
            'de': 'Alexandria Reise, Qaitbay Zitadelle, Bibliothek von Alexandria, Mittelmeerreise'
        },
        'overview': {
            'ar': 'الإسكندرية واحدة من أجمل الوجهات الساحلية في مصر، تجمع بين التاريخ الغني والشواطئ الهادئة والأسواق التقليدية.',
            'en': 'Alexandria is one of Egypt’s most beautiful coastal destinations, blending rich history with calm beaches and vibrant markets.',
            'fr': 'Alexandrie est l’une des plus belles destinations côtières d’Égypte, alliant histoire et plages paisibles.',
            'de': 'Alexandria ist eines der schönsten Küstenreiseziele Ägyptens, eine Mischung aus Geschichte und ruhigen Stränden.'
        },
        'highlights': {
            'ar': ['قلعة قايتباي التاريخية على البحر.', 'نزهة ممتعة على كورنيش الإسكندرية الشهير.', 'زيارة مكتبة الإسكندرية الحديثة ومتحفها الثقافي.'],
            'en': ['Historic Qaitbay Citadel by the sea.', 'A scenic walk along the famous Alexandria Corniche.', 'Visit the modern Alexandria Library and cultural museum.'],
            'fr': ['La citadelle de Qaitbay au bord de la mer.', 'Promenade sur la célèbre Corniche d’Alexandrie.', 'Visite de la Bibliothèque d’Alexandrie et de son musée.'],
            'de': ['Historische Qaitbay-Zitadelle am Meer.', 'Spaziergang entlang der bekannten Corniche von Alexandria.', 'Besuch der modernen Bibliothek von Alexandria und des Kulturmuseums.']
        },
        'tips': {
            'ar': 'ارتدِ ملابس خفيفة ومريحة، واحجز رحلة صباحية لتجنب حرارة الصيف، وجرب المأكولات البحرية الطازجة على الكورنيش.',
            'en': 'Wear light clothing, book a morning trip to avoid the heat, and taste fresh seafood on the Corniche.',
            'fr': 'Portez des vêtements légers, réservez le matin et goûtez aux fruits de mer frais sur la Corniche.',
            'de': 'Tragen Sie leichte Kleidung, buchen Sie morgens und probieren Sie frische Meeresfrüchte an der Corniche.'
        },
        'extra': {
            'ar': 'رحلة الإسكندرية مثالية للعائلات والأزواج ومحبي التصوير. احجز معنا لتجربة أكثر راحة وفخامة.',
            'en': 'This Alexandria trip is perfect for families, couples, and photographers. Book with us for a smoother luxury experience.',
            'fr': 'Ce voyage à Alexandrie est parfait pour les familles et les couples. Réservez avec nous pour une expérience luxueuse.',
            'de': 'Diese Alexandria-Reise eignet sich perfekt für Familien und Paare. Buchen Sie bei uns für ein luxuriöseres Erlebnis.'
        }
    },
    {
        'slug': 'hurghada',
        'image': 'https://images.unsplash.com/photo-1544551763-46a013bb70d5?q=80&w=1200&h=630&fit=crop',
        'titles': {
            'ar': 'الغردقة: جنة الغوص والشواطئ',
            'en': 'Hurghada: Diving Paradise',
            'fr': 'Hurghada : Paradis de la plongée',
            'de': 'Hurghada: Tauchparadies'
        },
        'description': {
            'ar': 'الغردقة تشتهر بالشعاب المرجانية والمياه الفيروزية. رحلة مثالية لعشاق الغوص والاسترخاء على البحر الأحمر.',
            'en': 'Hurghada is famous for coral reefs and turquoise water. The perfect trip for diving lovers and Red Sea relaxation.',
            'fr': 'Hurghada est célèbre pour ses récifs coralliens et ses eaux turquoise. Idéal pour la plongée.',
            'de': 'Hurghada ist berühmt für Korallenriffe und türkisfarbenes Wasser. Perfekt für Taucher und Entspannung.'
        },
        'keywords': {
            'ar': 'رحلة الغردقة, سياحة الغردقة, الغوص, البحر الأحمر, البلو هول',
            'en': 'Hurghada trip, diving Red Sea, coral reefs, beach holiday',
            'fr': 'voyage Hurghada, plongée, récifs coralliens, vacances plage',
            'de': 'Hurghada Reise, Tauchen, Korallenriffe, Strandurlaub'
        },
        'overview': {
            'ar': 'الغردقة توفر تجربة بحرية استثنائية مع مياه صافية وشواطئ رملية ذهبية، إلى جانب أماكن رائعة للغوص والسباحة.',
            'en': 'Hurghada offers an exceptional seaside experience with clear waters, golden sands, and top diving spots.',
            'fr': 'Hurghada offre une expérience marine exceptionnelle avec des eaux claires et des plages dorées.',
            'de': 'Hurghada bietet ein außergewöhnliches Meererlebnis mit klarem Wasser und goldenen Stränden.'
        },
        'highlights': {
            'ar': ['الغوص في البلو هول ورؤية الشعب المرجانية.', 'استرخاء على شاطئ رملي هادئ.', 'رحلة بحرية مع مشاهدة الدلافين.'],
            'en': ['Diving in the Blue Hole and coral reefs.', 'Relaxing on calm sandy beaches.', 'Boat trip with dolphin watching.'],
            'fr': ['Plongée au Blue Hole et récifs coralliens.', 'Détente sur des plages de sable.', 'Excursion en bateau et observation des dauphins.'],
            'de': ['Tauchen im Blue Hole und den Korallenriffen.', 'Entspannen an ruhigen Sandstränden.', 'Bootstour mit Delfinbeobachtung.']
        },
        'tips': {
            'ar': 'احجز رحلة الغوص مع مرشد محترف، واحضر الكريم الواقي من الشمس، ولا تنسَ الكاميرا تحت الماء.',
            'en': 'Book a dive trip with a professional guide, bring sunscreen, and take an underwater camera.',
            'fr': 'Réservez une plongée avec guide professionnel et emportez de la crème solaire.',
            'de': 'Buchen Sie einen Tauchtrip mit professionellem Guide und nehmen Sie Sonnencreme mit.'
        },
        'extra': {
            'ar': 'الغردقة تناسب العائلات والمجموعات. استمتع بتجربة فاخرة مع السهرات البحرية والمأكولات الطازجة.',
            'en': 'Hurghada is great for families and groups, with luxury evenings and fresh seafood.',
            'fr': 'Hurghada convient aux familles et groupes avec soirées luxueuses et fruits de mer frais.',
            'de': 'Hurghada eignet sich für Familien und Gruppen mit luxuriösen Abenden und frischen Meeresfrüchten.'
        }
    },
    {
        'slug': 'ain-sokhna',
        'image': 'https://images.unsplash.com/photo-1540541338287-41700207dee6?q=80&w=1200&h=630&fit=crop',
        'titles': {
            'ar': 'العين السخنة: أقرب شاطئ إلى القاهرة',
            'en': 'Ain Sokhna: Nearest Beach to Cairo',
            'fr': 'Ain Sokhna : Plage proche du Caire',
            'de': 'Ain Sokhna: Nächster Strand zu Kairo'
        },
        'description': {
            'ar': 'رحلة سريعة إلى العين السخنة تمنحك بحراً هادئاً وشواطئ نظيفة على بعد ساعة ونصف فقط من القاهرة.',
            'en': 'A short trip to Ain Sokhna gives you calm seas and clean beaches just 1.5 hours from Cairo.',
            'fr': 'Une escapade à Ain Sokhna pour des eaux calmes et des plages propres proche du Caire.',
            'de': 'Ein kurzer Ausflug nach Ain Sokhna mit ruhigem Meer und sauberen Stränden nahe Kairo.'
        },
        'keywords': {
            'ar': 'العين السخنة, شواطئ العين السخنة, رحلات قصيرة, القاهر',
            'en': 'Ain Sokhna trip, nearest beach to Cairo, Red Sea getaway',
            'fr': 'voyage Ain Sokhna, plage proche du Caire, escapade mer Rouge',
            'de': 'Ain Sokhna Reise, nächster Strand, Rotes Meer Kurztrip'
        },
        'overview': {
            'ar': 'العين السخنة مثالية للهروب السريع من المدينة، مع مسابح، منتجعات فاخرة، وخيارات بحرية ممتعة.',
            'en': 'Ain Sokhna is perfect for a quick escape from the city, with pools, resorts, and sea activities.',
            'fr': 'Ain Sokhna est parfaite pour une escapade rapide, avec piscines, resorts et activités marines.',
            'de': 'Ain Sokhna ist ideal für einen Kurztrip mit Pools, Resorts und Meeresaktivitäten.'
        },
        'highlights': {
            'ar': ['شاطئ هادئ مناسب للعائلات.', 'منتجعات فاخرة مع خدمات كاملة.', 'مجموعة أنشطة بحرية مثل الزوربينج وركوب القوارب.'],
            'en': ['A calm family-friendly beach.', 'Luxury resorts with full services.', 'Sea activities like zorbing and boat rides.'],
            'fr': ['Plage calme idéale pour les familles.', 'Resorts de luxe avec services complets.', 'Activités marines comme le bateau et le zorbing.'],
            'de': ['Ruhiger Familienstrand.', 'Luxusresorts mit Vollservice.', 'Wasseraktivitäten wie Bootfahren und Zorbing.']
        },
        'tips': {
            'ar': 'احجز مبكراً نهاية الأسبوع، واستمتع بغروب الشمس على البحر، وجرّب مأكولات بحرية خفيفة في المطاعم المحلية.',
            'en': 'Book early on weekends, enjoy sunset views, and try light seafood in local restaurants.',
            'fr': 'Réservez tôt le week-end et profitez du coucher de soleil avec des fruits de mer légers.',
            'de': 'Buchen Sie früh an Wochenenden und genießen Sie den Sonnenuntergang mit Meeresfrüchten.'
        },
        'extra': {
            'ar': 'العين السخنة خيار ممتاز للمجموعات والعائلات التي تريد رحلة سريعة في البحر الأحمر.',
            'en': 'Ain Sokhna is an excellent option for groups and families seeking a quick Red Sea getaway.',
            'fr': 'Ain Sokhna est une excellente option pour les groupes et familles.',
            'de': 'Ain Sokhna ist eine ausgezeichnete Wahl für Gruppen und Familien.'
        }
    },
    {
        'slug': 'arish',
        'image': 'https://images.unsplash.com/photo-1507525428034-b723cf961d3e?q=80&w=1200&h=630&fit=crop',
        'titles': {
            'ar': 'العريش: لؤلؤة سيناء الشمالية',
            'en': 'Arish: Pearl of North Sinai',
            'fr': 'Arish : Perle du Nord-Sinaï',
            'de': 'Arish: Perle Nord-Sinais'
        },
        'description': {
            'ar': 'العريش تقدم شواطئ هادئة وأجواء ساحلية مميزة على البحر الأبيض المتوسط، نزهات طبيعية ومأكولات محلية.',
            'en': 'Arish offers calm beaches and a special coastal vibe on the Mediterranean, natural walks, and local cuisine.',
            'fr': 'Arish offre des plages tranquilles et une ambiance méditerranéenne unique.',
            'de': 'Arish bietet ruhige Strände und eine besondere Mittelmeeratmosphäre.'
        },
        'keywords': {
            'ar': 'رحلة العريش, شواطئ العريش, شمال سيناء, البحر الأبيض المتوسط',
            'en': 'Arish trip, North Sinai beach, Mediterranean coast, quiet resort',
            'fr': 'voyage Arish, plage Sinaï nord, côte méditerranéenne',
            'de': 'Arish Reise, Nord-Sinai Strand, Mittelmeerküste'
        },
        'overview': {
            'ar': 'العريش هي وجهة هادئة لمن يبحث عن شواطئ خالية نسبيًا، وقرى صيد تقليدية، وأجواء البحر المتوسط الهادئة.',
            'en': 'Arish is a peaceful destination for quiet beaches, traditional fishing villages, and Mediterranean calm.',
            'fr': 'Arish est une destination paisible avec des plages tranquilles et des villages de pêche.',
            'de': 'Arish ist ein ruhiges Ziel mit entspannten Stränden und Fischerdörfern.'
        },
        'highlights': {
            'ar': ['شواطئ هادئة وآمنة للعائلات.', 'أنشطة صيد محلية ورحلات بحرية قصيرة.', 'تجربة الأكلات البحرية الطازجة على الساحل.'],
            'en': ['Quiet family-friendly beaches.', 'Local fishing and short boat trips.', 'Fresh seafood dining on the coast.'],
            'fr': ['Plages calmes pour familles.', 'Pêche locale et courtes excursions en bateau.', 'Fruits de mer frais au bord de la mer.'],
            'de': ['Ruhige Strände für Familien.', 'Lokaler Fischfang und kurze Bootsausflüge.', 'Frische Meeresfrüchte an der Küste.']
        },
        'tips': {
            'ar': 'احمل معك واقي شمس، واستفد من الزوارق القصيرة، وزر سوق الأسماك المحلي لمشاهدة الحياة السيناوية.',
            'en': 'Bring sunscreen, take short boat rides, and visit the local fish market to experience Sinai life.',
            'fr': 'Apportez de la crème solaire et visitez le marché aux poissons local.',
            'de': 'Bringen Sie Sonnencreme mit und besuchen Sie den lokalen Fischmarkt.'
        },
        'extra': {
            'ar': 'العريش تمنحك تجربة خط ساحلي مختلف بعيداً عن الازدحام، مع مناظر البحر المتوسط الساحرة.',
            'en': 'Arish gives you a different coastal experience away from busy resorts.',
            'fr': 'Arish offre une expérience côtière différente loin des stations bondées.',
            'de': 'Arish bietet ein anderes Küstenerlebnis abseits stark frequentierter Resorts.'
        }
    },
    {
        'slug': 'sinai',
        'image': 'https://images.unsplash.com/photo-1500534314209-a25ddb2bd429?q=80&w=1200&h=630&fit=crop',
        'titles': {
            'ar': 'سيناء: مغامرة جبال الصحراء',
            'en': 'Sinai: Desert Mountain Adventure',
            'fr': 'Sinaï : Aventure désertique',
            'de': 'Sinai: Wüstenberg-Abenteuer'
        },
        'description': {
            'ar': 'استمتع برحلة إلى سيناء بين جبالها المقدسة، ووادي فيران، ومدينة سانت كاترين الرائعة، مع صور طبيعية ساحرة.',
            'en': 'Enjoy a Sinai trip through its holy mountains, Wadi Feiran, and Saint Catherine town, surrounded by stunning desert scenery.',
            'fr': 'Explorez le Sinaï entre montagnes sacrées, Wadi Feiran et Sainte-Catherine.',
            'de': 'Erleben Sie Sinai mit seinen heiligen Bergen, Wadi Feiran und St. Katharina.'
        },
        'keywords': {
            'ar': 'رحلة سيناء, جبل سيناء, سانت كاترين, وادي فيران, صور سيناء',
            'en': 'Sinai trip, Mount Sinai, St Catherine, desert adventure, Sinai scenery',
            'fr': 'voyage Sinaï, Mont Sinaï, Sainte-Catherine, désert',
            'de': 'Sinai Reise, Berg Sinai, St. Katharina, Wüste'
        },
        'overview': {
            'ar': 'سيناء هي القلب الصحراوي لمصر، تقدم لك رحلات جبلية، ليالي نجوم، ومناظر طبيعية صحراوية لا تُنسى.',
            'en': 'Sinai is Egypt’s desert heart, offering mountain trails, starry nights, and unforgettable desert landscapes.',
            'fr': 'Le Sinaï est le cœur désertique de l’Égypte, avec paysages grandioses et nuits étoilées.',
            'de': 'Sinai ist das Wüstenherz Ägyptens mit Bergpfaden und unvergesslichen Landschaften.'
        },
        'highlights': {
            'ar': ['صعود جبل موسى ومشاهدة شروق الشمس.', 'زيارة دير سانت كاترين التاريخي.', 'تجربة وادي فيران وواحاته الطبيعية.'],
            'en': ['Climb Mount Moses at sunrise.', 'Visit historic St. Catherine Monastery.', 'Explore Wadi Feiran and its natural oasis.'],
            'fr': ['Ascension du mont Sinaï au lever du soleil.', 'Visite du monastère Sainte-Catherine.', 'Découverte du Wadi Feiran.'],
            'de': ['Besteigung des Mosesberges bei Sonnenaufgang.', 'Besuch des Klosters St. Katharina.', 'Erkundung des Wadi Feiran.' ]
        },
        'tips': {
            'ar': 'احمل معك ماءً وملابس دافئة للجبال، وابدأ الصعود قبل الفجر لتفادي الحرارة وتستمتع بالشروق.',
            'en': 'Bring water and warm clothes for the mountains, and start before dawn for sunrise views.',
            'fr': 'Prenez de l’eau et des vêtements chauds pour la montagne et partez avant l’aube.',
            'de': 'Nehmen Sie Wasser und warme Kleidung mit und beginnen Sie vor der Morgendämmerung.'
        },
        'extra': {
            'ar': 'رحلة سيناء هي رحلة روحية وطبيعية، مناسبة لمحبي التصوير والمغامرة مع لمسة عربية أصيلة.',
            'en': 'The Sinai trip is a spiritual desert journey, perfect for photographers and adventure seekers.',
            'fr': 'Le voyage au Sinaï est une expérience spirituelle et naturelle.',
            'de': 'Die Sinai-Reise ist eine spirituelle Naturerfahrung für Abenteuerlustige.'
        }
    },
    {
        'slug': 'wadi-rayan',
        'image': 'https://images.unsplash.com/photo-1506905925346-21bda4d32df4?q=80&w=1200&h=630&fit=crop',
        'titles': {
            'ar': 'وادي الريان: شلالات الصحراء في الفيوم',
            'en': 'Wadi El Rayan: Desert Waterfalls',
            'fr': 'Wadi El Rayan : Cascades du désert',
            'de': 'Wadi El Rayan: Wüstenwasserfälle'
        },
        'description': {
            'ar': 'استمتع بمغامرة وادي الريان في الفيوم بين الشلالات، البحيرات الزرقاء، والطبيعة الصحراوية الخلابة.',
            'en': 'Enjoy Wadi El Rayan in Fayoum with waterfalls, blue lakes, and stunning desert nature.',
            'fr': 'Profitez de Wadi El Rayan avec cascades, lacs bleus et paysages désertiques.',
            'de': 'Genießen Sie Wadi El Rayan mit Wasserfällen, blauen Seen und Wüstenlandschaft.'
        },
        'keywords': {
            'ar': 'وادي الريان, الفيوم, شلالات, بحيرات, سياحة صحراء',
            'en': 'Wadi El Rayan, Fayoum trip, waterfalls, desert lakes',
            'fr': 'Wadi El Rayan, Fayoum, cascades, lacs désertiques',
            'de': 'Wadi El Rayan, Fayoum, Wasserfälle, Wüstenseen'
        },
        'overview': {
            'ar': 'وادي الريان يقدم تناغماً بين مياه واسعة وصحراء ذهبية، مع فرص للتصوير ومشاهدة الطيور المحلية.',
            'en': 'Wadi El Rayan offers a harmony of wide waters and golden desert, with birdwatching and photography spots.',
            'fr': 'Wadi El Rayan offre l’harmonie de l’eau et du désert doré.',
            'de': 'Wadi El Rayan verbindet weites Wasser mit goldenem Wüstensand.'
        },
        'highlights': {
            'ar': ['شلالات طبيعية بين الصخور.', 'بحيرات زرقاء صحراوية للتصوير.', 'مسارات قصيرة وسط الطبيعة الخضراء.'],
            'en': ['Natural waterfalls among rocks.', 'Blue desert lakes and photo spots.', 'Short walking trails in green nature.'],
            'fr': ['Cascades naturelles.', 'Lacs bleus et paysages photogéniques.', 'Sentiers courts dans la nature verte.'],
            'de': ['Natürliche Wasserfälle.', 'Blaue Seen und Foto-Spots.', 'Kurze Wanderwege in grüner Natur.']
        },
        'tips': {
            'ar': 'ارتدِ قبعة وواقي شمس، واحمل كاميرا تصوير، واختر رحلة صباحية لطقس أكثر اعتدالاً.',
            'en': 'Wear a hat and sunscreen, bring your camera, and choose a morning trip for milder weather.',
            'fr': 'Portez un chapeau et de la crème solaire et partez le matin.',
            'de': 'Tragen Sie einen Hut und Sonnencreme und fahren Sie morgens los.'
        },
        'extra': {
            'ar': 'هذه الرحلة مناسبة لمحبّي الطبيعة والهدوء، مع تجربة صحراوية مميزة بالقرب من القاهرة.',
            'en': 'This trip is ideal for nature lovers seeking quiet desert scenery near Cairo.',
            'fr': 'Ce voyage convient aux amoureux de la nature et du calme.',
            'de': 'Diese Reise ist ideal für Naturliebhaber und Ruhe suchende.'
        }
    },
    {
        'slug': 'china',
        'image': 'https://images.unsplash.com/photo-1508804185872-d7badad00f7d?q=80&w=1200&h=630&fit=crop',
        'titles': {
            'ar': 'الصين: رحلة حضارة وتاريخ',
            'en': 'China: Civilization & History Journey',
            'fr': 'Chine : Voyage entre histoire et modernité',
            'de': 'China: Reise zwischen Geschichte und Moderne'
        },
        'description': {
            'ar': 'رحلة إلى الصين تستكشف سور الصين العظيم، المدينة المحرمة، والأسواق العتيقة في بكين وشنغهاي.',
            'en': 'A China journey exploring the Great Wall, Forbidden City, and historic markets in Beijing and Shanghai.',
            'fr': 'Voyage en Chine entre la Grande Muraille, la Cité Interdite, et les marchés traditionnels.',
            'de': 'China-Reise mit Großer Mauer, Verbotener Stadt und historischen Märkten.'
        },
        'keywords': {
            'ar': 'رحلة الصين, سور الصين العظيم, المدينة المحرمة, سياحة الصين, شنغهاي',
            'en': 'China trip, Great Wall, Forbidden City, Beijing travel',
            'fr': 'voyage Chine, Grande Muraille, Cité interdite, Pékin',
            'de': 'China Reise, Chinesische Mauer, Verbotene Stadt, Peking'
        },
        'overview': {
            'ar': 'الصين تدمج التاريخ القديم مع المدن المستقبلية، من المعابد العريقة إلى ناطحات السحاب الحديثة.',
            'en': 'China blends ancient history with futuristic cities, from sacred temples to towering skyscrapers.',
            'fr': 'La Chine allie histoire ancienne et villes futuristes.',
            'de': 'China verbindet alte Geschichte mit futuristischen Städten.'
        },
        'highlights': {
            'ar': ['سور الصين العظيم الرائع.', 'زيارة المدينة المحرمة في بكين.', 'جولة تسوق ليلية في شنغهاي الحديثة.'],
            'en': ['The spectacular Great Wall.', 'Visit the Forbidden City in Beijing.', 'Night shopping in modern Shanghai.'],
            'fr': ['La Grande Muraille spectaculaire.', 'Visite de la Cité Interdite.', 'Shopping nocturne à Shanghai.'],
            'de': ['Die spektakuläre Chinesische Mauer.', 'Besuch der Verbotenen Stadt.', 'Nächtlicher Einkaufsbummel in Shanghai.']
        },
        'tips': {
            'ar': 'احجز تذاكر المعالم مسبقاً، واحمل بطاقة دفع دولية، وجرب الأطباق المحلية مثل الديم سام والنودلز.',
            'en': 'Book attractions in advance, carry an international card, and try local dim sum and noodles.',
            'fr': 'Réservez à l’avance et goûtez dim sum et nouilles.',
            'de': 'Buchen Sie Sehenswürdigkeiten im Voraus und probieren Sie Dim Sum und Nudeln.'
        },
        'extra': {
            'ar': 'رحلة الصين مناسبة لعشاق الثقافة، التسوق، وتذوق الأطعمة العالمية.',
            'en': 'This China trip is perfect for culture fans, shoppers, and food lovers.',
            'fr': 'Ce voyage en Chine est parfait pour les amateurs de culture et de shopping.',
            'de': 'Diese China-Reise ist ideal für Kultur- und Einkaufsfans.'
        }
    },
    {
        'slug': 'malaysia',
        'image': 'https://images.unsplash.com/photo-1525625293386-3f8f99389edd?q=80&w=1200&h=630&fit=crop',
        'titles': {
            'ar': 'ماليزيا: سحر الغابات والجزر',
            'en': 'Malaysia: Tropical Island Magic',
            'fr': 'Malaisie : Magie des îles tropicales',
            'de': 'Malaysia: Tropisches Inselparadies'
        },
        'description': {
            'ar': 'استمتع بجولة بين كوالالمبور وحدائق البتروناس وشواطئ لانكاوي الغنية بالطبيعة.',
            'en': 'Enjoy a tour from Kuala Lumpur to Petronas Gardens and the lush beaches of Langkawi.',
            'fr': 'Visitez Kuala Lumpur, les tours Petronas et les plages de Langkawi.',
            'de': 'Erleben Sie Kuala Lumpur, die Petronas Towers und Langkawi Strände.'
        },
        'keywords': {
            'ar': 'رحلة ماليزيا, كوالالمبور, لنكاوي, مرتفعات كاميرون, جزر استوائية',
            'en': 'Malaysia trip, Kuala Lumpur, Langkawi, tropical islands',
            'fr': 'voyage Malaisie, Kuala Lumpur, Langkawi, îles tropicales',
            'de': 'Malaysia Reise, Kuala Lumpur, Langkawi, tropische Inseln'
        },
        'overview': {
            'ar': 'ماليزيا تُقدم تجربة فريدة بين المدن الحديثة، الغابات المطيرة، والمنتجعات الساحلية.',
            'en': 'Malaysia delivers a unique experience of modern cities, rainforests, and coastal resorts.',
            'fr': 'La Malaisie offre une expérience entre villes modernes et jungles tropicales.',
            'de': 'Malaysia bietet moderne Städte, Regenwälder und Küstenresorts.'
        },
        'highlights': {
            'ar': ['زيارة برجي بتروناس الرائعين.', 'غابة الشلالات في مرتفعات كاميرون.', 'شواطئ لانكاوي الاستوائية.'],
            'en': ['Visit the Petronas Twin Towers.', 'Explore waterfalls in Cameron Highlands.', 'Relax on Langkawi’s tropical beaches.'],
            'fr': ['Tour Petronas et architecture moderne.', 'Chutes d’eau à Cameron Highlands.', 'Plages tropicales de Langkawi.'],
            'de': ['Petronas Zwillingstürme.', 'Wasserfälle in den Cameron Highlands.', 'Tropische Strände in Langkawi.']
        },
        'tips': {
            'ar': 'احمل معك مظلة خفيفة للمطر الصيفي، وجرب الأطعمة المحلية مثل ناسي ليماك والتشو تشيكن.',
            'en': 'Carry a light umbrella for summer rain and try nasi lemak and chicken satay.',
            'fr': 'Prenez un parapluie léger et goûtez nasi lemak.',
            'de': 'Nehmen Sie einen leichten Regenschirm mit und probieren Sie Nasi Lemak.'
        },
        'extra': {
            'ar': 'ماليزيا مناسبة لجميع أنواع السياحة من تسوق حضري إلى استرخاء بحري في جزر بانكور.',
            'en': 'Malaysia suits urban shopping and island relaxation alike.',
            'fr': 'La Malaisie convient au shopping urbain et à la détente insulaire.',
            'de': 'Malaysia eignet sich für Stadtshopping und Inselentspannung.'
        }
    }
]

html_template = '''<!DOCTYPE html>
<html lang="{lang}" dir="{dir}">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{page_title} | Sun Escape Egypt</title>
    <meta name="description" content="{meta_description}">
    <meta name="keywords" content="{meta_keywords}">
    <meta name="author" content="Sun Escape Egypt">
    <meta name="robots" content="index, follow">
    <meta name="canonical" href="https://sunescape-egypt.com/articles/{lang}/{slug}.html">
    <meta property="og:title" content="{page_title} | Sun Escape Egypt">
    <meta property="og:description" content="{meta_description}">
    <meta property="og:image" content="{image}">
    <meta property="og:type" content="article">
    <meta property="og:url" content="https://sunescape-egypt.com/articles/{lang}/{slug}.html">
    <meta property="og:locale" content="{locale}">
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="{page_title} | Sun Escape Egypt">
    <meta name="twitter:description" content="{meta_description}">
    <meta name="twitter:image" content="{image}">
    <script type="application/ld+json">
    {{
      "@context": "https://schema.org",
      "@type": "BlogPosting",
      "headline": "{page_title}",
      "description": "{meta_description}",
      "image": "{image}",
      "datePublished": "2026-05-20",
      "author": {{
        "@type": "Organization",
        "name": "Sun Escape Egypt"
      }}
    }}
    </script>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Cairo:wght@300;400;600;800&family=Poppins:wght@300;400;600;800&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <style>
        :root {{ --gold: #D4AF37; --bg-dark: #0f172a; --text-light: #ffffff; --border-glass: rgba(255,255,255,0.15); }}
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{ background: var(--bg-dark); color: var(--text-light); font-family: '{font_family}', sans-serif; line-height: 1.7; }}
        a {{ color: inherit; text-decoration: none; }}
        header {{ position: fixed; width: 100%; top: 0; z-index: 1000; padding: 15px 0; background: rgba(15,23,42,0.95); backdrop-filter: blur(10px); border-bottom: 1px solid rgba(255,255,255,0.1); }}
        .container {{ max-width: 1100px; margin: 0 auto; padding: 0 20px; }}
        .header-content {{ display: flex; justify-content: space-between; align-items: center; gap: 15px; flex-wrap: wrap; }}
        .logo-img {{ height: 50px; width: auto; }}
        [dir='rtl'] .logo-img {{ margin-left: 12px; }}
        [dir='ltr'] .logo-img {{ margin-right: 12px; }}
        .logo {{ display: inline-flex; align-items: center; gap: 12px; font-weight: 800; color: var(--gold); }}
        .nav-menu {{ display: flex; gap: 18px; flex-wrap: wrap; align-items: center; }}
        .nav-link {{ color: #fff; font-weight: 600; transition: 0.3s; }}
        .nav-link:hover, .nav-link.active {{ color: var(--gold); }}
        .lang-selector {{ position: fixed; top: 90px; right: 20px; z-index: 1001; background: rgba(0,0,0,0.6); backdrop-filter: blur(5px); padding: 8px; border-radius: 30px; display: flex; gap: 5px; border: 1px solid rgba(255,255,255,0.2); }}
        .lang-btn {{ background: transparent; color: #fff; border: none; width: 35px; height: 35px; border-radius: 50%; cursor: pointer; font-weight: bold; transition: 0.3s; }}
        .lang-btn:hover, .lang-btn.active {{ background: var(--gold); color: #000; }}
        .breadcrumb {{ margin-top: 90px; padding: 18px 0; color: #ccc; font-size: 0.95rem; }}
        .article {{ padding: 40px 0; }}
        .article-title {{ font-size: 2.8rem; margin-bottom: 20px; color: var(--gold); }}
        .article-meta {{ display: flex; flex-wrap: wrap; gap: 20px; color: #aaa; font-size: 0.95rem; margin-bottom: 25px; }}
        .article-image {{ width: 100%; height: 420px; border-radius: 20px; object-fit: cover; margin-bottom: 30px; }}
        .article-content p {{ margin-bottom: 22px; color: #ddd; font-size: 1.05rem; }}
        .article-content h2 {{ margin-top: 40px; margin-bottom: 18px; color: var(--gold); font-size: 2rem; }}
        .article-list {{ display: grid; grid-template-columns: repeat(auto-fit,minmax(280px,1fr)); gap: 20px; }}
        .article-list li {{ margin-bottom: 10px; color: #ddd; }}
        .button-row {{ display: flex; flex-wrap: wrap; gap: 15px; margin-top: 30px; }}
        .btn-primary {{ display: inline-flex; align-items: center; gap: 10px; background: linear-gradient(135deg, #D4AF37, #F3E5AB); color: #000; padding: 14px 22px; border-radius: 999px; border: none; cursor: pointer; font-weight: 700; transition: transform 0.3s; }}
        .btn-primary:hover {{ transform: translateY(-2px); }}
        .btn-whatsapp {{ display: inline-flex; align-items: center; gap: 10px; background: #25D366; color: #fff; padding: 14px 22px; border-radius: 999px; border: none; cursor: pointer; font-weight: 700; transition: transform 0.3s; }}
        .btn-whatsapp:hover {{ transform: translateY(-2px); filter: brightness(1.05); }}
        footer {{ margin-top: 50px; padding: 30px 0; border-top: 1px solid rgba(255,255,255,0.08); text-align: center; color: #999; }}
        @media (max-width: 860px) {{ .header-content {{ flex-direction: column; align-items: stretch; }} .lang-selector {{ top: 140px; right: 20px; }} }}
    </style>
</head>
<body>
    <div class="lang-selector">
        {lang_buttons}
    </div>
    <header>
        <div class="container">
            <div class="header-content">
                <a href="../../index.html" class="logo">
                    <img src="{logo_url}" alt="Sun Escape Egypt" class="logo-img">
                    Sun Escape Egypt
                </a>
                <ul class="nav-menu">
                    <li><a href="../../index.html" class="nav-link">{home}</a></li>
                    <li><a href="../articles-{lang}.html" class="nav-link active">{articles}</a></li>
                </ul>
            </div>
        </div>
    </header>
    <div class="container">
        <div class="breadcrumb">
            <a href="../../index.html">{home}</a> / <a href="../articles-{lang}.html">{articles}</a> / {page_title}
        </div>
        <article class="article">
            <div class="article-header">
                <h1 class="article-title">{page_title}</h1>
                <div class="article-meta">
                    <span>{section1_heading}</span>
                    <span>{lang_label}</span>
                    <span>2026</span>
                </div>
                <img src="{image}" alt="{page_title}" class="article-image">
            </div>
            <div class="article-content">
                <p>{overview}</p>
                <h2>{section2_title}</h2>
                <ul class="article-list">
                    {highlights}
                </ul>
                <h2>{section3_title}</h2>
                <p>{tips}</p>
                <p>{extra}</p>
            </div>
            <div class="button-row">
                <a href="../articles-{lang}.html" class="btn-primary">{btn_back}</a>
                <a href="{whatsapp_url}" class="btn-whatsapp" target="_blank" rel="noopener noreferrer">
                    <i class="fab fa-whatsapp"></i> {book_label}
                </a>
            </div>
        </article>
    </div>
    <footer>
        <div class="container">&copy; 2026 Sun Escape Egypt. {back_to_articles}</div>
    </footer>
    <script>
        function changeLang(event, lang) {{
            document.querySelectorAll('.lang-btn').forEach(btn => btn.classList.remove('active'));
            if (event && event.target) event.target.classList.add('active');
            const langMap = {{
                'ar': '../ar/{slug}.html',
                'en': '../en/{slug}.html',
                'fr': '../fr/{slug}.html',
                'de': '../de/{slug}.html'
            }};
            window.location.href = langMap[lang];
        }}
    </script>
</body>
</html>'''

for page in pages:
    for lang, info in languages.items():
        lang_buttons = []
        for code, button_label in [('ar', 'العربية'), ('en', 'EN'), ('fr', 'FR'), ('de', 'DE')]:
            active_class = ' active' if lang == code else ''
            lang_buttons.append(f'<button class="lang-btn{active_class}" onclick="changeLang(event, \'{code}\')">{button_label}</button>')
        lang_buttons = '\n        '.join(lang_buttons)

        page_title = page['titles'][lang]
        overview = page['overview'][lang]
        highlights = '\n                    '.join(f'<li>{item}</li>' for item in page['highlights'][lang])
        tips = page['tips'][lang]
        extra = page['extra'][lang]
        meta_description = page['description'][lang]
        meta_keywords = page['keywords'][lang]

        whatsapp_text_templates = {
            'ar': 'مرحباً، أريد حجز رحلة {}.',
            'en': 'Hello, I would like to book the {} trip.',
            'fr': 'Bonjour, je souhaite réserver le voyage {}.',
            'de': 'Hallo, ich möchte die Reise {} buchen.'
        }
        whatsapp_url = 'https://wa.me/201229017566?text=' + urllib.parse.quote(whatsapp_text_templates[lang].format(page_title))

        if lang == 'ar':
            font_family = 'Cairo'
            section1_heading = 'معلومات الرحلة'
            lang_label = 'العربية'
        elif lang == 'en':
            font_family = 'Poppins'
            section1_heading = 'Trip Snapshot'
            lang_label = 'English'
        elif lang == 'fr':
            font_family = 'Poppins'
            section1_heading = 'Aperçu du voyage'
            lang_label = 'Français'
        else:
            font_family = 'Poppins'
            section1_heading = 'Reiseübersicht'
            lang_label = 'Deutsch'

        html = html_template.format(
            lang=lang,
            dir=info['dir'],
            page_title=page_title,
            meta_description=meta_description,
            meta_keywords=meta_keywords,
            image=page['image'],
            locale=info['locale'],
            font_family=font_family,
            lang_buttons=lang_buttons,
            logo_url=logo_url,
            home=info['home'],
            articles=info['articles'],
            section1_heading=section1_heading,
            lang_label=lang_label,
            overview=overview,
            section2_title=info['section2_title'],
            highlights=highlights,
            section3_title=info['section3_title'],
            tips=tips,
            extra=extra,
            btn_back=info['btn_back'],
            book_label=info['book_label'],
            whatsapp_url=whatsapp_url,
            back_to_articles=info['back_to_articles'],
            slug=page['slug']
        )

        target_dir = os.path.join(base_dir, lang)
        os.makedirs(target_dir, exist_ok=True)
        file_path = os.path.join(target_dir, f"{page['slug']}.html")
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(html)
        print(f'Created {file_path}')
