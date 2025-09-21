def choose_avatar():
    avatar_files = ["assets/avatar1.gif", "assets/avatar2.gif", "assets/avatar3.gif"]
    avatars = []
    for f in avatar_files:
        try:
            img = pygame.image.load(f)
            img = pygame.transform.scale(img, (60, 60))
        except Exception:
            img = pygame.Surface((60, 60), pygame.SRCALPHA)
            img.fill((0,0,0,0))
            pygame.draw.circle(img, (128,128,128), (30,30), 28)
        avatars.append(img)
    selected = 0
    choosing = True
    while choosing:
        screen.fill((220, 220, 255))
        draw_text("Choose Your Avatar", BIGFONT, (0,0,128), WIDTH//2, 80, center=True)
        for i, avatar in enumerate(avatars):
            x = WIDTH//2 - 120 + i*120
            y = HEIGHT//2
            screen.blit(avatar, (x, y))
            pygame.draw.rect(screen, (0,128,0) if i==selected else (128,128,128), (x-5, y-5, 70, 70), 3)
        draw_text("Use arrow keys, Enter to select", FONT, (128,0,0), WIDTH//2, HEIGHT//2+100, center=True)
        pygame.display.flip()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    selected = (selected-1)%len(avatars)
                elif event.key == pygame.K_RIGHT:
                    selected = (selected+1)%len(avatars)
                elif event.key == pygame.K_RETURN:
                    choosing = False
    return avatar_files[selected]
def play_sound(event_type):
    # Simple sound effect using pygame
    if event_type == "unlock":
        pygame.mixer.Sound.play(pygame.mixer.Sound(pygame.mixer.get_init() and pygame.mixer.Sound(pygame.mixer.Sound(buffer=b'\x00'*1000))))
    elif event_type == "complete":
        pygame.mixer.Sound.play(pygame.mixer.Sound(pygame.mixer.get_init() and pygame.mixer.Sound(pygame.mixer.Sound(buffer=b'\x01'*1000))))

def show_state_info(state):
    # Read info from file
    try:
        with open('assets/state_info.txt', 'r') as f:
            info_lines = f.readlines()
        info_dict = {}
        for line in info_lines:
            if ':' in line:
                k, v = line.split(':', 1)
                info_dict[k.strip()] = v.strip()
        info = info_dict.get(state, "No info available.")
    except Exception:
        info = "No info available."
    # Pop-up box
    box_rect = pygame.Rect(WIDTH//2-200, HEIGHT//2-100, 400, 200)
    pygame.draw.rect(screen, (255, 255, 200), box_rect, border_radius=20)
    pygame.draw.rect(screen, (128, 128, 0), box_rect, 4, border_radius=20)
    draw_text(state, BIGFONT, (128,0,0), WIDTH//2, HEIGHT//2-60, center=True)
    draw_text(info, FONT, (0,0,128), WIDTH//2, HEIGHT//2, center=True)
    draw_text("Click to continue", FONT, (128,0,0), WIDTH//2, HEIGHT//2+60, center=True)
    pygame.display.flip()
    waiting = True
    while waiting:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                waiting = False
def show_map(visited, current_state=None, loading=False):
    # Load map image
    map_img = pygame.image.load('assets/south_india_map.jpg')
    map_img = pygame.transform.scale(map_img, (500, 500))
    screen.fill((220, 220, 255))
    screen.blit(map_img, (WIDTH//2-250, 50))
    # Dummy state positions (should be replaced with actual coordinates on the map)
    # Updated coordinates based on map placement and scaling
    state_pos = {
        "Andhra Pradesh": (WIDTH//2-250+370, 50+220),
        "Karnataka": (WIDTH//2-250+180, 50+320),
        "Kerala": (WIDTH//2-250+120, 50+410),
        "Tamil Nadu": (WIDTH//2-250+420, 50+370),
        "Telangana": (WIDTH//2-250+320, 50+140),
        "Puducherry": (WIDTH//2-250+440, 50+440)
    }
    # Load player icon
    global PLAYER_AVATAR
    try:
        player_icon = pygame.image.load(PLAYER_AVATAR)
        player_icon = pygame.transform.scale(player_icon, (40, 40))
    except Exception:
        player_icon = pygame.Surface((40, 40), pygame.SRCALPHA)
        player_icon.fill((0,0,0,0))
        pygame.draw.circle(player_icon, (128,128,128), (20,20), 18)
    # Animation for completed state
    pulse_frames = 10
    for state, pos in state_pos.items():
        if state in visited:
            # Pulse animation for newly completed state
            for frame in range(pulse_frames if state == current_state else 1):
                radius = 30 + (frame*3 if state == current_state else 0)
                color = (0, 200, 0) if not state == current_state else (0, 255, 0)
                pygame.draw.circle(screen, color, pos, radius)
                if state == current_state:
                    screen.blit(player_icon, (pos[0]-20, pos[1]-20))
                pygame.display.flip()
                if state == current_state:
                    pygame.time.wait(40)
        elif state == current_state:
            pygame.draw.circle(screen, (255, 220, 0), pos, 30)
            screen.blit(player_icon, (pos[0]-20, pos[1]-20))
    if loading:
        draw_text("Tracking your location...", BIGFONT, (128,0,0), WIDTH//2, 570, center=True)
        # Simple loading animation
        for i in range(20):
            draw_text("Loading"+"."*(i%4), FONT, (128,0,0), WIDTH//2, 520, center=True)
            pygame.display.flip()
            pygame.time.wait(120)
    else:
        pygame.display.flip()
        pygame.time.wait(1200)

import pygame
import sys
try:
    import geocoder
except ImportError:
    geocoder = None

pygame.init()
WIDTH, HEIGHT = 900, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("South India Tour")

FONT = pygame.font.SysFont(None, 32)
BIGFONT = pygame.font.SysFont(None, 48)

# Demo state data: extend/replace for more states/questions
STATE_DATA = {
    "Andhra Pradesh": {
        "neighbours":["Karnataka","Tamil Nadu","Telangana","Kerala","Puducherry"],
        "pincodes":["522020"],
        "Temples": [
            {"q": "Which temple in Andhra Pradesh is located on the Tirumala hills?",
             "options": ["Kanaka Durga Temple", "Simhachalam Temple", "Tirumala Venkateswara Temple"], "answer": 2},
            {"q": "Kanaka Durga Temple is located in which city?",
             "options": ["Vijayawada", "Visakhapatnam", "Tirupati"], "answer": 0},
            {"q": "Simhachalam Temple is dedicated to which deity?",
             "options": ["Shiva", "Varaha Lakshmi Narasimha", "Durga"], "answer": 1},
            {"q": "Which temple is known as 'Srisailam Mallikarjuna Temple'?",
             "options": ["Jyotirlinga of Shiva", "Temple of Vishnu", "Temple of Durga"], "answer": 0},
            {"q": "Draksharamam temple is dedicated to which god?",
             "options": ["Shiva", "Vishnu", "Ganesha"], "answer": 0},
            {"q": "Which temple is known for its annual Brahmotsavam festival?",
             "options": ["Tirumala Venkateswara Temple", "Kanaka Durga Temple", "Simhachalam Temple"], "answer": 0},
            {"q": "Which temple is also called 'Dakshina Kasi'?",
             "options": ["Srisailam Temple", "Annavaram Temple", "Tirupati Temple"], "answer": 0},
            {"q": "Which deity is worshipped at Annavaram Satyanarayana Temple?",
             "options": ["Satyanarayana Swamy", "Lord Rama", "Shiva"], "answer": 0},
            {"q": "Which temple is situated at Lepakshi?",
             "options": ["Veerabhadra Temple", "Durga Temple", "Narasimha Temple"], "answer": 0},
            {"q": "Which temple has the largest functioning kitchen in Andhra Pradesh?",
             "options": ["Tirupati Temple", "Srisailam Temple", "Kanaka Durga Temple"], "answer": 0}
        ],
        "HistoricalPlaces": [
            {"q": "Charminar-like structure in Kurnool?", "options": ["Konda Reddy Fort", "Golconda Fort", "Nagarjunakonda"], "answer": 0},
            {"q": "Lepakshi is famous for?", "options": ["Paintings", "Fort", "Lake"], "answer": 0},
            {"q": "Nagarjunakonda is famous for?", "options": ["Buddhist Remains", "Hindu Temples", "Jain Temples"], "answer": 0},
            {"q": "Amaravati was capital of?", "options": ["Satavahanas", "Mauryas", "Guptas"], "answer": 0},
            {"q": "Which fort is in Vizianagaram?", "options": ["Vizianagaram Fort", "Golconda Fort", "Konda Reddy Fort"], "answer": 0},
            {"q": "Undavalli Caves are dedicated to?", "options": ["Vishnu", "Shiva", "Buddha"], "answer": 0},
            {"q": "Chandragiri Fort is near?", "options": ["Tirupati", "Chennai", "Kurnool"], "answer": 0},
            {"q": "Kondapalli Fort is famous for?", "options": ["Toys", "Sculptures", "Paintings"], "answer": 0},
            {"q": "Borra Caves are in?", "options": ["Araku Valley", "Kurnool", "Hyderabad"], "answer": 0},
            {"q": "Gandikota Fort is called?", "options": ["Grand Canyon of India", "Mini Taj Mahal", "Stone City"], "answer": 0}
        ],
        "Food": [
            {"q": "Which dish is famous in Andhra Pradesh?", "options": ["Pesarattu", "Dosa", "Vada"], "answer": 0},
            {"q": "Gongura is used in?", "options": ["Pickles", "Sweets", "Drinks"], "answer": 0},
            {"q": "Pulihora is also called?", "options": ["Tamarind Rice", "Curd Rice", "Lemon Rice"], "answer": 0},
            {"q": "Bobbatlu is a?", "options": ["Sweet", "Curry", "Snack"], "answer": 0},
            {"q": "Royyala Vepudu means?", "options": ["Prawn Fry", "Fish Curry", "Mutton Fry"], "answer": 0},
            {"q": "Pootharekulu is?", "options": ["Sweet Paper", "Rice Dish", "Snack"], "answer": 0},
            {"q": "Kodi Kura is?", "options": ["Chicken Curry", "Mutton Curry", "Vegetable Curry"], "answer": 0},
            {"q": "Ulava Charu is made from?", "options": ["Horse Gram", "Moong Dal", "Chana Dal"], "answer": 0},
            {"q": "Gutti Vankaya is?", "options": ["Brinjal Curry", "Potato Curry", "Drumstick Curry"], "answer": 0},
            {"q": "Jonna Rotte is made of?", "options": ["Jowar", "Rice", "Wheat"], "answer": 0}
        ],
        "Festivals": [
            {"q": "Sankranti is?", "options": ["Harvest Festival", "New Year", "Rain Festival"], "answer": 0},
            {"q": "Ugadi is?", "options": ["New Year", "Harvest Festival", "Music Festival"], "answer": 0},
            {"q": "Tirumala celebrates?", "options": ["Brahmotsavam", "Diwali", "Onam"], "answer": 0},
            {"q": "Deccan Festival is in?", "options": ["Hyderabad", "Vijayawada", "Tirupati"], "answer": 0},
            {"q": "Makar Sankranti is famous for?", "options": ["Kite Festival", "Water Festival", "Dance"], "answer": 0},
            {"q": "Rath Yatra in AP is held at?", "options": ["Puri", "Vizianagaram", "Tirupati"], "answer": 1},
            {"q": "Nishitha Kalam is related to?", "options": ["Deepavali", "Ugadi", "Maha Shivaratri"], "answer": 2},
            {"q": "Bonalu is a?", "options": ["Goddess Festival", "Harvest Festival", "Dance Festival"], "answer": 0},
            {"q": "Karthika Masam is dedicated to?", "options": ["Shiva", "Vishnu", "Durga"], "answer": 0},
            {"q": "Rama Navami is celebrated at?", "options": ["Bhadrachalam", "Tirupati", "Vizag"], "answer": 0}
        ],
        "CultureArts": [
            {"q": "Kuchipudi is a?", "options": ["Dance", "Music", "Drama"], "answer": 0},
            {"q": "Burrakatha is a?", "options": ["Storytelling", "Dance", "Painting"], "answer": 0},
            {"q": "Veena maestro from AP?", "options": ["Chitti Babu", "Ravi Shankar", "Ilaiyaraaja"], "answer": 0},
            {"q": "Which art is famous in Machilipatnam?", "options": ["Kalamkari", "Madhubani", "Pattachitra"], "answer": 0},
            {"q": "Kondapalli is famous for?", "options": ["Toys", "Pottery", "Sculpture"], "answer": 0},
            {"q": "Lepakshi paintings are?", "options": ["Murals", "Miniatures", "Oil Paintings"], "answer": 0},
            {"q": "Bhamakalapam is?", "options": ["Dance Drama", "Poetry", "Song"], "answer": 0},
            {"q": "Harikatha is?", "options": ["Storytelling", "Dance", "Instrument"], "answer": 0},
            {"q": "Perini dance is dedicated to?", "options": ["Shiva", "Vishnu", "Durga"], "answer": 0},
            {"q": "Kolatam is?", "options": ["Folk Dance", "Painting", "Sculpture"], "answer": 0}
        ]
    },

    # === Kerala ===
    "Kerala": {
        "neighbours":["Karnataka","Tamil Nadu","Andra Pradesh","Puducherry","Telangana"],
        "pincodes":["695001"],
        "Temples": [
        {"q":"Sabarimala Temple is dedicated to?","options":["Ayyappa","Shiva","Vishnu"],"answer":0},
        {"q":"Padmanabhaswamy Temple is located in?","options":["Kochi","Thiruvananthapuram","Kollam"],"answer":1},
        {"q":"Vadakkunnathan Temple is in?","options":["Thrissur","Kochi","Kottayam"],"answer":0},
        {"q":"Guruvayur Temple deity is?","options":["Krishna","Shiva","Murugan"],"answer":0},
        {"q":"Chottanikkara Temple is famous for?","options":["Devi Worship","Snake Worship","Murugan Worship"],"answer":0},
        {"q":"Thirunelli Temple is located in?","options":["Wayanad","Alappuzha","Kannur"],"answer":0},
        {"q":"Ettumanoor Temple is dedicated to?","options":["Shiva","Vishnu","Murugan"],"answer":0},
        {"q":"Which temple is known as 'Dakshina Dwaraka'?","options":["Guruvayur","Padmanabhaswamy","Ambalapuzha"],"answer":2},
        {"q":"Ambalapuzha Temple is famous for?","options":["Pal Payasam","Sandal Paste","Milk Abhishekam"],"answer":0},
        {"q":"Mannarasala Temple is associated with?","options":["Snake Worship","Elephant Worship","Tree Worship"],"answer":0}
    ],
    "Historic Places": [
        {"q":"Mattancherry Palace is located in?","options":["Kochi","Kollam","Kottayam"],"answer":0},
        {"q":"Bekal Fort is in which district?","options":["Kasargod","Kozhikode","Alappuzha"],"answer":0},
        {"q":"Hill Palace is in which city?","options":["Ernakulam","Thrissur","Palakkad"],"answer":0},
        {"q":"Padmanabhapuram Palace is in?","options":["Tamil Nadu","Kerala","Karnataka"],"answer":0},
        {"q":"Kollam Beach is known for?","options":["Historic Port","Temple","Hill"],"answer":0},
        {"q":"St. Angelo Fort is located at?","options":["Kannur","Kochi","Alappuzha"],"answer":0},
        {"q":"Valluvanad Fort is in which district?","options":["Malappuram","Thrissur","Palakkad"],"answer":0},
        {"q":"Kottarakkara Palace is famous for?","options":["Kathakali","Kalaripayattu","Temple Art"],"answer":0},
        {"q":"Pallippuram Fort is built by?","options":["Portuguese","Dutch","British"],"answer":0},
        {"q":"Anjengo Fort is associated with?","options":["British","Portuguese","Dutch"],"answer":0}
    ],
    "Food": [
        {"q":"Which is a traditional Kerala breakfast?","options":["Appam","Dosa","Idli"],"answer":0},
        {"q":"Kerala Sadya is served on which leaf?","options":["Banana Leaf","Teak Leaf","Mango Leaf"],"answer":0},
        {"q":"Puttu is made from?","options":["Rice Flour and Coconut","Wheat and Milk","Maize and Jaggery"],"answer":0},
        {"q":"Kerala famous fish curry uses which base?","options":["Tamarind","Tomato","Curd"],"answer":0},
        {"q":"Palada Pradhaman is a type of?","options":["Sweet","Snack","Rice Dish"],"answer":0},
        {"q":"Kerala Parotta is made from?","options":["Maida","Wheat","Rice"],"answer":0},
        {"q":"Unniyappam is made of?","options":["Rice, Jaggery, Banana","Wheat, Sugar","Maize, Honey"],"answer":0},
        {"q":"Karimeen Pollichathu is a dish with?","options":["Pearl Spot Fish","Chicken","Mutton"],"answer":0},
        {"q":"Ela Ada is prepared with?","options":["Rice, Coconut, Jaggery","Wheat, Milk, Sugar","Maize, Banana"],"answer":0},
        {"q":"Kerala Kozhukatta is made for which festival?","options":["Onam","Vishu","Christmas"],"answer":0}
    ],
    "Festivals": [
        {"q":"Onam is celebrated to honor?","options":["King Mahabali","Vishnu","Shiva"],"answer":0},
        {"q":"Vishu marks which event?","options":["Malayali New Year","Harvest Festival","Temple Festival"],"answer":0},
        {"q":"Thrissur Pooram is famous for?","options":["Elephants","Dance","Boat Races"],"answer":0},
        {"q":"Attukal Pongala is celebrated by?","options":["Women","Men","Children"],"answer":0},
        {"q":"Aranmula Uthrattathi is associated with?","options":["Boat Race","Dance","Music"],"answer":0},
        {"q":"Navaratri is celebrated for?","options":["Goddess Durga","Lord Shiva","Lord Krishna"],"answer":0},
        {"q":"Theyyam is a ritualistic festival of?","options":["North Kerala","South Kerala","Central Kerala"],"answer":0},
        {"q":"Peruvanam Pooram is celebrated in which district?","options":["Thrissur","Alappuzha","Kottayam"],"answer":0},
        {"q":"Attingal Pongala takes place in?","options":["Thiruvananthapuram","Kochi","Kozhikode"],"answer":0},
        {"q":"Padayani is celebrated in?","options":["Pathanamthitta","Thrissur","Alappuzha"],"answer":0}
    ],
    "Famous Personalities": [
        {"q":"M. T. Vasudevan Nair is famous as?","options":["Writer","Actor","Musician"],"answer":0},
        {"q":"Arundhati Roy is from which state?","options":["Kerala","Tamil Nadu","Karnataka"],"answer":0},
        {"q":"P. T. Usha is famous in?","options":["Athletics","Swimming","Badminton"],"answer":0},
        {"q":"A. R. Rahman is originally from?","options":["Tamil Nadu","Kerala","Karnataka"],"answer":0},
        {"q":"E. Sreedharan is known as?","options":["Metro Man","Space Scientist","Politician"],"answer":0},
        {"q":"V. K. Krishna Menon was a?","options":["Politician","Scientist","Writer"],"answer":0},
        {"q":"K. R. Narayanan served as?","options":["President of India","Prime Minister","Governor"],"answer":0},
        {"q":"Sathyan is famous in?","options":["Malayalam Cinema","Tamil Cinema","Bollywood"],"answer":0},
        {"q":"Sugathakumari is known for?","options":["Poetry","Dance","Painting"],"answer":0},
        {"q":"M. G. S. Narayanan is known for?","options":["History","Literature","Science"],"answer":0}
    ],
    "Culture": [
        {"q":"Kathakali is a form of?","options":["Dance Drama","Music","Sculpture"],"answer":0},
        {"q":"Mohiniyattam is a?","options":["Classical Dance","Theatre","Song"],"answer":0},
        {"q":"Kalaripayattu is?","options":["Martial Art","Dance","Music"],"answer":0},
        {"q":"Tholpavakoothu is a?","options":["Shadow Puppetry","Dance","Music"],"answer":0},
        {"q":"Nalukettu is a type of?","options":["Traditional House","Dance","Temple"],"answer":0},
        {"q":"Onappattu is associated with?","options":["Onam","Vishu","Christmas"],"answer":0},
        {"q":"Sopana Sangeetham is?","options":["Classical Music","Folk Music","Western Music"],"answer":0},
        {"q":"Pulikali is a?","options":["Tiger Dance","Temple Dance","Boat Race"],"answer":0},
        {"q":"Thiruvathira Kali is?","options":["Dance","Music","Drama"],"answer":0},
        {"q":"Chakyarkoothu is?","options":["Solo Temple Art","Group Dance","Song"],"answer":0}
    ]
        # (Repeat: HistoricalPlaces, Food, Festivals, CultureArts with 10 Q each)
    },

    # === Puducherry ===
    "Puducherry": {
        "neighbours":["Tamil Nadu","Andra Pradesh","Karnataka","Kerala","Telangana"],
        "pincodes":["605001"],
        "Temples": [
        {"q":"Sri Aurobindo Ashram Temple is located in?","options":["Puducherry","Chennai","Bangalore"],"answer":0},
        {"q":"Manakula Vinayagar Temple is dedicated to?","options":["Ganesha","Shiva","Vishnu"],"answer":0},
        {"q":"Vedapureeswarar Temple is located in?","options":["Puducherry","Chennai","Kanchipuram"],"answer":0},
        {"q":"Varadaraja Perumal Temple deity is?","options":["Vishnu","Shiva","Murugan"],"answer":0},
        {"q":"Thirunallar Saneeswaran Temple is famous for?","options":["Saturn Worship","Sun Worship","Moon Worship"],"answer":0},
        {"q":"Ousteri Lake Temple is near?","options":["Puducherry","Chennai","Kolkata"],"answer":0},
        {"q":"Kailasanathar Temple is dedicated to?","options":["Shiva","Vishnu","Murugan"],"answer":0},
        {"q":"Arulmigu Manakula Vinayagar Temple festival is?","options":["Vinayaka Chaturthi","Navaratri","Diwali"],"answer":0},
        {"q":"Varadaraja Perumal Temple is in which area?","options":["Gorimedu","White Town","Karaikal"],"answer":0},
        {"q":"Vedapureeswarar Temple is famous for?","options":["Shiva Worship","Vishnu Worship","Durga Worship"],"answer":0}
    ],
    "Historic Places": [
        {"q":"French War Memorial is located in?","options":["Puducherry","Chennai","Bangalore"],"answer":0},
        {"q":"Auroville is near which town?","options":["Puducherry","Chidambaram","Mahabalipuram"],"answer":0},
        {"q":"Raj Nivas was the residence of?","options":["French Governor","British Governor","Dutch Governor"],"answer":0},
        {"q":"Puducherry Museum is famous for?","options":["French Artifacts","British Coins","Dutch Paintings"],"answer":0},
        {"q":"St. Louis Cathedral is located in?","options":["Puducherry","Chennai","Coimbatore"],"answer":0},
        {"q":"Promenade Beach is famous in which city?","options":["Puducherry","Chennai","Kolkata"],"answer":0},
        {"q":"Chunnambar Boat House is near?","options":["Puducherry","Cuddalore","Kanchipuram"],"answer":0},
        {"q":"Botanical Garden of Puducherry is in?","options":["Puducherry","Chennai","Madurai"],"answer":0},
        {"q":"French Colony streets are known for?","options":["Colonial Architecture","Temples","Markets"],"answer":0},
        {"q":"Arikamedu is famous for?","options":["Ancient Roman Trade","Temple","Fort"],"answer":0}
    ],
    "Food": [
        {"q":"Puducherry's famous sweet is?","options":["Laddu","Kongunadu Sweet","Macaron"],"answer":0},
        {"q":"Which cuisine is popular in Puducherry?","options":["French","Mughlai","Punjabi"],"answer":0},
        {"q":"Seafood specialty of Puducherry?","options":["Fish Curry","Chicken Curry","Mutton Curry"],"answer":0},
        {"q":"Puducherry's local bread is called?","options":["Baguette","Roti","Parotta"],"answer":0},
        {"q":"French bakery items are popular in?","options":["Puducherry","Chennai","Bangalore"],"answer":0},
        {"q":"Puducherry's fusion dishes combine?","options":["French & Tamil","Punjabi & Kerala","Bengali & Goan"],"answer":0},
        {"q":"Vegetarian thali in Puducherry includes?","options":["Rice, Sambar, Curry","Roti, Dal, Curry","Bread, Soup, Salad"],"answer":0},
        {"q":"French desserts in Puducherry include?","options":["Macarons","Gulab Jamun","Jalebi"],"answer":0},
        {"q":"Seafood thali is served with?","options":["Rice","Roti","Pasta"],"answer":0},
        {"q":"Local chutneys in Puducherry are made from?","options":["Coconut","Tomato","Peanut"],"answer":0}
    ],
    "Festivals": [
        {"q":"Puducherry Heritage Festival celebrates?","options":["Culture and Art","Food","Sports"],"answer":0},
        {"q":"Auroville Day is celebrated for?","options":["Peace and Unity","Independence","Harvest"],"answer":0},
        {"q":"Puducherry Christmas celebrations are famous for?","options":["Church Decorations","Fireworks","Boat Race"],"answer":0},
        {"q":"Pondicherry Yoga Festival is for?","options":["Health and Wellness","Sports","Music"],"answer":0},
        {"q":"French War Memorial Day commemorates?","options":["French Soldiers","British Soldiers","Indian Soldiers"],"answer":0},
        {"q":"Puducherry Republic Day includes?","options":["Parade","Music","Dance"],"answer":0},
        {"q":"Auroville International Day promotes?","options":["Peace","Trade","Agriculture"],"answer":0},
        {"q":"Puducherry Food Festival showcases?","options":["Local Cuisine","International Dance","Art Forms"],"answer":0},
        {"q":"Puducherry International Film Festival focuses on?","options":["Cinema","Theatre","Music"],"answer":0},
        {"q":"Puducherry Boat Festival occurs on?","options":["Backwaters","Beach","River"],"answer":0}
    ],
    "Famous Personalities": [
        {"q":"Aurobindo Ghosh is known as?","options":["Philosopher & Freedom Fighter","Scientist","Politician"],"answer":0},
        {"q":"Father Eugene is famous in Puducherry for?","options":["Social Work","Politics","Music"],"answer":0},
        {"q":"Le Corbusier contributed to?","options":["Urban Planning","Art","Science"],"answer":0},
        {"q":"Subbiah is known as?","options":["Freedom Fighter","Scientist","Musician"],"answer":0},
        {"q":"V. Venkataraman was?","options":["Politician","Writer","Actor"],"answer":0},
        {"q":"S. R. Ranganathan was known for?","options":["Library Science","Art","Music"],"answer":0},
        {"q":"Bharathi was famous for?","options":["Poetry","Dance","Music"],"answer":0},
        {"q":"Bala Saraswati is known for?","options":["Dance","Music","Painting"],"answer":0},
        {"q":"Ranganathan contributed to?","options":["Library Classification","Mathematics","Philosophy"],"answer":0},
        {"q":"Auroville founders include?","options":["Mirra Alfassa","Mahatma Gandhi","Tagore"],"answer":0}
    ],
    "Culture": [
        {"q":"Puducherry culture shows influence of?","options":["French & Tamil","British & Telugu","Dutch & Kannada"],"answer":0},
        {"q":"Carnatic music is popular in?","options":["Puducherry","Kerala","Tamil Nadu"],"answer":0},
        {"q":"French architecture is visible in?","options":["White Town","Gorimedu","Karaikal"],"answer":0},
        {"q":"Puducherry is famous for?","options":["Fusion Cuisine","Carnival","Theatre"],"answer":0},
        {"q":"Local crafts include?","options":["Pottery & Handicrafts","Weaving","Metalwork"],"answer":0},
        {"q":"Puducherry folk dance is?","options":["Karagam","Kathakali","Bharatanatyam"],"answer":0},
        {"q":"The language primarily spoken is?","options":["Tamil","French","Telugu"],"answer":0},
        {"q":"Puducherry celebrates French National Day on?","options":["Bastille Day","Independence Day","Republic Day"],"answer":0},
        {"q":"Traditional clothing includes?","options":["Saree & Dhoti","Lungi & Shirt","Kurta-Pajama"],"answer":0},
        {"q":"Auroville promotes which culture?","options":["International & Peaceful","Military","Industrial"],"answer":0}
    ]
        # (Repeat other categories same way)
    },
    "Tamil Nadu": {
        "neighbours":["Andra Pradesh","Karnataka","Kerala","Puducherry","Telangana"],
        "pincodes":["600001"],
        "Temples": [
            {"q": "Which temple is known as the Big Temple?", "options": ["Meenakshi Temple", "Brihadeeswarar Temple", "Kapaleeshwarar Temple"], "answer": 1},
            {"q": "The Meenakshi Temple is located in?", "options": ["Chennai", "Madurai", "Coimbatore"], "answer": 1},
            {"q": "Kapaleeshwarar Temple is dedicated to?", "options": ["Shiva", "Vishnu", "Murugan"], "answer": 0},
            {"q": "Annamalaiyar Temple is located in?", "options": ["Tiruvannamalai", "Chennai", "Madurai"], "answer": 0},
            {"q": "Ramanathaswamy Temple is situated in?", "options": ["Rameswaram", "Kanchipuram", "Chidambaram"], "answer": 0},
            {"q": "Thillai Nataraja Temple is dedicated to?", "options": ["Vishnu", "Shiva", "Murugan"], "answer": 1},
            {"q": "Arunachaleswarar Temple is famous for?", "options": ["Golden chariot", "Kumbabishekam ceremony", "Festival lights"], "answer": 1},
            {"q": "Brihadeeswarar Temple was built by which king?", "options": ["Raja Raja Chola I", "Rajendra Chola I", "Nayak dynasty"], "answer": 0},
            {"q": "Ekambareswarar Temple is located in?", "options": ["Kanchipuram", "Madurai", "Chennai"], "answer": 0},
            {"q": "Vadapalani Murugan Temple is in?", "options": ["Chennai", "Coimbatore", "Salem"], "answer": 0}
        ],
        "Historical Places": [
            {"q": "Which city is home to the famous Brihadeeswarar Temple built by Raja Raja Chola?", "options": ["Thanjavur", "Madurai", "Kanchipuram"], "answer": 0},
            {"q": "Fort St. George is located in?", "options": ["Chennai", "Coimbatore", "Madurai"], "answer": 0},
            {"q": "Mahabalipuram is famous for?", "options": ["Rock-cut temples", "Palaces", "Mosques"], "answer": 0},
            {"q": "Thanjavur Maratha Palace is in?", "options": ["Thanjavur", "Madurai", "Chennai"], "answer": 0},
            {"q": "Gingee Fort is also known as?", "options": ["Krishnagiri Fort", "Singavaram Fort", "Rajagiri Fort"], "answer": 2},
            {"q": "Vellore Fort is in which district?", "options": ["Vellore", "Chennai", "Tiruvannamalai"], "answer": 0},
            {"q": "Chettinad region is famous for?", "options": ["Mansions", "Temples", "Beaches"], "answer": 0},
            {"q": "Madurai is also called?", "options": ["Temple City", "City of Lakes", "City of Palaces"], "answer": 0},
            {"q": "Raja Raja Chola I ruled during which period?", "options": ["985–1014 AD", "1020–1050 AD", "900–950 AD"], "answer": 0},
            {"q": "Kanchipuram is famous as?", "options": ["City of Thousand Temples", "City of Lakes", "Hill Station"], "answer": 0}
        ],
        "Food": [
            {"q": "Which dish is considered the most popular breakfast in Tamil Nadu?", "options": ["Idli and Sambar", "Chapati", "Poha"], "answer": 0},
            {"q": "Dosa originated in which state?", "options": ["Tamil Nadu", "Karnataka", "Kerala"], "answer": 0},
            {"q": "Filter Coffee is a specialty of?", "options": ["Tamil Nadu", "Telangana", "Karnataka"], "answer": 0},
            {"q": "Chettinad cuisine is famous for?", "options": ["Spicy dishes", "Sweet dishes", "Snacks"], "answer": 0},
            {"q": "Vellai Paniyaram is made from?", "options": ["Rice batter", "Wheat flour", "Rava"], "answer": 0},
            {"q": "Kuzhi Paniyaram is served with?", "options": ["Chutney and sambar", "Curry", "Rice"], "answer": 0},
            {"q": "Thayir Sadam is?", "options": ["Curd rice", "Dosa", "Idli"], "answer": 0},
            {"q": "Paruppu Vadai is made of?", "options": ["Lentils", "Wheat", "Rice"], "answer": 0},
            {"q": "Pongal festival is associated with which dish?", "options": ["Ven Pongal", "Rava Kesari", "Vada"], "answer": 0},
            {"q": "Ariselu is a traditional sweet made of?", "options": ["Rice and jaggery", "Wheat and sugar", "Millet"], "answer": 0}
        ],
        "Festivals": [
            {"q": "Which is the most famous harvest festival celebrated in Tamil Nadu?", "options": ["Diwali", "Pongal", "Navratri"], "answer": 1},
            {"q": "Thaipusam festival is associated with?", "options": ["Lord Murugan", "Lord Shiva", "Lord Vishnu"], "answer": 0},
            {"q": "Karthigai Deepam is celebrated in?", "options": ["Temples and homes", "Markets", "Schools"], "answer": 0},
            {"q": "Chithirai Festival is famous in which city?", "options": ["Madurai", "Chennai", "Thanjavur"], "answer": 0},
            {"q": "Mahamaham festival occurs once in?", "options": ["12 years", "6 years", "Every year"], "answer": 0},
            {"q": "Navaratri festival is dedicated to?", "options": ["Goddess Durga", "Lord Shiva", "Lord Vishnu"], "answer": 0},
            {"q": "Panguni Uthiram is celebrated for?", "options": ["Marriage of deities", "Harvest", "New Year"], "answer": 0},
            {"q": "Vijayadashami marks the victory of?", "options": ["Good over Evil", "King over enemies", "Harvest completion"], "answer": 0},
            {"q": "Aadi Perukku is associated with?", "options": ["Water and fertility", "Fire rituals", "Temple festival"], "answer": 0},
            {"q": "Float festival (Theppotsavam) is held in?", "options": ["Temples with water tanks", "City squares", "Markets"], "answer": 0}
        ],
        "Famous Personalities": [
            {"q": "Who is known as the 'Missile Man of India' from Tamil Nadu?", "options": ["C.V. Raman", "A.P.J. Abdul Kalam", "S. Radhakrishnan"], "answer": 1},
            {"q": "M.S. Subbulakshmi is famous as a?", "options": ["Classical singer", "Politician", "Writer"], "answer": 0},
            {"q": "Rajinikanth is famous in?", "options": ["Film Industry", "Politics", "Sports"], "answer": 0},
            {"q": "K. Balachander was famous as?", "options": ["Film director", "Musician", "Scientist"], "answer": 0},
            {"q": "Bharathidasan was known for?", "options": ["Poetry and Literature", "Politics", "Science"], "answer": 0},
            {"q": "Viswanathan–Ramamoorthy are famous as?", "options": ["Music Composers", "Actors", "Writers"], "answer": 0},
            {"q": "E. V. Ramasamy is popularly called?", "options": ["Periyar", "Bharathi", "Kamaraj"], "answer": 0},
            {"q": "C. N. Annadurai was?", "options": ["Politician and Chief Minister", "Poet", "Actor"], "answer": 0},
            {"q": "S. P. Balasubrahmanyam was known as?", "options": ["Playback singer", "Actor", "Politician"], "answer": 0},
            {"q": "R. K. Narayan is famous as a?", "options": ["Writer", "Musician", "Politician"], "answer": 0}
        ],
        "Culture": [
            {"q": "Bharatanatyam originated in which state?", "options": ["Kerala", "Tamil Nadu", "Karnataka"], "answer": 1},
            {"q": "Kolam is made using?", "options": ["Flowers", "Rice flour patterns", "Cloth embroidery"], "answer": 1},
            {"q": "Silambam is a traditional?", "options": ["Martial art", "Dance", "Music form"], "answer": 0},
            {"q": "Parai is a traditional?", "options": ["Drum instrument", "Dance", "Theatre"], "answer": 0},
            {"q": "Kanchipuram is famous for?", "options": ["Silk weaving", "Painting", "Dance"], "answer": 0},
            {"q": "Tamil Sangam literature reflects?", "options": ["Ancient Tamil Civilization", "Mughal period", "British period"], "answer": 0},
            {"q": "Oyilattam is performed during?", "options": ["Harvest festivals", "Religious rituals", "Weddings"], "answer": 0},
            {"q": "Therukoothu is?", "options": ["Street theatre", "Classical dance", "Music form"], "answer": 0},
            {"q": "Alanganallur is famous for?", "options": ["Jallikattu", "Boat festival", "Dance festival"], "answer": 0},
            {"q": "Margazhi Festival celebrates?", "options": ["Classical music and dance", "Harvest", "Sports"], "answer": 0}
        ]
    },

    "Telangana": {
        "neighbours":["Andra Pradesh","Karnataka","Kerala","Tamil Nadu","Puducherry"],
        "pincodes":["500001"],
        "Temples": [
            {"q": "Which temple is known as the Thousand Pillar Temple?", "options": ["Yadagirigutta Temple", "Thousand Pillar Temple", "Bhadrachalam Temple"], "answer": 1},
            {"q": "Bhadrachalam Temple is dedicated to which deity?", "options": ["Shiva", "Rama", "Krishna"], "answer": 1},
            {"q": "Yadadri temple is dedicated to?", "options": ["Narasimha Swamy", "Venkateswara", "Shiva"], "answer": 0},
            {"q": "Jogulamba Temple is one of the?", "options": ["Shakti Peethas", "Jyotirlingas", "Vaishnava Divya Desams"], "answer": 0},
            {"q": "Ramappa Temple was recently recognized as?", "options": ["UNESCO World Heritage Site", "Seven Wonders of India", "Asia’s Oldest Temple"], "answer": 0},
            {"q": "Keesaragutta Temple is dedicated to?", "options": ["Shiva", "Vishnu", "Murugan"], "answer": 0},
            {"q": "Gnana Saraswati Temple is located at?", "options": ["Alampur", "Basara", "Warangal"], "answer": 1},
            {"q": "Alampur temples are on the banks of?", "options": ["Godavari", "Krishna", "Manjira"], "answer": 1},
            {"q": "Dichpally Temple is dedicated to?", "options": ["Narasimha", "Vishnu", "Shiva"], "answer": 0},
            {"q": "Ramappa Temple is located in which district?", "options": ["Mulugu", "Warangal", "Nizamabad"], "answer": 0}
        ],
        "Historical Places": [
            {"q": "Charminar is located in?", "options": ["Hyderabad", "Warangal", "Karimnagar"], "answer": 0},
            {"q": "Golconda Fort was capital of which dynasty?", "options": ["Kakatiya", "Qutb Shahi", "Asaf Jahi"], "answer": 1},
            {"q": "Qutb Shahi Tombs are in?", "options": ["Warangal", "Hyderabad", "Karimnagar"], "answer": 1},
            {"q": "Golconda Fort is famous for?", "options": ["Sound of clapping", "Moat defenses", "Granite walls"], "answer": 0},
            {"q": "Warangal Fort was built by?", "options": ["Kakatiya", "Chalukya", "Vijayanagara"], "answer": 0},
            {"q": "Falaknuma Palace was built by?", "options": ["Nizams", "Qutb Shahi Kings", "Kakatiya Rulers"], "answer": 0},
            {"q": "Bansilalpet Stepwell is located in?", "options": ["Hyderabad", "Warangal", "Karimnagar"], "answer": 0},
            {"q": "Orugallu is another name for?", "options": ["Hyderabad", "Warangal", "Nalgonda"], "answer": 1},
            {"q": "Chowmahalla Palace was residence of?", "options": ["Qutb Shahi", "Nizams", "British"], "answer": 1},
            {"q": "Paigah Tombs are famous for?", "options": ["Marble carvings", "Granite walls", "Gold coating"], "answer": 0}
        ],
        "Food": [
            {"q": "Hyderabad is famous for?", "options": ["Dosa", "Hyderabadi Biryani", "Idli"], "answer": 1},
            {"q": "Double ka Meetha is made from?", "options": ["Rice", "Bread", "Rava"], "answer": 1},
            {"q": "Irani Chai is served with?", "options": ["Biscuits", "Samosa", "Cake"], "answer": 0},
            {"q": "Pathar ka Gosht is a specialty from?", "options": ["Hyderabad", "Karimnagar", "Warangal"], "answer": 0},
            {"q": "Sarva Pindi is a traditional dish from?", "options": ["Nizamabad", "Hyderabad", "Karimnagar"], "answer": 0},
            {"q": "Pootharekulu is made of?", "options": ["Rice starch and sugar", "Wheat flour and jaggery", "Milk and dry fruits"], "answer": 0},
            {"q": "Kodi pulusu is?", "options": ["Chicken curry", "Lamb curry", "Fish curry"], "answer": 0},
            {"q": "Hyderabadi Khichdi is famous for?", "options": ["Use of ghee and spices", "Sweet preparation", "Street food"], "answer": 0},
            {"q": "Boti Kebab is made from?", "options": ["Lamb", "Chicken", "Fish"], "answer": 0},
            {"q": "Gongura Pachadi is prepared from?", "options": ["Sorrel leaves", "Spinach", "Mint"], "answer": 0}
        ],
        "Festivals": [
            {"q": "Which is the biggest tribal festival of Telangana?", "options": ["Bathukamma", "Sammakka-Saralamma Jatara", "Bonalu"], "answer": 1},
            {"q": "Bonalu festival is dedicated to?", "options": ["Goddess Mahakali", "Goddess Saraswati", "Goddess Lakshmi"], "answer": 0},
            {"q": "Sammakka-Saralamma Jatara is held every?", "options": ["2 years", "1 year", "3 years"], "answer": 0},
            {"q": "Bathukamma festival celebrates?", "options": ["Floral arrangements and goddess worship", "Music festival", "Harvest"], "answer": 0},
            {"q": "Deccan Festival promotes?", "options": ["Culture of Telangana", "Food", "Sports"], "answer": 0},
            {"q": "Peerla Panduga is celebrated in?", "options": ["Warangal", "Hyderabad", "Nizamabad"], "answer": 0},
            {"q": "Ugadi is celebrated as?", "options": ["Telangana New Year", "Harvest festival", "Monsoon festival"], "answer": 0},
            {"q": "Diwali is known as?", "options": ["Festival of lights", "Festival of colors", "Harvest festival"], "answer": 0},
            {"q": "Makar Sankranti is celebrated with?", "options": ["Kite flying", "Boat racing", "Elephant procession"], "answer": 0},
            {"q": "Pushkaralu festival is associated with?", "options": ["River worship", "Temple rituals", "Dance"], "answer": 0}
        ],
        "Famous Personalities": [
            {"q": "Who is the first Chief Minister of Telangana?", "options": ["K. Chandrashekar Rao", "N.T. Rama Rao", "Y.S. Rajasekhara Reddy"], "answer": 0},
            {"q": "P. V. Narasimha Rao was famous as?", "options": ["Former Prime Minister of India", "Actor", "Scientist"], "answer": 0},
            {"q": "Komaram Bheem is known for?", "options": ["Tribal freedom fighter", "Politician", "Musician"], "answer": 0},
            {"q": "Sarojini Naidu hailed from?", "options": ["Hyderabad", "Chennai", "Kolkata"], "answer": 0},
            {"q": "Satya Nadella is CEO of?", "options": ["Microsoft", "Google", "Apple"], "answer": 0},
            {"q": "M. F. Husain was associated with?", "options": ["Painting", "Music", "Cinema"], "answer": 0},
            {"q": "Ravindra Bharathi is famous as?", "options": ["Cultural auditorium", "Temple", "Palace"], "answer": 0},
            {"q": "G. Kishan Reddy is a?", "options": ["Politician", "Singer", "Actor"], "answer": 0},
            {"q": "Jaladanki Prasad was famous as?", "options": ["Freedom fighter", "Scientist", "Poet"], "answer": 0},
            {"q": "P. Susheela is known for?", "options": ["Playback singing", "Dancing", "Painting"], "answer": 0}
        ],
        "Culture": [
            {"q": "Bathukamma is a festival associated with?", "options": ["Floral arrangement and worship", "Music", "Dance"], "answer": 0},
            {"q": "Telangana language is?", "options": ["Telugu", "Kannada", "Tamil"], "answer": 0},
            {"q": "Cheriyal painting is traditional to?", "options": ["Telangana", "Karnataka", "Tamil Nadu"], "answer": 0},
            {"q": "Perini Sivatandavam is a form of?", "options": ["Dance", "Music", "Martial art"], "answer": 0},
            {"q": "Pochampally is famous for?", "options": ["Ikat weaving", "Silk weaving", "Cotton weaving"], "answer": 0},
            {"q": "Bonalu festival showcases?", "options": ["Folk dances and rituals", "Classical music", "Literature"], "answer": 0},
            {"q": "Deccan Festival is celebrated to promote?", "options": ["Telangana culture", "Food", "Sports"], "answer": 0},
            {"q": "Nirmal paintings originate from?", "options": ["Nirmal town, Telangana", "Warangal", "Hyderabad"], "answer": 0},
            {"q": "Tholu Bommalata is a traditional?", "options": ["Shadow puppetry", "Dance", "Music"], "answer": 0},
            {"q": "Gollapudi region is known for?", "options": ["Crafts and arts", "Food", "Temples"], "answer": 0}
        ]
    },

    "Karnataka": {
        "neighbours":["Andra Pradesh","Tamil Nadu","Telangana","Kerala","Puducherry"],
        "pincodes":["560001"],
        "Temples": [
            {"q": "Mysore Chamundeshwari Temple is located in?", "options": ["Mysore", "Bangalore", "Hampi"], "answer": 0},
            {"q": "Virupaksha Temple is in?", "options": ["Hampi", "Mysore", "Belur"], "answer": 0},
            {"q": "Lakshmi Narasimha Temple is in?", "options": ["Shravanabelagola", "Hampi", "Belur"], "answer": 1},
            {"q": "Murudeshwar Temple is dedicated to?", "options": ["Shiva", "Vishnu", "Murugan"], "answer": 0},
            {"q": "Gokarna Mahabaleshwar Temple is located in?", "options": ["Uttara Kannada", "Bangalore", "Mysore"], "answer": 0},
            {"q": "Chennakesava Temple is in?", "options": ["Belur", "Hampi", "Mysore"], "answer": 0},
            {"q": "Banashankari Temple is in?", "options": ["Dharwad", "Bangalore", "Belgaum"], "answer": 1},
            {"q": "Kateel Durgaparameshwari Temple is in?", "options": ["Dakshina Kannada", "Udupi", "Mysore"], "answer": 0},
            {"q": "Ranganathaswamy Temple is in?", "options": ["Srirangapatna", "Bangalore", "Belur"], "answer": 0},
            {"q": "Kukke Subramanya Temple is dedicated to?", "options": ["Murugan", "Shiva", "Vishnu"], "answer": 0}
        ],
        "Historical Places": [
            {"q": "Mysore Palace is located in?", "options": ["Mysore", "Bangalore", "Hampi"], "answer": 0},
            {"q": "Hampi was capital of?", "options": ["Vijayanagara Empire", "Chalukya Empire", "Mysore Kingdom"], "answer": 0},
            {"q": "Gol Gumbaz is in?", "options": ["Bijapur", "Mysore", "Bangalore"], "answer": 0},
            {"q": "Badami Caves are in?", "options": ["Bagalkot", "Bangalore", "Belur"], "answer": 0},
            {"q": "Belur is famous for?", "options": ["Chennakesava Temple", "Palace", "Museum"], "answer": 0},
            {"q": "Halebidu is famous for?", "options": ["Hoysaleswara Temple", "Forts", "Gardens"], "answer": 0},
            {"q": "Srirangapatna was ruled by?", "options": ["Tipu Sultan", "Mysore Wodeyars", "Hyder Ali"], "answer": 0},
            {"q": "Bidar Fort is located in?", "options": ["Bidar", "Bijapur", "Mysore"], "answer": 0},
            {"q": "Chitradurga Fort is famous for?", "options": ["Granite fortifications", "Palace", "Temples"], "answer": 0},
            {"q": "Vijayanagara ruins are located in?", "options": ["Hampi", "Mysore", "Bangalore"], "answer": 0}
        ],
        "Food": [
            {"q": "Bisi Bele Bath is specialty of?", "options": ["Karnataka", "Tamil Nadu", "Telangana"], "answer": 0},
            {"q": "Mysore Pak is made of?", "options": ["Ghee, sugar, gram flour", "Milk, sugar, rice", "Wheat, jaggery, ghee"], "answer": 0},
            {"q": "Ragi Mudde is traditional food of?", "options": ["Karnataka", "Telangana", "Tamil Nadu"], "answer": 0},
            {"q": "Dharwad Pedha is famous in?", "options": ["Dharwad", "Mysore", "Bangalore"], "answer": 0},
            {"q": "Coorgi Pandi Curry is a specialty from?", "options": ["Coorg", "Mysore", "Bangalore"], "answer": 0},
            {"q": "Maddur Vada is a snack from?", "options": ["Maddur", "Mysore", "Bangalore"], "answer": 0},
            {"q": "Uttara Kannada seafood is famous for?", "options": ["Fresh fish dishes", "Vegetarian curries", "Snacks"], "answer": 0},
            {"q": "Neer Dosa is popular in?", "options": ["Coastal Karnataka", "Mysore", "Bangalore"], "answer": 0},
            {"q": "Akki Rotti is made from?", "options": ["Rice flour", "Wheat flour", "Ragi flour"], "answer": 0},
            {"q": "Idli-Dosa combo is famous in?", "options": ["South India", "North India", "Western India"], "answer": 0}
        ],
        "Festivals": [
            {"q": "Mysore Dasara is celebrated in?", "options": ["Mysore", "Bangalore", "Hampi"], "answer": 0},
            {"q": "Ugadi is celebrated as?", "options": ["Karnataka New Year", "Harvest festival", "Monsoon festival"], "answer": 0},
            {"q": "Karaga festival is famous in?", "options": ["Bangalore", "Mysore", "Belur"], "answer": 0},
            {"q": "Hampi Utsav celebrates?", "options": ["Culture and heritage", "Food", "Sports"], "answer": 0},
            {"q": "Vairamudi festival is held in?", "options": ["Melkote", "Mysore", "Bangalore"], "answer": 0},
            {"q": "Pattadakal Dance Festival is associated with?", "options": ["Classical dance", "Martial arts", "Food"], "answer": 0},
            {"q": "Karaga is dedicated to?", "options": ["Draupadi", "Vishnu", "Shiva"], "answer": 0},
            {"q": "Kambala festival involves?", "options": ["Buffalo racing", "Boat race", "Horse racing"], "answer": 0},
            {"q": "Hampi Festival mainly showcases?", "options": ["Dance, music, culture", "Food", "Sports"], "answer": 0},
            {"q": "Dollu Kunitha is performed during?", "options": ["Festivals", "Weddings", "Harvest"], "answer": 0}
        ],
        "Famous Personalities": [
            {"q": "Sir M. Visvesvaraya was famous as?", "options": ["Engineer", "Politician", "Musician"], "answer": 0},
            {"q": "Dr. Rajkumar was famous as?", "options": ["Actor", "Musician", "Writer"], "answer": 0},
            {"q": "Ravindra Jain is known for?", "options": ["Music composition", "Dance", "Painting"], "answer": 0},
            {"q": "C. N. R. Rao is famous in?", "options": ["Chemistry", "Mathematics", "Literature"], "answer": 0},
            {"q": "K. S. Narasimhaswamy was famous as?", "options": ["Poet", "Actor", "Politician"], "answer": 0},
            {"q": "M. Chinnaswamy is known for?", "options": ["Cricket stadium", "Musician", "Writer"], "answer": 0},
            {"q": "R. K. Laxman is famous as?", "options": ["Cartoonist", "Actor", "Politician"], "answer": 0},
            {"q": "Anant Nag is known as?", "options": ["Actor", "Politician", "Musician"], "answer": 0},
            {"q": "Sandalwood refers to?", "options": ["Kannada film industry", "Musical instrument", "Festival"], "answer": 0},
            {"q": "Jayachamarajendra Wodeyar was?", "options": ["Mysore King", "Politician", "Poet"], "answer": 0}
        ],
        "Culture": [
            {"q": "Yakshagana is a traditional?", "options": ["Theatre form", "Dance", "Music"], "answer": 0},
            {"q": "Dollu Kunitha is a?", "options": ["Folk dance", "Classical dance", "Theatre"], "answer": 0},
{"q": "Veeragase is performed during?", "options": ["Festivals", "Weddings", "Temple rituals"], "answer": 0},
            {"q": "Bharatanatyam is popular in which region of Karnataka?", "options": ["Northern Karnataka", "Coastal Karnataka", "Mysore region"], "answer": 2},
            {"q": "Ganjifa cards are used in?", "options": ["Traditional games", "Music", "Dance"], "answer": 0},
            {"q": "Kamsale is associated with?", "options": ["Devotional dance", "Music composition", "Theatre"], "answer": 0},
            {"q": "Utsava Kunitha is performed during?", "options": ["Temple festivals", "Harvest", "Political events"], "answer": 0},
            {"q": "Channapatna toys are made of?", "options": ["Wood", "Clay", "Metal"], "answer": 0},
            {"q": "Ilkal saree is traditional to?", "options": ["North Karnataka", "Mysore", "Coastal Karnataka"], "answer": 0},
            {"q": "Mysore painting is known for?", "options": ["Rich colors and gold leaf work", "Watercolor technique", "Clay models"], "answer": 0}
        ]
    }

    
    # Add more states as needed
}

PINCODE_MAP = {}
for state, data in STATE_DATA.items():
    for pincode in data["pincodes"]:
        PINCODE_MAP[pincode] = state

def draw_text(text, font, color, x, y, center=False):
    surf = font.render(text, True, color)
    rect = surf.get_rect()
    if center:
        rect.center = (x, y)
    else:
        rect.topleft = (x, y)
    screen.blit(surf, rect)
    return rect

def input_box(prompt):
    user_text = ""
    active = True
    while active:
        screen.fill((230, 230, 255))
        draw_text(prompt, BIGFONT, (0, 0, 128), WIDTH//2, HEIGHT//2-60, center=True)
        draw_text(user_text, FONT, (0, 0, 0), WIDTH//2, HEIGHT//2, center=True)
        pygame.display.flip()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    active = False
                elif event.key == pygame.K_BACKSPACE:
                    user_text = user_text[:-1]
                elif event.key <= 127:
                    user_text += event.unicode
    return user_text.strip()

def button_list(options, y_start):
    btns = []
    for i, opt in enumerate(options):
        rect = pygame.Rect(WIDTH//2-150, y_start+60*i, 300, 50)
        btns.append((rect, opt))
    return btns

def mcq_screen(state, category, questions):
    score = 0
    TIMER_SECONDS = 15
    import random
    def cracker_blast(center, screen, frames=18):
        # Simple cracker blast animation
        for frame in range(frames):
            screen.fill((255, 255, 240))
            for i in range(12):
                angle = i * (360 // 12) + frame * 10
                rad = angle * 3.14159 / 180
                length = 30 + frame * 5
                x = int(center[0] + length * math.cos(rad))
                y = int(center[1] + length * math.sin(rad))
                color = (255, 0, 0) if i % 3 == 0 else (255, 255, 0) if i % 3 == 1 else (0, 255, 0)
                pygame.draw.circle(screen, color, (x, y), 8)
            pygame.display.flip()
            pygame.time.wait(40)
    import math
    for idx, q in enumerate(questions):
        answered = False
        selected = None
        start_ticks = pygame.time.get_ticks()
        time_left = TIMER_SECONDS
        # Shuffle options and track correct answer
        options = list(q["options"])
        option_indices = list(range(len(options)))
        random.shuffle(option_indices)
        shuffled_options = [options[i] for i in option_indices]
        correct_index = option_indices.index(q["answer"])
        while not answered:
            screen.fill((255, 255, 240))
            # Progress bar
            progress = (idx / len(questions))
            pygame.draw.rect(screen, (180, 180, 255), (30, 60, int((WIDTH-60)*progress), 15))
            draw_text(f"{state} - {category} Q{idx+1}", FONT, (0, 128, 0), 30, 30)
            draw_text(q["q"], FONT, (0, 0, 0), 30, 80)
            btns = button_list(shuffled_options, 150)
            for i, (rect, opt) in enumerate(btns):
                color = (200, 200, 255)
                if selected is not None:
                    if i == selected:
                        color = (0, 200, 0) if selected == correct_index else (200, 0, 0)
                pygame.draw.rect(screen, color, rect)
                draw_text(opt, FONT, (0, 0, 128), rect.centerx, rect.centery, center=True)
            # Timer
            seconds_passed = (pygame.time.get_ticks() - start_ticks) // 1000
            time_left = max(0, TIMER_SECONDS - seconds_passed)
            draw_text(f"Time Left: {time_left}s", FONT, (128, 0, 0), WIDTH-200, 30)
            pygame.display.flip()
            if time_left == 0 and selected is None:
                selected = -1
                answered = True
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit(); sys.exit()
                elif event.type == pygame.MOUSEBUTTONDOWN and selected is None:
                    for i, (rect, _) in enumerate(btns):
                        if rect.collidepoint(event.pos):
                            selected = i
                            answered = True
                            if i == correct_index:
                                score += 1
                                # Cracker blast animation at button center
                                cracker_blast(btns[i][0].center, screen)
        if selected is not None:
            pygame.time.wait(700)
            # Show correct answer
            screen.fill((255, 255, 240))
            # Progress bar
            progress = ((idx+1) / len(questions))
            pygame.draw.rect(screen, (180, 180, 255), (30, 60, int((WIDTH-60)*progress), 15))
            draw_text(f"{state} - {category} Q{idx+1}", FONT, (0, 128, 0), 30, 30)
            draw_text(q["q"], FONT, (0, 0, 0), 30, 80)
            btns = button_list(shuffled_options, 150)
            for i, (rect, opt) in enumerate(btns):
                color = (200, 200, 255)
                if i == correct_index:
                    color = (0, 200, 0)
                elif i == selected and selected != correct_index:
                    color = (200, 0, 0)
                pygame.draw.rect(screen, color, rect)
                draw_text(opt, FONT, (0, 0, 128), rect.centerx, rect.centery, center=True)
            correct_text = f"Correct Answer: {shuffled_options[correct_index]}"
            draw_text(correct_text, FONT, (0, 128, 0), WIDTH//2, 480, center=True)
            pygame.display.flip()
            pygame.time.wait(1200)
    return score

def progress_screen(state, category, score, total):
    screen.fill((240, 255, 240))
    draw_text(f"{state} - {category} Complete!", BIGFONT, (0, 128, 0), WIDTH//2, HEIGHT//2-60, center=True)
    draw_text(f"Score: {score}/{total}", FONT, (0, 0, 128), WIDTH//2, HEIGHT//2, center=True)
    pygame.display.flip()
    pygame.time.wait(1200)

def result_screen(msg):
    screen.fill((255, 240, 240))
    draw_text(msg, BIGFONT, (128, 0, 0), WIDTH//2, HEIGHT//2, center=True)
    pygame.display.flip()
    pygame.time.wait(1800)

def main():
    # Try to get location from IP (geocoder)
    global PLAYER_AVATAR
    PLAYER_AVATAR = choose_avatar()
    state = None
    if geocoder:
        show_map(set(), loading=True)
        try:
            g = geocoder.ip('me')
            latlng = g.latlng
            # Simple demo: match lat/lng to state by rough bounding boxes
            if latlng:
                lat, lng = latlng
                # Andhra Pradesh (approx)
                if 13 <= lat <= 19 and 77 <= lng <= 84:
                    state = "Andhra Pradesh"
                # Telangana (approx)
                elif 16 <= lat <= 19 and 77 <= lng <= 80:
                    state = "Telangana"
                # Karnataka (approx)
                elif 11.5 <= lat <= 18 and 74 <= lng <= 78:
                    state = "Karnataka"
                # Kerala (approx)
                elif 8 <= lat <= 12.5 and 74 <= lng <= 77:
                    state = "Kerala"
                # Tamil Nadu (approx)
                elif 8 <= lat <= 13.5 and 77 <= lng <= 80:
                    state = "Tamil Nadu"
                # Puducherry (approx)
                elif 11.5 <= lat <= 12.5 and 79 <= lng <= 80:
                    state = "Puducherry"
        except Exception:
            state = None
    # Start screen
    while not state:
        show_map(set(), loading=False)
        draw_text("South India Tour", BIGFONT, (0, 0, 128), WIDTH//2, 80, center=True)
        draw_text("Enter pincode or state name to start", FONT, (0, 0, 0), WIDTH//2, 180, center=True)
        pygame.display.flip()
        start_val = input_box("Pincode or State Name:")
        state = PINCODE_MAP.get(start_val) or STATE_DATA.get(start_val.title())
        if not state:
            result_screen("Invalid! Try again.")
            state = None
        else:
            state = state if isinstance(state, str) else start_val.title()

    visited = set()
    queue = [state]
    while queue:
        current_state = queue.pop(0)
        visited.add(current_state)
        # Show map with visited and current state
        show_map(visited, current_state=current_state, loading=False)
        # Get all category keys except 'neighbours' and 'pincodes'
        categories = [k for k in STATE_DATA[current_state].keys() if k not in ("neighbours", "pincodes")]
        for category in sorted(categories):
            questions = STATE_DATA[current_state][category]
            score = mcq_screen(current_state, category, questions)
            progress_screen(current_state, category, score, len(questions))
            if score < len(questions) * 0.75:
                result_screen("Score < 75%. Try again!")
                return
        # Show map after state completion
        show_map(visited, current_state=None, loading=False)
        show_state_info(current_state)
        play_sound("unlock")
        # Show 'Next' button and wait for click
        next_btn_rect = pygame.Rect(WIDTH//2-70, HEIGHT-120, 140, 50)
        waiting_next = True
        while waiting_next:
            pygame.draw.rect(screen, (0,128,255), next_btn_rect, border_radius=12)
            draw_text("Next", BIGFONT, (255,255,255), next_btn_rect.centerx, next_btn_rect.centery, center=True)
            pygame.display.flip()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit(); sys.exit()
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    if next_btn_rect.collidepoint(event.pos):
                        waiting_next = False
        # Unlock only one neighbor (alphabetical order, not visited)
        neighbors = sorted(STATE_DATA[current_state]["neighbours"])
        next_states = [s for s in neighbors if s not in visited and s in STATE_DATA]
        if next_states:
            next_state = next_states[0]
            queue.append(next_state)
            result_screen(f"Unlocked: {next_state}")
        else:
            play_sound("complete")
            result_screen("Tour Complete! You visited all states.")
            return

if __name__ == '__main__':
    main()