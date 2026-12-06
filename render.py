#!/usr/bin/env python3
"""THE SUNDAY GLOBE -- one image summing up Sunday 6 December 2026.

Fresh renderer written 6 Dec 2026 for make.fun news-image-20261206.
Draws a dense broadsheet front page with Pillow (DejaVu fonts) and saves
a deterministic 1024x1024 PNG. No network, no randomness, fixed fonts.
Stdout prints the story count and the output path.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (17, 17, 17)
RULE = (17, 17, 17)
RED = (178, 34, 34)
BLUE = (28, 58, 110)
GREY = (96, 92, 84)
LIGHT = (232, 226, 210)
FAINT = (214, 207, 190)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIFB = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANSB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
MONOB = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"

_cache = {}


def font(path, size):
    key = (path, size)
    if key not in _cache:
        _cache[key] = ImageFont.truetype(path, size)
    return _cache[key]


def wrap(draw, text, fnt, width):
    """Greedy word wrap; returns list of lines that fit `width` px."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, fnt, width, fill=INK, leading=None):
    """Draw wrapped text; returns y just below the last line."""
    if leading is None:
        leading = fnt.size + 3
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


# ---------------------------------------------------------------- stories
# (region, headline, one-line summary, day, source)
# Every story happened or was first reported 5-6 Dec 2026.
STORIES = [
    # --- Middle East & the Gulf ---
    ("MIDDLE EAST", "Iran and Saudi ministers meet in Doha as Gulf war fears grow",
     "Foreign ministers hold rare direct talks at the Doha Forum while Tehran warns the US-Iran war could spiral out of control.", "6 Dec", "AL JAZEERA"),
    ("MIDDLE EAST", "Reko Diq mine stormed: eight dead, workers held hostage",
     "Baloch militants attack the copper-gold camp in Pakistan; three foreign nationals among the dead, dozens held hostage overnight.", "6 Dec", "BBC"),
    ("MIDDLE EAST", "Hezbollah launches political campaign to defend its existence",
     "The movement says it will fight politically for its survival as pressure mounts over its weapons and its role in Lebanon.", "6 Dec", "BBC"),
    ("MIDDLE EAST", "US warplane loss under investigation as Gulf tensions bite",
     "Washington probes the F-16 crash near Hormuz; the US Senate is set to vote within days on Trump's Saudi civilian nuclear deal.", "5 Dec", "REUTERS"),
    # --- Americas ---
    ("AMERICAS", "Fort Hood gunman executed by firing squad after 17 years",
     "Nidal Hasan is put to death at 1:08 p.m. in the US military's first execution since 1961; witnesses say he made no sound.", "5 Dec", "REUTERS"),
    ("AMERICAS", "Trump names Mike Waltz as next White House press secretary",
     "The UN ambassador moves to the podium from January 2027, weeks after the 'Signalgate' affair that cost him his last job.", "5 Dec", "AP"),
    ("AMERICAS", "Trump defends foreign policy at Reagan Library",
     "In Simi Valley the president rejects criticism of a foreign policy that has cost him at the polls, and touts the Iran campaign.", "5 Dec", "AP"),
    ("AMERICAS", "Mangione lawyers ask for 25-year maximum sentence",
     "Lawyers for Luigi Mangione, who pleaded guilty to the 2024 murder of UnitedHealthcare chief Brian Thompson, seek the cap.", "5 Dec", "BBC"),
    ("AMERICAS", "Cuba condemns plane dropping leaflets over Havana",
     "Havana calls the leaflet drop by a Canadian pilot a violation of its airspace; the pilot is detained.", "6 Dec", "BBC"),
    ("AMERICAS", "Chile arrests 14 French athletes over Atacama flag stunt",
     "The athletes are held after planting a flag at a sacred desert geoglyph in northern Chile.", "5 Dec", "AP"),
    # --- Europe ---
    ("EUROPE", "MI6 chief: Russia weaponising lies, boosted by AI",
     "Britain's spy chief warns of Russian sabotage, assassinations and cyber attacks in a key election year.", "6 Dec", "BBC"),
    ("EUROPE", "Greece tax site knocked offline by cyber-attack",
     "The revenue service's portal is taken down temporarily; officials say no taxpayer data was taken.", "5 Dec", "BBC"),
    ("EUROPE", "Tories plan radical overhaul of UK pensions",
     "Conservatives draw up sweeping pension reform as the government faces pressure over the cost of retirement.", "6 Dec", "THE TIMES"),
    ("EUROPE", "BBC boss warns of 'inevitable spiral of decline'",
     "The director-general says the BBC needs radical reform after a backlash over funding and trust.", "6 Dec", "BBC"),
    ("EUROPE", "Channel 5 chief axed David Jason's Captain Tom role",
     "The channel's boss says he dropped the casting after being 'stung' by the Phillip Schofield row.", "6 Dec", "BBC"),
    ("EUROPE", "Trafalgar Square tree felled in Norway: 'Jolly Cheery'",
     "This year's Christmas tree is cut in Norway and begins its journey to London, where it has stood since 1947.", "5 Dec", "BBC"),
    ("EUROPE", "King and Queen reveal 2026 Christmas card",
     "The royal couple's card is published, days after the King hosted the state visit season's final engagements.", "6 Dec", "BBC"),
    ("EUROPE", "Zelensky calls Trump's 'friend' remark on Putin 'strange'",
     "Ukraine's president pushes back as peace talks stall and allies link diplomacy to Moscow naming a date for talks.", "5 Dec", "AP"),
    # --- Asia-Pacific ---
    ("ASIA-PACIFIC", "Tunnel fire in China kills 26 as truck tyre ignites",
     "A truck catches fire in the Jikeng tunnel in Fujian shortly before midnight; a busload of passengers is trapped by smoke.", "5 Dec", "BBC"),
    ("ASIA-PACIFIC", "India's central bank lifts repo rate to 6%",
     "The RBI raises rates by 50 basis points as inflation stays high; the finance minister says the deficit target still holds.", "6 Dec", "REUTERS"),
    ("ASIA-PACIFIC", "India's mehndi joins UNESCO heritage list",
     "Henna traditions are added to UNESCO's intangible heritage list in a multinational listing India championed.", "5 Dec", "UNESCO"),
    ("ASIA-PACIFIC", "Kashmir gets first big snowfall of the season",
     "Heavy snow blankets the valley, raising hopes for winter tourism after a slow autumn.", "6 Dec", "AP"),
    ("ASIA-PACIFIC", "Kim Jong Un to visit China this week",
     "The North Korean leader is due in Beijing by train for a second meeting with Xi Jinping this year.", "5 Dec", "AP"),
    ("ASIA-PACIFIC", "DMK MLA arrested over threats to woman official",
     "Police in Tamil Nadu arrest the legislator after an alleged threat to a woman government officer.", "6 Dec", "AP"),
    ("ASIA-PACIFIC", "Modi to visit Charan Singh's village in UP",
     "The prime minister prepares a visit to the late leader's village as Uttar Pradesh electioneering builds.", "6 Dec", "AP"),
    ("ASIA-PACIFIC", "India panel flags fall in education loans",
     "A parliamentary committee warns education borrowing is shrinking even as fees keep climbing.", "6 Dec", "AP"),
    ("ASIA-PACIFIC", "Surfer dies in shark attack off eastern Australia",
     "A man in his 20s is killed at Handkerchief Beach, New South Wales, in a dawn search-and-rescue operation.", "6 Dec", "BBC"),
    # --- Africa ---
    ("AFRICA", "Gambia votes with marbles as Barrow seeks third term",
     "Voters drop glass marbles into drums bearing candidates' pictures; results are due today, Sunday.", "5 Dec", "AP"),
    ("AFRICA", "Ghana and South Africa near Women's World Cup",
     "Ghana hit Papua New Guinea 7-0 and South Africa beat Uzbekistan 3-0 to top their playoff pool in Morocco.", "5 Dec", "REUTERS"),
    # --- Markets & money ---
    ("MARKETS", "US shed 6,000 jobs in November, data show",
     "Payrolls fall for the first time in months as the Fed heads into its 9 December meeting with a hike priced in.", "5 Dec", "BLS"),
    ("MARKETS", "India on track for deficit target, minister says",
     "Nirmala Sitharaman says India will meet its FY27 fiscal deficit and revenue goals despite the rate rise.", "6 Dec", "REUTERS"),
    ("MARKETS", "Seven Indian states call sessions on women's quota",
     "NDA-ruled states announce special sittings to ratify the women's reservation legislation.", "6 Dec", "AP"),
    # --- Tech ---
    ("TECH", "Huang 'does not recall' 250 times in Senate grilling",
     "Nvidia's chief dodges question after question in closed-door testimony; House chairmen publish the transcript.", "6 Dec", "BBC"),
    ("TECH", "OpenAI and Anthropic rush safeguards after NSA warning",
     "The labs speed up work to stop cryptography attacks after US intelligence flags the risk.", "6 Dec", "BBC"),
    ("TECH", "London marchers demand AI regulation, left and right",
     "Protesters 'unified across the political spectrum' march in London calling for curbs on artificial intelligence.", "6 Dec", "THE GUARDIAN"),
    # --- Sport ---
    ("SPORT", "Ireland seal World Cup place before record 50,549",
     "Anna Patten and Emily Murphy score as Ireland beat Poland 2-0 in Dublin, 3-0 on aggregate, to reach Brazil 2027.", "5 Dec", "BBC"),
    ("SPORT", "Judd Trump to face new world No 1 Wu Yize in UK final",
     "Trump books a UK Championship final against China's Wu Yize, the new world number one.", "6 Dec", "BBC"),
    ("SPORT", "Raphinha landmark as Barca extend La Liga lead",
     "The Brazilian reaches a goals milestone as Barcelona stretch their advantage at the top.", "6 Dec", "BBC"),
    ("SPORT", "Man Utd game goes ahead after fans block team bus",
     "United's fixture survives a protest that stopped the team coach outside the ground.", "6 Dec", "BBC"),
    # --- Health ---
    ("HEALTH", "Indiana reports first measles death of outbreak",
     "The state's first measles-related death is confirmed as cases keep spreading across the US.", "6 Dec", "AP"),
    ("HEALTH", "Heart surgeon sacked after seven patient deaths",
     "An NHS surgeon linked to seven deaths is dismissed as the trust faces questions over supervision.", "6 Dec", "BBC"),
    # --- Funny but true (real stories) ---
    ("FUNNY BUT TRUE", "Woman bins lottery ticket, then wins GBP 12 million",
     "A Welsh woman is confirmed as a GBP 12m winner six months after throwing the ticket away.", "5 Dec", "BBC"),
    ("FUNNY BUT TRUE", "Trump gives John Wayne a whole national forest",
     "Days after an airport stripped the actor's name, the president renames the San Bernardino forest for him.", "5 Dec", "AP"),
]

LEAD = ("JET DOWN IN THE GULF",
        "F-16 crashes near the Strait of Hormuz; pilot plucked from the sea by a drone boat",
        "A US Air Force F-16 went down off Oman on Friday in the middle of the US-Iran war. "
        "An uncrewed boat reached the pilot first and hauled him aboard as the cause is investigated. "
        "Tehran warns the conflict could spiral; Gulf capitals brace for what comes next.")

TIMELINE = [
    ("03:04", "Shark attack kills surfer at Handkerchief Beach, Australia"),
    ("03:21", "BBC reports eight dead in the Reko Diq mine attack, Pakistan"),
    ("13:08", "Fort Hood gunman executed by firing squad in Texas"),
    ("17:00", "Gambia's marble polls close; counting begins in public"),
    ("19:05", "Ireland beat Poland 2-0 and reach the Women's World Cup"),
    ("22:59", "BBC explains what is known about the Pakistan mine attack"),
]

NUMBERS = [
    ("26", "killed in China tunnel fire"),
    ("8", "dead in Pakistan mine attack"),
    ("50,549", "record crowd in Dublin"),
    ("6,000", "US jobs lost in November"),
    ("GBP 12m", "lottery win, ticket binned"),
    ("250+", "'I don't recall' by Huang"),
    ("1,773", "Gambia polling stations"),
    ("7-0", "Ghana's playoff win"),
]

# Stylised continents as polygons in a 0-100 x 0-50 map box.
CONTINENTS = [
    [(4, 8), (10, 4), (20, 3), (28, 6), (30, 10), (26, 14), (22, 16), (18, 20), (14, 16), (8, 14), (4, 12)],   # N America
    [(24, 24), (30, 22), (34, 26), (32, 34), (28, 40), (25, 34), (23, 28)],                                       # S America
    [(46, 6), (54, 4), (58, 8), (54, 12), (48, 12), (45, 9)],                                                     # Europe
    [(46, 16), (56, 14), (60, 18), (58, 26), (52, 32), (47, 26), (45, 20)],                                       # Africa
    [(60, 4), (78, 3), (92, 6), (94, 12), (86, 16), (78, 14), (70, 16), (64, 12), (60, 8)],                     # Asia
    [(80, 34), (90, 32), (94, 36), (88, 40), (80, 38)],                                                           # Australia
]

# (number, lon, lat, label)
PINS = [
    (1, 57.0, 26.5, "Hormuz"), (2, -98.0, 31.0, "Texas"), (3, -0.1, 51.5, "London"),
    (4, -6.0, 53.0, "Dublin"), (5, 62.0, 29.0, "Balochistan"), (6, 118.0, 26.0, "Fujian"),
    (7, 77.0, 28.5, "Delhi"), (8, -16.6, 13.4, "Banjul"), (9, -0.2, 5.6, "Accra"),
    (10, 151.0, -33.8, "Sydney"), (11, -70.0, -33.0, "Santiago"), (12, 51.5, 25.3, "Doha"),
]

REGION_ORDER = ["MIDDLE EAST", "AMERICAS", "EUROPE", "ASIA-PACIFIC",
                "AFRICA", "MARKETS", "TECH", "SPORT", "HEALTH", "FUNNY BUT TRUE"]
COLUMNS = [["MIDDLE EAST", "AMERICAS"],
           ["EUROPE", "AFRICA"],
           ["ASIA-PACIFIC", "HEALTH"],
           ["MARKETS", "TECH", "SPORT", "FUNNY BUT TRUE"]]

# Per-pin pixel nudges so clustered datelines stay legible.
PIN_DXDY = {3: (-9, -9), 4: (-13, 9), 5: (7, -8), 6: (10, -4), 7: (10, 8), 8: (-9, 7), 9: (9, -7), 12: (-9, 9)}


def fit_line(draw, text, fnt, width):
    """Truncate `text` word by word with an ellipsis so it fits `width` px."""
    if draw.textlength(text, font=fnt) <= width:
        return text
    words = text.split()
    out = ""
    for w in words:
        trial = (out + " " + w).strip() + " …"
        if draw.textlength(trial, font=fnt) <= width:
            out = (out + " " + w).strip()
        else:
            break
    return (out + " …") if out else "…"


# ---------------------------------------------------------------- drawing
def hline(draw, x0, x1, y, fill=RULE, width=1):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def draw_masthead(draw):
    draw.text((W // 2, 8), "THE SUNDAY GLOBE", font=font(SERIFB, 58),
              fill=INK, anchor="ma")
    draw.text((W // 2, 76), "SUNDAY 6 DECEMBER 2026  •  THE WORLD IN ONE PAGE  •  44 STORIES  •  10 SECTIONS",
              font=font(SANSB, 13), fill=INK, anchor="ma")
    hline(draw, 24, W - 24, 100, width=3)
    hline(draw, 24, W - 24, 104, width=1)
    draw.text((24, 110), "Vol. II — No. 340", font=font(SANS, 11), fill=GREY)
    draw.text((W - 24, 110), "PRICE: ONE DAY'S NEWS", font=font(SANSB, 11),
              fill=GREY, anchor="ra")


def draw_lead(draw):
    y = 132
    draw.text((24, y), "LEAD  •  THE GULF", font=font(MONOB, 11), fill=RED)
    y += 18
    y = draw_wrapped(draw, 24, y, LEAD[0], font(SERIFB, 40), W - 48)
    y += 2
    y = draw_wrapped(draw, 24, y, LEAD[1], font(SERIFB, 17), W - 48)
    y += 4
    y = draw_wrapped(draw, 24, y, LEAD[2], font(SANS, 12), W - 48, leading=15)
    draw.text((24, y + 2), "6 DEC  •  REUTERS / AP  •  STRAIT OF HORMUZ",
              font=font(MONO, 9), fill=GREY)
    return y + 20


def draw_timeline(draw, y):
    band = 58
    draw.rectangle([24, y, W - 24, y + band], fill=LIGHT, outline=RULE)
    draw.text((34, y + 4), "THE DAY, HOUR BY HOUR",
              font=font(SANSB, 11), fill=BLUE)
    draw.text((W - 34, y + 4), "ALL TIMES GMT, 6 DEC UNLESS NOTED",
              font=font(MONO, 9), fill=GREY, anchor="ra")
    seg = (W - 68) / len(TIMELINE)
    for i, (t, txt) in enumerate(TIMELINE):
        x = 34 + i * seg
        draw.text((x, y + 22), t, font=font(MONOB, 11), fill=RED)
        ly = y + 35
        for ln in wrap(draw, txt, font(SANS, 9), seg - 12)[:2]:
            draw.text((x, ly), ln, font=font(SANS, 9), fill=INK)
            ly += 11
    return y + band + 4


def draw_map(draw, y, height=118):
    x0, x1 = 24, W - 24
    draw.rectangle([x0, y, x1, y + height], outline=RULE, width=1)
    draw.text((x0 + 8, y + 4), "WHERE IT HAPPENED", font=font(SANSB, 11), fill=BLUE)
    mx0, my0 = x0 + 8, y + 22
    mw, mh = 620, height - 30
    # graticule
    for gx in range(0, 101, 20):
        draw.line([(mx0 + gx * mw / 100, my0), (mx0 + gx * mw / 100, my0 + mh)],
                  fill=FAINT, width=1)
    for gy in range(0, 51, 10):
        draw.line([(mx0, my0 + gy * mh / 50), (mx0 + mw, my0 + gy * mh / 50)],
                  fill=FAINT, width=1)
    # continents
    for poly in CONTINENTS:
        pts = [(mx0 + px * mw / 100, my0 + py * mh / 50) for px, py in poly]
        draw.polygon(pts, fill=(198, 190, 168), outline=GREY)
    # pins
    for num, lon, lat, label in PINS:
        px = mx0 + (lon + 180) / 360 * mw
        py = my0 + (90 - lat) / 150 * mh
        dx, dy = PIN_DXDY.get(num, (0, 0))
        px, py = px + dx, py + dy
        r = 8
        draw.ellipse([px - r, py - r, px + r, py + r], fill=RED, outline=(255, 255, 255))
        draw.text((px, py - 1), str(num), font=font(SANSB, 9), fill=(255, 255, 255),
                  anchor="mm")
    # legend on the right of the map
    lx = mx0 + mw + 14
    ly = my0 - 2
    draw.text((lx, ly), "1 Hormuz  2 Texas  3 London", font=font(SANS, 10), fill=INK)
    ly += 15
    draw.text((lx, ly), "4 Dublin  5 Balochistan  6 Fujian", font=font(SANS, 10), fill=INK)
    ly += 15
    draw.text((lx, ly), "7 Delhi  8 Banjul  9 Accra", font=font(SANS, 10), fill=INK)
    ly += 15
    draw.text((lx, ly), "10 Sydney  11 Santiago  12 Doha", font=font(SANS, 10), fill=INK)
    ly += 20
    draw.text((lx, ly), "Red pins mark the", font=font(SANS, 10), fill=GREY)
    ly += 13
    draw.text((lx, ly), "day's datelines.", font=font(SANS, 10), fill=GREY)
    return y + height + 8


def draw_numbers(draw, y):
    draw.rectangle([24, y, W - 24, y + 56], fill=INK)
    draw.text((34, y + 6), "BY THE NUMBERS", font=font(SANSB, 11), fill=(255, 214, 90))
    seg = (W - 68) / len(NUMBERS)
    for i, (num, label) in enumerate(NUMBERS):
        x = 34 + i * seg
        draw.text((x, y + 22), num, font=font(SANSB, 13), fill=(255, 255, 255))
        lines = wrap(draw, label, font(SANS, 8), seg - 10)
        if lines:
            draw.text((x, y + 36), lines[0], font=font(SANS, 8), fill=(210, 205, 190))
        if len(lines) > 1:
            draw.text((x, y + 45), lines[1], font=font(SANS, 8), fill=(210, 205, 190))
    return y + 60


# Panel versions (override the full-width drafts above) and page assembly.
def draw_lead(draw, x, y, w):
    draw.text((x, y), "LEAD  •  THE GULF", font=font(MONOB, 11), fill=RED)
    y += 17
    y = draw_wrapped(draw, x, y, LEAD[0], font(SERIFB, 30), w)
    y += 3
    y = draw_wrapped(draw, x, y, LEAD[1], font(SERIFB, 15), w)
    y += 4
    y = draw_wrapped(draw, x, y, LEAD[2], font(SANS, 11), w, leading=14)
    draw.text((x, y + 3), "6 DEC  •  REUTERS / AP  •  STRAIT OF HORMUZ",
              font=font(MONO, 9), fill=GREY)
    return y + 16


def draw_map(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], outline=RULE, width=1)
    draw.text((x + 8, y + 5), "WHERE IT HAPPENED", font=font(SANSB, 11), fill=BLUE)
    mx0, my0 = x + 6, y + 22
    mw, mh = w - 12, h - 54
    for gx in range(0, 101, 20):
        draw.line([(mx0 + gx * mw / 100, my0), (mx0 + gx * mw / 100, my0 + mh)],
                  fill=FAINT, width=1)
    for gy in range(0, 51, 10):
        draw.line([(mx0, my0 + gy * mh / 50), (mx0 + mw, my0 + gy * mh / 50)],
                  fill=FAINT, width=1)
    for poly in CONTINENTS:
        pts = [(mx0 + px * mw / 100, my0 + py * mh / 50) for px, py in poly]
        draw.polygon(pts, fill=(198, 190, 168), outline=GREY)
    for num, lon, lat, label in PINS:
        px = mx0 + (lon + 180) / 360 * mw
        py = my0 + (90 - lat) / 150 * mh
        dx, dy = PIN_DXDY.get(num, (0, 0))
        px, py = px + dx, py + dy
        r = 8
        draw.ellipse([px - r, py - r, px + r, py + r], fill=RED,
                     outline=(255, 255, 255))
        draw.text((px, py - 1), str(num), font=font(SANSB, 9),
                  fill=(255, 255, 255), anchor="mm")
    draw.text((x + 8, y + h - 26),
              "1 Hormuz  2 Texas  3 London  4 Dublin  5 Balochistan  6 Fujian",
              font=font(SANS, 8), fill=INK)
    draw.text((x + 8, y + h - 14),
              "7 Delhi  8 Banjul  9 Accra  10 Sydney  11 Santiago  12 Doha",
              font=font(SANS, 8), fill=INK)
    return y + h


def region_height(draw, region, width):
    total = 21  # header + rule + gap
    for (reg, head, summ, day, src) in STORIES:
        if reg != region:
            continue
        total += len(wrap(draw, head, font(SERIFB, 11), width)) * 12
        total += 11 + 3  # one fitted summary line + gap
    return total


def draw_region(draw, x, y, region, width):
    draw.text((x, y), region, font=font(SANSB, 11), fill=BLUE)
    y += 15
    hline(draw, x, x + width, y, width=1)
    y += 6
    for (reg, head, summ, day, src) in STORIES:
        if reg != region:
            continue
        y = draw_wrapped(draw, x, y, head, font(SERIFB, 11), width, leading=12)
        tag = day.upper() + " • " + src
        tag_w = draw.textlength("  " + tag, font=font(SANSB, 9))
        body = fit_line(draw, summ, font(SANS, 9), width - tag_w)
        draw.text((x, y), body, font=font(SANS, 9), fill=INK)
        draw.text((x + draw.textlength(body + "  ", font=font(SANS, 9)), y),
                  tag, font=font(SANSB, 9), fill=GREY)
        y += 11 + 3
    return y


def build(out_path):
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    draw_masthead(draw)
    draw_lead(draw, 24, 130, 636)
    draw_map(draw, 676, 130, 324, 150)
    y = draw_timeline(draw, 288)
    y = draw_numbers(draw, y)
    col_top = y + 4
    avail = 998 - col_top
    col_w = (W - 48 - 3 * 12) // 4
    xs = [24 + i * (col_w + 12) for i in range(4)]
    heights = []
    for col in COLUMNS:
        need = sum(region_height(draw, r, col_w) + 8 for r in col)
        heights.append(need)
    print("column heights (avail %d): %s" % (avail, heights))
    for xs_i, col in zip(xs, COLUMNS):
        yy = col_top
        for region in col:
            yy = draw_region(draw, xs_i, yy, region, col_w)
            yy += 6
    hline(draw, 24, W - 24, 1006, width=1)
    draw.text((24, 1010),
              "ALL STORIES FIRST REPORTED 5–6 DECEMBER 2026  •  SOURCES: REUTERS, AP, BBC, "
              "THE GUARDIAN, AL JAZEERA, UNESCO, BLS  •  THE SUNDAY GLOBE",
              font=font(SANS, 8), fill=GREY)
    img.save(out_path, "PNG", optimize=True)
    return out_path


if __name__ == "__main__":
    import sys
    target = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    build(target)
    print("rendered %s: %d stories (lead + %d), %d regions"
          % (target, len(STORIES) + 1, len(STORIES), len(REGION_ORDER)))
