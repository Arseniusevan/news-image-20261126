"""Draw the 26 November 2026 world-news front page (1024x1024 PNG).

Deterministic: fixed story data, fixed fonts, no randomness, no network,
no timestamps. Run: python3 generate_image.py  ->  entry.png
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (253, 248, 238)
INK = (20, 20, 20)
RED = (178, 34, 34)
GREY = (90, 86, 78)
RULE = (20, 20, 20)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

LEAD = {
    "tag": "LEAD STORY  ·  TRADE",
    "headline": "US proposes new tariffs on 14 trading partners",
    "summary": "Washington's trade chief proposes duties of 15% to 35% on goods from "
               "China, the EU, Japan, India and ten more economies, citing excess "
               "factory capacity. China faces 20%; a public hearing is set for January.",
}

# (tag, headline, summary) — 24 stories, 8 per column.
COLUMNS = [
    ("POLITICS & POWER", [
        ("USA · NATO", "Trump and NATO chief Rutte warn Russia not to widen the war",
         "After Mar-a-Lago talks, Trump and Rutte urge Moscow not to "
         "widen the Ukraine war."),
        ("EUROPE", "EU leaders split over long-term budget and Ukraine loan",
         "Leaders meet in Brussels divided over the bloc's next budget and how "
         "to keep funding Ukraine."),
        ("SPAIN", "Snap election looms with far right in reach of government",
         "Spain votes Sunday in a snap poll that could bring a PP-Vox "
         "government and end its progressive era."),
        ("ISRAEL", "Judges suggest dropping bribery charge in Netanyahu trial",
         "Judges in the PM's corruption trial urge prosecutors to drop "
         "Case 4000, the only bribery charge."),
        ("BRITAIN", "UK writes to 100,000 veterans in the Strategic Reserve",
         "The government contacts ex-service personnel to update details "
         "and learn their civilian skills."),
        ("USA", "Judge blocks birthright citizenship order; aid freeze allowed",
         "A judge blocks Trump's birthright citizenship order; an appeals "
         "court lets him freeze foreign aid."),
        ("MALAYSIA", "Malaysia sues Google for $146 million over harmful content",
         "Kuala Lumpur takes the tech giant to court, saying it failed to act "
         "on content the government calls harmful."),
        ("COLOMBIA", "Market siege ends as troops free 20 hostages after 17 hours",
         "Gunmen who seized a market are overcome in an armed-forces operation; "
         "the hostages are freed."),
    ]),
    ("CONFLICT & SECURITY", [
        ("UKRAINE", "Russian missiles hit a Kyiv shopping centre; seven wounded",
         "Strikes come amid claims of 113 drones overnight and damage "
         "to grain ships near Odesa."),
        ("NORTH KOREA", "Kim Jong Un calls for more tactical nuclear weapons",
         "The North Korean leader tours nuclear sites and urges a broader, "
         "more varied arsenal with wider deployment."),
        ("PACIFIC", "Solomon Islands names Australia its main security partner",
         "A treaty signed in Canberra also rules out foreign military bases "
         "in the island nation."),
        ("GULF", "Iran claims tankers hit by mines near the Strait of Hormuz",
         "The Guards say a supertanker carrying 2m barrels was struck; "
         "the claims are unconfirmed."),
        ("GAZA", "Israeli strikes in Gaza kill nine on a third night of attacks",
         "Strikes in Deir al-Balah kill a Hamas-appointed deputy education "
         "minister, despite a year-old ceasefire."),
        ("SAUDI ARABIA", "Houthi missiles bound for Riyadh are intercepted",
         "A Saudi-led coalition says it downed two missiles bound for "
         "Riyadh and drones nearby."),
        ("GERMANY", "Two arrested over alleged plot to attack synagogues",
         "Police in Cologne and Heidelberg detain two Iraqi suspects over a "
         "plot dating to late March."),
        ("CYBER", "FinCEN hit by breach; Switzerland reports AI-agent attacks",
         "The Treasury's crime unit disconnects systems after a breach; "
         "Switzerland confirms the first AI-agent attacks."),
    ]),
    ("MONEY, DISASTER & SPORT", [
        ("SOUTH KOREA", "Bank of Korea raises its key rate to 3.25%",
         "The central bank resumes tightening as the chip boom lifts growth "
         "and inflation stays above target."),
        ("USA", "US inflation 3.3% as growth is revised up to 4.3%",
         "Core PCE quickens and Q3 GDP beats forecasts; markets price a "
         "near-certain Fed hike in December."),
        ("MARKETS", "Asian stocks rebound as investors return to the AI trade",
         "Taiwan's Taiex jumps 2.5% a day after the Nasdaq 100 briefly "
         "entered bear territory; Wall Street is shut."),
        ("AUSTRALIA", "Business investment jumps 12.2%, the most since 2011",
         "Equipment spending hits a record on data centres, lifting firms' "
         "2026-27 plans to A$223.7 billion."),
        ("EGYPT", "Cairo fuel tanker blast kills 31 and chars 27 vehicles",
         "A tanker overturns and explodes on the capital's Ring Road; the "
         "driver is arrested for speeding at 110 km/h."),
        ("INDONESIA", "Flooded illegal gold mine kills at least 13 in Bogor",
         "Heavy rain floods a mine about 100 metres underground; more miners "
         "remain missing."),
        ("THAILAND", "Blast and fire at Bangkok refinery injure nine",
         "An explosion at the Bangchak oil refinery leaves several people in "
         "critical condition."),
        ("SPORT", "Bears stun Lions 39-35 in a Thanksgiving thriller",
         "Caleb Williams finds Rome Odunze for the winner with 3 seconds "
         "left; Chicago takes sole NFC North lead."),
    ]),
]


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w, max_lines):
    """Wrap text to at most max_lines lines of at most max_w pixels."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
        if len(lines) == max_lines:
            break
    if len(lines) < max_lines and cur:
        lines.append(cur)
    # If text was cut off, mark the last line.
    if len(lines) == max_lines and cur and lines[-1] != cur:
        last = lines[-1]
        while last and draw.textlength(last + " ...", font=fnt) > max_w:
            last = last.rsplit(" ", 1)[0] if " " in last else ""
        lines[-1] = (last + " ...").strip()
    return lines


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 30  # side margin

    # --- Masthead ---
    f_mast = font(SERIF_B, 44)
    title = "THE WORLD IN ONE PAGE"
    d.text(((W - d.textlength(title, font=f_mast)) / 2, 22), title,
           font=f_mast, fill=INK)
    f_date = font(SANS_B, 21)
    date = "THURSDAY, 26 NOVEMBER 2026"
    d.text(((W - d.textlength(date, font=f_date)) / 2, 76), date,
           font=f_date, fill=RED)
    f_sub = font(SERIF, 15)
    sub = "One day's world news, summed up in a single image"
    d.text(((W - d.textlength(sub, font=f_sub)) / 2, 106), sub,
           font=f_sub, fill=GREY)
    d.line([(mx, 132), (W - mx, 132)], fill=RULE, width=3)
    d.line([(mx, 137), (W - mx, 137)], fill=RED, width=1)

    # --- Lead story ---
    y = 150
    f_kick = font(SANS_B, 12)
    d.text((mx, y), LEAD["tag"], font=f_kick, fill=RED)
    y += 18
    f_lead_h = font(SERIF_B, 27)
    for line in wrap(d, LEAD["headline"], f_lead_h, W - 2 * mx, 2):
        d.text((mx, y), line, font=f_lead_h, fill=INK)
        y += 33
    f_lead_s = font(SANS, 14)
    for line in wrap(d, LEAD["summary"], f_lead_s, W - 2 * mx, 2):
        d.text((mx, y), line, font=f_lead_s, fill=(50, 48, 44))
        y += 19
    d.line([(mx, y + 8), (W - mx, y + 8)], fill=RULE, width=2)

    # --- Three columns ---
    col_w = (W - 2 * mx - 2 * 22) / 3
    col_x = [mx, mx + col_w + 22, mx + 2 * (col_w + 22)]
    top = y + 22
    f_col = font(SANS_B, 14)
    f_tag = font(SANS_B, 10)
    f_head = font(SANS_B, 14)
    f_sum = font(SANS, 11)
    slot = 80
    for ci, (chead, stories) in enumerate(COLUMNS):
        x = col_x[ci]
        d.text((x, top), chead, font=f_col, fill=RED)
        d.line([(x, top + 20), (x + col_w, top + 20)], fill=RED, width=2)
        sy = top + 30
        for tag, headline, summary in stories:
            d.text((x, sy), tag, font=f_tag, fill=RED)
            hy = sy + 13
            for line in wrap(d, headline, f_head, col_w, 2):
                d.text((x, hy), line, font=f_head, fill=INK)
                hy += 17
            for line in wrap(d, summary, f_sum, col_w, 2):
                d.text((x, hy), line, font=f_sum, fill=(60, 57, 52))
                hy += 14
            sy += slot
    foot_y = top + 30 + 8 * slot + 4
    d.line([(mx, foot_y), (W - mx, foot_y)], fill=RULE, width=1)
    f_foot = font(SANS, 11)
    foot = ("25 stories from Thursday 26 November 2026  ·  Sources: Reuters, AP, "
            "Euronews, Al Jazeera and others")
    d.text(((W - d.textlength(foot, font=f_foot)) / 2, foot_y + 6), foot,
           font=f_foot, fill=GREY)

    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
