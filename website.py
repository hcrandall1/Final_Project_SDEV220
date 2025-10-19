from flask import Flask, render_template, request, redirect
import random
import json
import os


app = Flask(__name__)
reservations = []  

# Staff Data
staff_members = [
    {
        "name": "Alex",
        "title": "Inventory Manager",
        "available_days": ["Monday", "Friday"],
        "pay": "$15/hr",
        "contact": "alexf@example.com"
    },
    {
        "name": "Jordan",
        "title": "Customer Experience Lead",
        "available_days": ["Tuesday", "Wednesday", "Thursday"],
        "pay": "$20/hr",
        "contact": "jordanl@example.com"
    },
    {
        "name": "Taylor",
        "title": "Digital Archivist",
        "available_days": [],
        "pay": "$18/hr",
        "contact": "taylors@example.com"
    },
    {
        "name": "Morgan",
        "title": "Visual Merchandiser",
        "available_days": [],
        "pay": "$17/hr",
        "contact": "morgan@example.com"
    },
    {
        "name": "Riley",
        "title": "Community Engagement Coordinator",
        "available_days": [],
        "pay": "$16/hr",
        "contact": "riley@example.com"
    }
]

# Album Inventory
albums = []
albums += [
        {
        'title': '1989',
        'artist': 'Taylor Swift',
        'genre': 'Pop',
        'price': '$19.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/en/f/f6/Taylor_Swift_-_1989.png'
    },
    {
        'title': 'Future Nostalgia',
        'artist': 'Dua Lipa',
        'genre': 'Pop',
        'price': '$17.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/en/5/5e/Dua_Lipa_-_Future_Nostalgia_%28Official_Album_Cover%29.png'
    },
    {
        'title': 'Thriller',
        'artist': 'Michael Jackson',
        'genre': 'Pop',
        'price': '$21.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/en/5/55/Michael_Jackson_-_Thriller.png'
    },
    {
        'title': 'Chromatica',
        'artist': 'Lady Gaga',
        'genre': 'Pop',
        'price': '$18.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/en/4/4f/Lady_Gaga_-_Chromatica.png'
    },
    {
        'title': 'Fine Line',
        'artist': 'Harry Styles',
        'genre': 'Pop',
        'price': '$16.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/en/1/1b/Harry_Styles_-_Fine_Line.png'
    },
    {
        'title': 'Emotion',
        'artist': 'Carly Rae Jepsen',
        'genre': 'Pop',
        'price': '$14.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/en/7/7b/Carly_Rae_Jepsen_-_Emotion.png'
    },
    {
        'title': 'Midnights',
        'artist': 'Taylor Swift',
        'genre': 'Pop',
        'price': '$19.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/en/9/9f/Taylor_Swift_-_Midnights.png'
    },
    {
        'title': 'Teenage Dream',
        'artist': 'Katy Perry',
        'genre': 'Pop',
        'price': '$15.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/en/8/8b/Katy_Perry_-_Teenage_Dream.png'
    },
    {
        'title': 'Confessions',
        'artist': 'Usher',
        'genre': 'Pop',
        'price': '$13.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/en/0/0e/Usher_-_Confessions_album_cover.png'
    },
    {
        'title': '25',
        'artist': 'Adele',
        'genre': 'Pop',
        'price': '$20.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/en/1/1b/Adele_-_25_%28Official_Album_Cover%29.png'
    },
    ]
albums += [
        {
        'title': 'Abbey Road',
        'artist': 'The Beatles',
        'genre': 'Rock',
        'price': '$24.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/en/4/42/Beatles_-_Abbey_Road.jpg'
    },
    {
        'title': 'Led Zeppelin IV',
        'artist': 'Led Zeppelin',
        'genre': 'Rock',
        'price': '$22.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/en/9/9f/Led_Zeppelin_-_Led_Zeppelin_IV.jpg'
    },
    {
        'title': 'Born to Run',
        'artist': 'Bruce Springsteen',
        'genre': 'Rock',
        'price': '$20.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/en/0/0c/Born_to_Run_(Front_Cover).jpg'
    },
    {
        'title': 'The Joshua Tree',
        'artist': 'U2',
        'genre': 'Rock',
        'price': '$19.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/en/e/e7/The_Joshua_Tree.png'
    },
    {
        'title': 'Rumours',
        'artist': 'Fleetwood Mac',
        'genre': 'Rock',
        'price': '$18.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/en/f/fb/FMacRumours.PNG'
    },
    {
        'title': 'OK Computer',
        'artist': 'Radiohead',
        'genre': 'Rock',
        'price': '$21.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/en/a/a1/Radiohead.okcomputer.albumart.jpg'
    },
    {
        'title': 'American Idiot',
        'artist': 'Green Day',
        'genre': 'Rock',
        'price': '$17.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/en/e/e6/American_idiot_cover.jpg'
    },
    {
        'title': 'A Night at the Opera',
        'artist': 'Queen',
        'genre': 'Rock',
        'price': '$19.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/en/0/00/Queen_A_Night_At_The_Opera.png'
    },
    {
        'title': 'Hotel California',
        'artist': 'Eagles',
        'genre': 'Rock',
        'price': '$23.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/en/4/49/Hotelcalifornia.jpg'
    },
    {
        'title': 'Back in Black',
        'artist': 'AC/DC',
        'genre': 'Rock',
        'price': '$22.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/commons/2/2f/ACDC_Back_in_Black.png'
    },
    ]
albums += [
        {
        'title': 'Master of Puppets',
        'artist': 'Metallica',
        'genre': 'Metal',
        'price': '$21.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/en/b/b2/Metallica_-_Master_of_Puppets_cover.jpg'
    },
    {
        'title': 'Paranoid',
        'artist': 'Black Sabbath',
        'genre': 'Metal',
        'price': '$19.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/en/6/64/Black_Sabbath_-_Paranoid.jpg'
    },
    {
        'title': 'Rust in Peace',
        'artist': 'Megadeth',
        'genre': 'Metal',
        'price': '$20.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/en/5/5c/Megadeth_-_Rust_in_Peace.jpg'
    },
    {
        'title': 'Toxicity',
        'artist': 'System of a Down',
        'genre': 'Metal',
        'price': '$18.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/en/6/64/SystemofaDownToxicityalbumcover.jpg'
    },
    {
        'title': 'The Number of the Beast',
        'artist': 'Iron Maiden',
        'genre': 'Metal',
        'price': '$22.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/en/4/49/Iron_Maiden_-_The_Number_of_the_Beast.jpg'
    },
    {
        'title': 'Lateralus',
        'artist': 'Tool',
        'genre': 'Metal',
        'price': '$23.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/en/6/60/Tool_-_Lateralus.jpg'
    },
    {
        'title': 'Reign in Blood',
        'artist': 'Slayer',
        'genre': 'Metal',
        'price': '$19.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/en/1/16/Reign_in_blood.jpg'
    },
    {
        'title': 'Blackwater Park',
        'artist': 'Opeth',
        'genre': 'Metal',
        'price': '$21.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/en/4/4e/OpethBlackwaterPark.jpg'
    },
    {
        'title': 'Ascendancy',
        'artist': 'Trivium',
        'genre': 'Metal',
        'price': '$17.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/en/3/3e/Trivium_-_Ascendancy.jpg'
    },
    {
        'title': 'Fortitude',
        'artist': 'Gojira',
        'genre': 'Metal',
        'price': '$20.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/en/2/2e/Gojira_-_Fortitude.png'
    },
    ]
albums += [
    {
        'title': 'Golden Hour',
        'artist': 'Kacey Musgraves',
        'genre': 'Country',
        'price': '$18.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/en/4/45/Kacey_Musgraves_-_Golden_Hour.png'
    },
    {
        'title': 'Traveller',
        'artist': 'Chris Stapleton',
        'genre': 'Country',
        'price': '$19.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/en/3/3e/Chris_Stapleton_-_Traveller_%28album_cover%29.jpg'
    },
    {
        'title': 'Fearless',
        'artist': 'Taylor Swift',
        'genre': 'Country',
        'price': '$17.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/en/5/5b/Taylor_Swift_-_Fearless.png'
    },
    {
        'title': 'Red Headed Stranger',
        'artist': 'Willie Nelson',
        'genre': 'Country',
        'price': '$16.99',
        'cover_url': ''
    },
    ]
albums += [
    {
        'title': 'Texas Flood',
        'artist': 'Stevie Ray Vaughan',
        'genre': 'Blues',
        'price': '$18.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/en/2/2e/Texas_Flood.jpg'
    },
    {
        'title': 'Born Under a Bad Sign',
        'artist': 'Albert King',
        'genre': 'Blues',
        'price': '$17.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/en/8/8e/Born_Under_a_Bad_Sign_album_cover.jpg'
    },
    {
        'title': 'Live at the Regal',
        'artist': 'B.B. King',
        'genre': 'Blues',
        'price': '$19.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/en/2/2e/Live_at_the_Regal.jpg'
    },
    {
        'title': 'Hard Again',
        'artist': 'Muddy Waters',
        'genre': 'Blues',
        'price': '$16.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/en/4/4e/Muddy_Waters_Hard_Again.jpg'
    },
    {
        'title': 'The Sky Is Crying',
        'artist': 'Elmore James',
        'genre': 'Blues',
        'price': '$15.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/en/4/4f/Elmore_James_-_The_Sky_Is_Crying.jpg'
    },
    {
        'title': 'Moanin’ in the Moonlight',
        'artist': 'Howlin’ Wolf',
        'genre': 'Blues',
        'price': '$14.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/en/3/3d/Moanin_in_the_Moonlight.jpg'
    },
    {
        'title': 'The Healer',
        'artist': 'John Lee Hooker',
        'genre': 'Blues',
        'price': '$18.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/en/5/5a/John_Lee_Hooker_-_The_Healer.jpg'
    },
    ]
albums += [
    {
        'title': 'Is This It',
        'artist': 'The Strokes',
        'genre': 'Alt Rock',
        'price': '$17.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/en/1/14/TheStrokesIsThisIt.jpg'
    },
    {
        'title': 'In Rainbows',
        'artist': 'Radiohead',
        'genre': 'Alt Rock',
        'price': '$19.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/en/6/6d/In_Rainbows_Official_Cover.png'
    },
    {
        'title': 'Melodrama',
        'artist': 'Lorde',
        'genre': 'Alt Rock',
        'price': '$18.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/en/7/7e/Lorde_-_Melodrama.png'
    },
    {
        'title': 'The Suburbs',
        'artist': 'Arcade Fire',
        'genre': 'Alt Rock',
        'price': '$16.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/en/5/5e/The_Suburbs_%28Front_Cover%29.jpg'
    },
    {
        'title': 'Funeral',
        'artist': 'Arcade Fire',
        'genre': 'Alt Rock',
        'price': '$15.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/en/4/4a/ArcadeFireFuneralCover.jpg'
    },
    {
        'title': 'Turn on the Bright Lights',
        'artist': 'Interpol',
        'genre': 'Alt Rock',
        'price': '$14.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/en/2/2e/Interpol_-_Turn_on_the_Bright_Lights.png'
    },
    {
        'title': 'A Moon Shaped Pool',
        'artist': 'Radiohead',
        'genre': 'Alt Rock',
        'price': '$18.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/en/6/6a/A_Moon_Shaped_Pool.png'
    },
    {
        'title': 'The Queen Is Dead',
        'artist': 'The Smiths',
        'genre': 'Alt Rock',
        'price': '$13.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/en/3/3b/The_Queen_Is_Dead_cover.png'
    },
    {
        'title': 'Hot Fuss',
        'artist': 'The Killers',
        'genre': 'Alt Rock',
        'price': '$20.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/en/6/61/The_Killers_-_Hot_Fuss.png'
    },
    {
        'title': 'Wincing the Night Away',
        'artist': 'The Shins',
        'genre': 'Alt Rock',
        'price': '$19.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/en/8/8e/Wincing_the_Night_Away.jpg'
    },
    ]
albums += [
        {
        'title': 'Discovery',
        'artist': 'Daft Punk',
        'genre': 'Electric',
        'price': '$19.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/en/a/ae/Daft_Punk_-_Discovery.jpg'
    },
    {
        'title': 'Immunity',
        'artist': 'Jon Hopkins',
        'genre': 'Electric',
        'price': '$18.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/en/2/2e/Jon_Hopkins_-_Immunity_album_cover.jpg'
    },
    {
        'title': 'Play',
        'artist': 'Moby',
        'genre': 'Electric',
        'price': '$17.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/en/4/4c/Moby_Play_albumcover.jpg'
    },
    {
        'title': 'Syro',
        'artist': 'Aphex Twin',
        'genre': 'Electric',
        'price': '$20.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/en/b/bb/Aphex_Twin_-_Syro_cover.jpg'
    },
    {
        'title': 'We Were Young',
        'artist': 'Petit Biscuit',
        'genre': 'Electric',
        'price': '$15.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/en/2/2e/Petit_Biscuit_-_Presence.png'
    },
    {
        'title': 'Actual Life',
        'artist': 'Fred again..',
        'genre': 'Electric',
        'price': '$16.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/en/3/3e/Fred_Again_-_Actual_Life.jpg'
    },
    {
        'title': 'Cross',
        'artist': 'Justice',
        'genre': 'Electric',
        'price': '$18.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/en/4/4e/Justice_-_Cross.png'
    },
    {
        'title': 'Flume',
        'artist': 'Flume',
        'genre': 'Electric',
        'price': '$17.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/en/4/4c/Flume_album_cover.jpg'
    },
    {
        'title': 'Untrue',
        'artist': 'Burial',
        'genre': 'Electric',
        'price': '$14.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/en/4/4e/Burial_-_Untrue.jpg'
    },
    {
        'title': 'Random Access Memories',
        'artist': 'Daft Punk',
        'genre': 'Electric',
        'price': '$21.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/en/a/a7/Random_Access_Memories.jpg'
    },
    ]
albums += [
    {
        'title': 'To Pimp a Butterfly',
        'artist': 'Kendrick Lamar',
        'genre': 'Hip-Hop',
        'price': '$21.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/en/9/9e/To_Pimp_a_Butterfly_cover.png'
    },
    {
        'title': 'The Miseducation of Lauryn Hill',
        'artist': 'Lauryn Hill',
        'genre': 'Hip-Hop',
        'price': '$19.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/en/0/0b/LaurynHillTheMiseducationofLaurynHillalbumcover.jpg'
    },
    {
        'title': 'good kid, m.A.A.d city',
        'artist': 'Kendrick Lamar',
        'genre': 'Hip-Hop',
        'price': '$20.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/en/9/9e/Gkmc_cover.jpg'
    },
    {
        'title': 'The Blueprint',
        'artist': 'Jay-Z',
        'genre': 'Hip-Hop',
        'price': '$18.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/en/2/20/The_Blueprint.png'
    },
    {
        'title': 'My Beautiful Dark Twisted Fantasy',
        'artist': 'Kanye West',
        'genre': 'Hip-Hop',
        'price': '$22.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/en/f/f2/My_Beautiful_Dark_Twisted_Fantasy.jpg'
    },
    {
        'title': 'Illmatic',
        'artist': 'Nas',
        'genre': 'Hip-Hop',
        'price': '$17.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/en/2/27/NasIllmatic.jpg'
    },
    {
        'title': 'The College Dropout',
        'artist': 'Kanye West',
        'genre': 'Hip-Hop',
        'price': '$19.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/en/a/a3/Kanyewest_collegedropout.jpg'
    },
    {
        'title': 'Get Rich or Die Tryin’',
        'artist': '50 Cent',
        'genre': 'Hip-Hop',
        'price': '$18.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/en/9/9b/50_Cent_-_Get_Rich_Or_Die_Tryin%27_album.jpg'
    },
    {
        'title': 'DAMN.',
        'artist': 'Kendrick Lamar',
        'genre': 'Hip-Hop',
        'price': '$21.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/en/5/51/Kendrick_Lamar_-_Damn.png'
    },
    {
        'title': 'The Marshall Mathers LP',
        'artist': 'Eminem',
        'genre': 'Hip-Hop',
        'price': '$20.99',
        'cover_url': 'https://upload.wikimedia.org/wikipedia/en/3/35/The_Marshall_Mathers_LP.jpg'
    },
    ]


    
# 🔹 Inventory Page
@app.route('/inventory')
def inventory():
    genre_filter = request.args.get('genre')
    price_filter = request.args.get('price')  # e.g. "20"

    filtered_albums = albums

    # Genre filter
    if genre_filter:
        filtered_albums = [a for a in filtered_albums if a['genre'].lower() == genre_filter.lower()]

    # Price filter
    if price_filter:
        try:
            max_price = float(price_filter)
            filtered_albums = [
                a for a in filtered_albums
                if float(a['price'].replace('$', '')) <= max_price
            ]
        except ValueError:
            pass  # Ignore invalid price input

    return render_template("inventory.html", albums=filtered_albums)
    

@app.route("/")
def home():
    global albums
    featured_albums = random.sample(albums, 3) if len(albums) >= 3 else albums
    return render_template("web.html", featured_albums=featured_albums)

    # Apply genre filter
    if genre_filter:
        albums = [album for album in albums if album['genre'] == genre_filter]

    # Apply price filter
    def price_to_float(price_str):
        return float(price_str.replace('$', ''))

    if price_filter:
        if price_filter == 'under5':
            albums = [a for a in albums if price_to_float(a['price']) < 5]
        elif price_filter == '6to10':
            albums = [a for a in albums if 6 <= price_to_float(a['price']) <= 10]
        elif price_filter == '11to15':
            albums = [a for a in albums if 11 <= price_to_float(a['price']) <= 15]
        elif price_filter == '16to20':
            albums = [a for a in albums if 16 <= price_to_float(a['price']) <= 20]
        elif price_filter == '20up':
            albums = [a for a in albums if price_to_float(a['price']) > 20]

    return render_template('inventory.html', albums=albums)

# 🔹 Reservation Form Page
@app.route('/reserve', methods=['POST'])
def reserve():
    album_title = request.form['album_title']
    return render_template('reserve.html', album_title=album_title)

# 🔹 Reservation Confirmation
@app.route('/confirm_reservation', methods=['POST'])
def confirm_reservation():
    reservation = {
        'album_title': request.form['album_title'],
        'first_name': request.form['first_name'],
        'last_name': request.form['last_name'],
        'phone_number': request.form['phone_number']
    }
    save_data("reservations.json", reservation)  # ✅ Save to file

    return render_template('confirmation.html',
                           first_name=reservation['first_name'],
                           last_name=reservation['last_name'],
                           album_title=reservation['album_title'])

# 🔹 Run the app

@app.route("/staff")
def staff():
    return render_template("staff.html", staff_members=staff_members)

@app.route("/schedule")
def schedule():
    employee_name = request.args.get("employee")
    selected = next((s for s in staff_members if s["name"] == employee_name), None)
    return render_template("schedule.html", employee=selected)

@app.route("/confirm", methods=["POST"])
def confirm():
    first_name = request.form.get("first_name")
    last_name = request.form.get("last_name")
    phone_number = request.form.get("phone_number")
    album_title = request.form.get("album_title")
    employee = request.form.get("employee")
    day = request.form.get("day")

    if album_title:
        reservation = {
            "first_name": first_name,
            "last_name": last_name,
            "phone_number": phone_number,
            "album_title": album_title
        }
        save_data("reservations.json", reservation)

    elif employee and day:
        appointment = {
            "first_name": first_name,
            "last_name": last_name,
            "phone_number": phone_number,
            "employee": employee,
            "day": day
        }
        save_data("appointments.json", appointment)

    return render_template("confirmation.html",
        first_name=first_name,
        last_name=last_name,
        phone_number=phone_number,
        album_title=album_title,
        employee=employee,
        day=day
    )

    return render_template("confirmation.html",
        first_name=first_name,
        last_name=last_name,
        phone_number=phone_number,
        album_title=album_title,
        employee=employee,
        day=day
    )

#IMPORTANT code to access admin page is 0000

@app.route("/staff-login", methods=["GET", "POST"])
def staff_login():
    error = None
    if request.method == "POST":
        code = request.form.get("code")
        if code == "0000":
            return redirect("/admin")
        else:
            error = "Invalid code. Please try again."
    return render_template("staff-login.html", error=error)

@app.route("/admin")
def admin():
    return render_template("admin.html")

def load_data(filename):
    if os.path.exists(filename):
        with open(filename, "r") as f:
            return json.load(f)
    return []

def save_data(filename, entry):
    data = load_data(filename)
    data.append(entry)
    with open(filename, "w") as f:
        json.dump(data, f, indent=4)


@app.route("/reservation-log")
def reservation_log():
    reservations = load_data("reservations.json")
    appointments = load_data("appointments.json")
    return render_template("reservation.html", reservations=reservations, appointments=appointments)

@app.route("/employee-sheet")
def employee_sheet():
    return render_template("employee_sheet.html", staff=staff_members)

if __name__ == '__main__':
    app.run(debug=True)