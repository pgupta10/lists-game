"""The List Game - run with:  python list_game.py   (Python 3.8+, no extra installs)
Keys: F11 full screen, Esc leave full screen, Space start/pause, A show/hide adult lists."""
import math, random, time, tkinter as tk
from tkinter import ttk

SECONDS = 150
LETTERS = "ABCDEFGHIJKLMNOPRSTW"
# (group, [8 categories]); list number = position, starting at 1
LISTS = [
    # 1
    ('Original', ['Sweet/Mithai', 'City', 'Girl name', 'Decoration', 'Bird species', 'Car', 'Pizza topping', 'Grocery Item']),
    # 2
    ('Original', ['Breakfast', 'Actor Name', 'Cold things', 'Fruit', 'Indian city', 'School subject', 'Ice cream flavor', 'Thing you eat']),
    # 3
    ('Original', ['Xmas decor', 'Thing to eat', 'Boy name', 'Animal', 'Snack', 'Sport equip.', 'Drink', 'Found in bathroom']),
    # 4
    ('Original', ['Anything', 'India state', 'Nature thing', 'Spice/Herbs', 'Study related', 'Vegetable', 'double letter Word', 'Clothing item']),
    # 5
    ('Original', ['Girl name', 'Country', 'Colour', 'Thing to wear', 'Sea Animal', 'Food', 'Famous Person', 'Car part']),
    # 6
    ('Original', ['Diet things', 'Things that is green', 'Store name', 'Party decorations', 'European city', 'Animal', 'Indian male name', 'Colour']),
    # 7
    ('Original', ['Grocery item', 'Western Name', 'Occupation', 'Website', 'American city/state', 'Fruit', 'Place to hangout', 'Morning thing']),
    # 8
    ('Original', ['Party Food', 'Winter clothes', 'A country', 'Stationery', '1 vowel word', 'Web related', 'Hindi word', 'Zoo thing']),
    # 9
    ('Original', ['Girl name', 'Thing in this room', 'Shopping thing', 'Tourist place', 'Body part', 'Curry', 'River', 'A pet thing']),
    # 10
    ('Original', ['Summer thing', 'Electronic', 'Animal', 'Boy name', 'Black thing', 'Kitchen item', 'A city', 'A song']),
    # 11
    ('Kids', ['Zoo animal', 'Fruit', 'Toy', 'Colour', 'Food you love', 'Thing at school', 'Body part', 'Cartoon character']),
    # 12
    ('Kids', ['Farm animal', 'Vegetable', 'Thing in a bedroom', 'Game', 'Sweet treat', 'Boy name', 'Thing that flies', 'Clothing']),
    # 13
    ('Kids', ['Sea creature', 'Ice cream flavour', 'Girl name', 'Thing in a park', 'Sport', 'Drink', 'Thing that is round', 'Country']),
    # 14
    ('Kids', ['Pet name', 'Breakfast food', 'Thing in a schoolbag', 'Insect', 'Superpower', 'Thing that is red', 'Vehicle', 'Job']),
    # 15
    ('Kids', ['Dinosaur or reptile', 'Snack', 'Thing at the beach', 'Musical instrument', 'Storybook character', 'Thing that is soft', 'Bird', 'Place to visit']),
    # 16
    ('Kids', ['Thing in space', 'Pizza topping', 'Thing in the garden', 'Animal noise or action', 'Birthday present', 'School subject', 'Thing that is cold', 'City']),
    # 17
    ('Kids', ['Jungle animal', 'Thing in a lunchbox', 'Playground thing', 'Flower or plant', 'Magic word or spell', 'Thing with wheels', 'Shape or colour', 'Boy or girl name']),
    # 18
    ('Kids', ['Thing in the kitchen', 'Fairy tale thing', 'Thing that is yellow', 'Animal with four legs', 'Dessert', 'Hobby', 'Thing you wear on your feet', 'Weather word']),
    # 19
    ('Kids', ['Something tiny', 'Something huge', 'Something noisy', 'Something sticky', 'Something smelly', 'Something shiny', 'Something fast', 'Something slow']),
    # 20
    ('Kids', ['Camping thing', 'Holiday activity', 'Thing in a suitcase', 'Animal', 'Food at a picnic', 'Thing you see from a car', 'Country', 'Game']),
    # 21
    ('Kids', ['Christmas thing', 'Present idea', 'Winter thing', 'Festive food', 'Song or rhyme', 'Decoration', 'Thing that sparkles', 'Family word']),
    # 22
    ('Kids', ['Diwali or festival thing', 'Indian sweet', 'Indian snack', 'Thing that gives light', 'Colour', 'Clothing for a party', 'Girl name', 'Boy name']),
    # 23
    ('Kids', ['Action word', 'Describing word', 'Animal', 'Food', 'Place', 'Name', 'Object in this room', 'Thing you like']),
    # 24
    ('Kids', ['Pirate thing', 'Castle thing', 'Space explorer thing', 'Underwater thing', 'Name for a dragon', 'Magic power', 'Treasure', 'Island or country']),
    # 25
    ('Kids', ['Thing at a birthday party', 'Party game', 'Party food', 'Balloon colour', 'Gift', "Friend's name", 'Song', 'Cake flavour']),
    # 26
    ('Kids', ['Thing in a bathroom', 'Thing in a classroom', 'Thing in a supermarket', 'Thing in a hospital', 'Thing in a library', 'Thing at an airport', 'Thing on a farm', 'Thing in a toy shop']),
    # 27
    ('Kids', ['Sport', 'Sports equipment', 'Thing you can jump over', 'Outdoor game', 'Thing you can throw', 'Healthy food', 'Drink', 'Athlete or team']),
    # 28
    ('Kids', ['Invented pet name', 'Silly food', 'Thing an alien might bring', 'Excuse for being late', 'Thing a cat would say', 'Robot name', 'New sweet name', 'Thing under the bed']),
    # 29
    ('Family', ['Country', 'Capital city', 'River or lake', 'Animal', 'Food', 'Job', 'Film', 'Famous person']),
    # 30
    ('Family', ['TV show', 'Film character', 'Song title', 'Singer or band', 'Book', 'Board game', 'Video game', 'Cartoon']),
    # 31
    ('Family', ['Holiday destination', 'Thing to pack', 'Type of transport', 'Hotel thing', 'Landmark', 'Language', 'Currency or money word', 'Local dish']),
    # 32
    ('Family', ['Fruit or vegetable', 'Spice or herb', 'Indian dish', 'World dish', 'Dessert', 'Drink', 'Kitchen tool', 'Cooking action']),
    # 33
    ('Family', ['Mammal', 'Bird', 'Fish or sea life', 'Insect', 'Tree', 'Flower', 'Natural wonder', 'Weather word']),
    # 34
    ('Family', ['Historical person', 'Invention', 'Science word', 'Planet or space thing', 'Element or material', 'Body part', 'Maths word', 'Country']),
    # 35
    ('Family', ['Brand', 'Shop', 'Car make', 'App or website', 'Restaurant', 'Sweet or chocolate', 'Gadget', 'Clothing brand']),
    # 36
    ('Family', ['UK town or city', 'Indian state or city', 'European place', 'American place', 'African place', 'Asian place', 'Island', 'Mountain']),
    # 37
    ('Family', ['Film title', 'Animated film', 'Actor', 'Actress', 'Superhero or villain', 'TV food', 'Theme tune or song', 'Famous duo']),
    # 38
    ('Family', ['Thing that is blue', 'Thing that is white', 'Thing made of wood', 'Thing made of metal', 'Thing with a lid', 'Thing with buttons', 'Thing that bends', 'Thing that breaks']),
    # 39
    ('Family', ['Garden tool', 'DIY item', 'Household chore', 'Furniture', 'Appliance', 'Thing in the garage', 'Thing in the loft', 'Cleaning item']),
    # 40
    ('Family', ['Olympic sport', 'Sports person', 'Team', 'Stadium or venue', 'Exercise', 'Dance style', 'Hobby', 'Outdoor activity']),
    # 41
    ('Adults', ['Thing in an office', 'Job title', 'Meeting phrase', 'Excuse to leave work', 'Office snack', 'Email phrase', 'Work gadget', 'Reason to celebrate']),
    # 42
    ('Adults', ['Thing on a to-do list', 'Household bill', 'Supermarket item', 'Parenting phrase', 'Thing you always lose', 'DIY job', 'School run thing', 'Weekend plan']),
    # 43
    ('Adults', ['Wedding thing', 'Honeymoon place', 'Romantic film', 'Love song', 'Gift for a partner', 'Date idea', 'Pet name for a partner', 'Anniversary food']),
    # 44
    ('Adults', ['Cocktail or mocktail', 'Starter', 'Main course', 'Cheese or sauce', 'Restaurant type', 'Thing on a menu', 'Street food', 'Takeaway order']),
    # 45
    ('Adults', ['Old TV show', 'Childhood toy', 'Old-school sweet', 'Song from your youth', 'Retro gadget', 'Old film', 'Fashion trend', 'Playground game']),
    # 46
    ('Adults', ['Car model', 'Road trip item', 'Traffic annoyance', 'Town you have visited', 'Thing at a service station', 'Car part', 'Radio song', 'Travel excuse']),
    # 47
    ('Adults', ['Political or news word', 'Business word', 'Tech term', 'Science term', 'Famous scientist', 'Famous author', 'Historical event', 'Capital city']),
    # 48
    ('Adults', ['New Year resolution', 'Bad habit', 'Good habit', 'Stress reliever', 'Thing to do on a day off', 'Bucket list item', 'Guilty pleasure', 'Skill to learn']),
    # 49
    ('Adults', ['Thing that is expensive', 'Thing that is free', 'Thing people queue for', 'Thing people argue about', 'Thing that wakes you', 'Thing that sends you to sleep', 'Thing you borrow', 'Thing you never lend']),
    # 50
    ('Adults', ['Bollywood film', 'Bollywood actor', 'Hindi song', 'Indian festival', 'Indian dish', 'Cricket player', 'Indian place', 'Indian family word']),
    # 51
    ('Adults', ['Hollywood film', 'Director', 'Oscar-type actor', 'Film genre', 'Famous villain', 'Streaming series', 'Sitcom character', 'Film snack']),
    # 52
    ('Adults', ['Things in a handbag', 'Things in a wallet', 'Thing in a fridge', 'Thing in a junk drawer', 'Thing in a car boot', 'Thing in a medicine cabinet', 'Thing on a desk', 'Thing in a shed']),
    # 53
    ('Adults', ['Fictional boss name', 'Terrible gift', 'Bad first date line', 'Unlikely superpower', 'Name for a pub', 'Name for a startup', 'Silly law', 'Reason to cancel plans']),
    # 54
    ('Adults', ['Garden plant', 'Bird', 'Wine region or grape', 'Museum or monument', 'Walking destination', 'Classic book', 'Composer or band', 'Art or craft']),
    # 55
    ('Adults', ['Airport thing', 'Country', 'City break', 'Thing in a hotel', 'Local drink', 'Tourist mistake', 'Souvenir', 'Foreign word']),
    # 56
    ('Adults', ['Health food', 'Gym thing', 'Sport', 'Spa thing', 'Vegetable', 'Breakfast', 'Outdoor gear', 'Running excuse']),
    # 57
    ('Adults', ['Fancy dress idea', 'Party theme', 'Party drink', 'Dance song', 'Party game', 'Snack', 'Karaoke song', 'Famous guest']),
    # 58
    ('Adults', ['Website', 'Phone app', 'Gadget', 'Online shopping buy', 'Password you should not use', 'Social media word', 'Video topic', 'Tech annoyance']),
    # 59
    ('Adults', ['Thing that is hot', 'Thing that is sharp', 'Thing that is heavy', 'Thing that is fragile', 'Thing that is square', 'Thing that smells nice', 'Thing that is striped', 'Thing that floats']),
    # 60
    ('Adults', ['Proverb or saying word', 'Emotion', 'Personality word', 'Compliment', 'Nickname', 'Animal you resemble', 'Dream job', 'Dream holiday']),
    # 61
    ('Kids', ['Puppy or kitten name', 'Animal that hops', 'Fruit', 'Toy', 'Thing you can draw', 'Thing in the sky', 'Food', 'Colour']),
    # 62
    ('Kids', ['Thing that makes you laugh', 'Animal with a tail', 'Sweet', 'Thing in a bag', 'Thing at the park', 'Name', 'Sport', 'Thing that is blue']),
    # 63
    ('Kids', ['Thing in a jungle', 'Thing in a castle', 'Thing in a house', 'Thing you can ride', 'Thing you can eat cold', 'Animal that swims', 'Game', 'Flower or tree']),
    # 64
    ('Kids', ['Thing that is green', 'Thing that is pink', 'Thing that is brown', 'Thing that is white', 'Thing that is black', 'Thing that is orange', 'Thing that is purple', 'Thing that is gold']),
    # 65
    ('Kids', ['Baby animal or pet', 'Cartoon or film', 'Thing in a party bag', 'Thing on your head', 'Thing with buttons', 'Thing that bounces', 'Snack', 'Town or city']),
    # 66
    ('Kids', ['Rainy day activity', 'Thing in a pencil case', 'Thing at bedtime', 'Morning thing', 'Thing you wash', 'Thing you share', 'Thing you build', 'Thing you collect']),
    # 67
    ('Kids', ['Food that is crunchy', 'Food that is soft', 'Food that is sour', 'Fruit or berry', 'Sandwich filling', 'Cereal or breakfast', 'Cake or biscuit', 'Drink']),
    # 68
    ('Kids', ['Animal with stripes or spots', 'Animal that is big', 'Animal that is tiny', 'Animal that lives in water', 'Animal that lives in trees', 'Night animal', 'Animal from a story', 'Made-up animal']),
    # 69
    ('Kids', ['Thing at a circus', 'Thing at a funfair', 'Thing at a swimming pool', 'Thing at a zoo', 'Thing at a farm', 'Thing at a cinema', 'Thing at a playground', 'Thing at a sweet shop']),
    # 70
    ('Kids', ['Job you want to do', 'Person who helps us', 'Tool a person uses', 'Uniform or clothing', 'Vehicle', 'Place people work', 'Name', 'Something kind to do']),
    # 71
    ('Family', ['Thing we do on Sunday', 'Family meal', 'Thing Mum says', 'Thing Dad says', 'Favourite treat', 'Board or card game', 'Family trip place', 'Chore']),
    # 72
    ('Family', ['Thing on holiday', 'Beach thing', 'Airport thing', 'Thing in a suitcase', 'Country', 'Holiday food', 'Way to travel', 'Souvenir']),
    # 73
    ('Family', ['Thing in our kitchen', 'Thing in our living room', 'Thing in a bedroom', 'Thing in the bathroom', 'Thing in the garden', 'Thing in the car', 'Thing by the front door', 'Thing in a cupboard']),
    # 74
    ('Family', ['Animal', 'Plant', 'Food', 'Place', 'Name', 'Object', 'Colour', 'Activity']),
    # 75
    ('Family', ['Festival', 'Festival food', 'Decoration', 'Gift', 'Thing to wear', 'Song or dance', 'Game', 'Family word']),
    # 76
    ('Family', ['Film or show', 'Story character', 'Book', 'Song', 'Singer', 'Villain', 'Hero', 'Magical thing']),
    # 77
    ('Family', ['Thing that is loud', 'Thing that is quiet', 'Thing that is fast', 'Thing that is slow', 'Thing that is heavy', 'Thing that is light', 'Thing that is old', 'Thing that is new']),
    # 78
    ('Family', ['Picnic food', 'Picnic item', 'Thing seen on a walk', 'Bird', 'Insect or bug', 'Tree or flower', 'Weather word', 'Outdoor game']),
]
HINTS = [('animal', 'Zoo, farm, sea, jungle or pets'), ('name', 'Friends, family, class or storybooks'), ('food', 'Breakfast, lunch, dinner or treats'), ('eat', 'Look in the fridge or lunchbox'), ('fruit', 'Picture the fruit aisle'), ('veg', 'What goes in a soup or salad?'), ('colour', 'Think of crayons and paint pots'), ('country', 'Picture a world map'), ('city', 'Places you visited or heard on the news'), ('place', 'Somewhere near, then somewhere far'), ('sport', 'Games with a ball, in water or on a track'), ('game', 'Indoors, outdoors and on screens'), ('toy', 'Look around a toy box'), ('school', 'Classroom, bag and playground'), ('drink', 'Hot, cold and fizzy'), ('job', 'Who helps you during the week?'), ('film', 'Cartoons count too'), ('song', 'Sing one in your head'), ('wear', 'Head, body, then feet'), ('cloth', 'Head, body, then feet'), ('thing', 'Look around you, then picture each room')]
BG, FG, ACCENT, WARN = "#ffffff", "#14202b", "#0b5cad", "#c0262d"
SHADES = ("#ffd166", "#8ecae6", "#b7e4c7", "#ffadad", "#cdb4db")
FONT = "Segoe UI"


class Wheel(tk.Canvas):
    def __init__(self, master, items, on_pick):
        super().__init__(master, bg=BG, highlightthickness=0, cursor="hand2")
        self.items, self.on_pick, self.angle, self.spinning = items, on_pick, 0.0, False
        self.bind("<Configure>", lambda e: self.draw())
        self.bind("<Button-1>", lambda e: self.spin())

    def draw(self):
        self.delete("all")
        w, h = self.winfo_width(), self.winfo_height()
        r = max(min(w, h) / 2 - 20, 40)
        cx, cy, n = w / 2, h / 2 + 8, len(self.items)
        step = 360 / n
        size = max(6, int(min(r / 11, r * 2.6 / n)))
        for i, item in enumerate(self.items):
            start = self.angle + i * step
            colour = SHADES[i % len(SHADES) if i < n - 1 or n % len(SHADES) != 1 else 2]
            self.create_arc(cx - r, cy - r, cx + r, cy + r, start=start,
                            extent=step, fill=colour, outline=BG)
            mid = math.radians(start + step / 2)
            self.create_text(cx + .86 * r * math.cos(mid), cy - .86 * r * math.sin(mid),
                             text=item, fill=FG, font=(FONT, size, "bold"))
        self.create_oval(cx - r * .22, cy - r * .22, cx + r * .22, cy + r * .22, fill=BG)
        self.create_text(cx, cy, text="SPIN", font=(FONT, max(8, int(r / 12)), "bold"))
        self.create_polygon(cx - 14, cy - r - 18, cx + 14, cy - r - 18, cx, cy - r + 14, fill=WARN)

    def spin(self):
        if self.spinning:
            return
        self.spinning = True
        start, turn = self.angle, 1440 + random.uniform(0, 360)
        began, length = time.time(), 3.0

        def step():
            t = min((time.time() - began) / length, 1)
            self.angle = (start + turn * (1 - (1 - t) ** 3)) % 360
            self.draw()
            if t < 1:
                self.after(16, step)
            else:
                self.spinning = False
                index = int(((90 - self.angle) % 360) // (360 / len(self.items)))
                self.on_pick(self.items[index])
        step()


class Game(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("The List Game")
        self.geometry("1200x750")
        self.configure(bg=BG)
        self.adults, self.left, self.job, self.end = False, SECONDS, None, 0
        self.allow_hints = tk.BooleanVar(value=True)
        self.easy, self.hints = tk.BooleanVar(value=True), set()
        self.number, self.letter = tk.StringVar(value="1"), tk.StringVar(value="A")
        self.setup, self.play = tk.Frame(self, bg=BG), tk.Frame(self, bg=BG)
        self.build_setup()
        self.build_play()
        self.refresh_numbers()
        self.setup.pack(fill="both", expand=True)
        self.bind("<F11>", lambda e: self.attributes("-fullscreen", not self.attributes("-fullscreen")))
        self.bind("<Escape>", lambda e: self.attributes("-fullscreen", False))
        self.bind("<space>", lambda e: self.toggle() if self.play.winfo_ismapped() else None)
        self.bind("a", lambda e: self.toggle_adults())

    def button(self, parent, text, command):
        return tk.Button(parent, text=text, command=command, font=(FONT, 16),
                         padx=16, pady=4, takefocus=0)

    def numbers(self):
        return [str(i) for i, (g, _) in enumerate(LISTS, 1) if self.adults or g != "Adults"]

    def build_setup(self):
        s = self.setup
        s.columnconfigure((0, 1), weight=1, uniform="w")
        s.rowconfigure(1, weight=1)
        tk.Label(s, text="Click a wheel, or choose from the boxes", bg=BG, fg=FG,
                 font=(FONT, 22, "bold")).grid(row=0, column=0, columnspan=2, pady=10)
        self.list_wheel = Wheel(s, ["1"], self.number.set)
        self.list_wheel.grid(row=1, column=0, sticky="nsew")
        Wheel(s, list(LETTERS), self.letter.set).grid(row=1, column=1, sticky="nsew")
        self.boxes = []
        for col, (label, var, values) in enumerate(
                (("List", self.number, []), ("Letter", self.letter, list(LETTERS)))):
            f = tk.Frame(s, bg=BG)
            f.grid(row=2, column=col)
            tk.Label(f, text=label, bg=BG, fg=FG, font=(FONT, 24)).pack(side="left", padx=8)
            box = ttk.Combobox(f, textvariable=var, values=values, width=4,
                               state="readonly", font=(FONT, 28, "bold"))
            box.pack(side="left")
            self.boxes.append(box)
        row = tk.Frame(s, bg=BG)
        row.grid(row=3, column=0, columnspan=2, pady=16)
        self.button(row, "Show list", self.show_play).pack(side="left", padx=12)
        tk.Checkbutton(row, text="Easy: 6 categories", variable=self.easy, bg=BG,
                       fg=FG, font=(FONT, 14)).pack(side="left")
        tk.Checkbutton(row, text="Allow hints", variable=self.allow_hints, bg=BG,
                       fg=FG, font=(FONT, 14)).pack(side="left", padx=12)

    def build_play(self):
        p = self.play
        bar = tk.Frame(p, bg=BG)
        bar.pack(side="bottom", pady=12)
        self.start_button = self.button(bar, "Start", self.toggle)
        self.start_button.pack(side="left", padx=8)
        self.button(bar, "Reset timer", self.reset).pack(side="left", padx=8)
        self.button(bar, "Next round", self.show_setup).pack(side="left", padx=8)
        self.board = tk.Canvas(p, bg=BG, highlightthickness=0)
        self.board.pack(fill="both", expand=True)
        self.board.bind("<Configure>", lambda e: self.draw_board())

    def draw_board(self):
        b = self.board
        b.delete("all")
        w, h = b.winfo_width(), b.winfo_height()
        n = int(self.number.get())
        group, cats = LISTS[n - 1]
        big = -int(min(h * .17, w * .1))
        b.create_text(w * .2, h * .13, text=self.letter.get(), fill=ACCENT, font=(FONT, big, "bold"))
        b.create_text(w * .5, h * .13, text=f"List {n}\n{group}", fill=FG,
                      justify="center", font=(FONT, -int(min(h * .045, w * .03))))
        clock = f"{self.left // 60}:{self.left % 60:02d}" if self.left else "STOP"
        b.create_text(w * .8, h * .13, text=clock, fill=WARN if self.left <= 10 else FG,
                      font=(FONT, big, "bold"))
        size = -int(min(h * .055, w * .028))
        hidden = self.left == SECONDS and not self.job
        count = 6 if self.easy.get() else 8
        for i, cat in enumerate(cats[:count]):
            per = count // 2
            x, y = w * (.06 + .48 * (i // per)), h * (.36 + .17 * (i % per))
            b.create_text(x, y, anchor="w", width=w * .42, fill=FG, font=(FONT, size),
                          text=f"{i + 1}.  " + ("" if hidden else cat), tags=f"c{i}")
            b.tag_bind(f"c{i}", "<Button-1>", lambda e, i=i: self.hint(i))
            if i in self.hints and not hidden:
                letter = self.letter.get()
                tip = next((t for k, t in HINTS if k in cat.lower()), f"Say the sounds: {letter}a, {letter}e, {letter}i, {letter}o, {letter}u")
                b.create_text(x, y + h * .045, anchor="w", text=tip, fill=ACCENT,
                              font=(FONT, -int(min(h * .03, w * .017))))
            b.create_line(x, y + h * .065, x + w * .42, y + h * .065, fill="#c9d1d9")

    def hint(self, i):
        if self.allow_hints.get() and (self.left < SECONDS or self.job):
            self.hints.add(i)
            self.draw_board()

    def toggle(self):
        if self.job:
            self.stop()
        elif self.left:
            self.end = time.time() + self.left
            self.start_button.config(text="Pause")
            self.tick()
        self.draw_board()

    def tick(self):
        self.left = max(0, math.ceil(self.end - time.time()))
        if self.left:
            self.job = self.after(200, self.tick)
        else:
            self.job = None
            self.start_button.config(text="Start")
            self.bell()
        self.draw_board()

    def stop(self):
        if self.job:
            self.after_cancel(self.job)
        self.job = None
        self.start_button.config(text="Start")

    def reset(self):
        self.stop()
        self.left = SECONDS
        self.hints.clear()
        self.draw_board()

    def show_play(self):
        self.setup.pack_forget()
        self.play.pack(fill="both", expand=True)
        self.reset()

    def show_setup(self):
        self.stop()
        self.play.pack_forget()
        self.setup.pack(fill="both", expand=True)

    def refresh_numbers(self):
        values = self.numbers()
        self.boxes[0].config(values=values)
        if self.number.get() not in values:
            self.number.set(values[0])
        self.list_wheel.items = values
        self.list_wheel.draw()

    def toggle_adults(self):
        if self.setup.winfo_ismapped() and not self.list_wheel.spinning:
            self.adults = not self.adults
            self.refresh_numbers()


if __name__ == "__main__":
    Game().mainloop()
