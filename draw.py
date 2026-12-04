import argparse
from PIL import Image, ImageDraw, ImageFont

# --- CONSTANTS ---
IMAGE_SIZE = 1024
FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_REGULAR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

COLOR_PAPER = "#f7f2e7"
COLOR_INK = "#141414"
COLOR_RED = "#b91c1c"
COLOR_BLUE = "#1d4ed8"
COLOR_MUTED = "#5b5648"

# --- STORIES DATABASE ---
STORIES = {
    1: ("KYIV MALL HIT", "Russian strike kills 4 at Kyiv's Oasis shopping mall in Obolon district; third straight day of daytime strikes on the capital."),
    2: ("NVIDIA GRILLED", "CEO Jensen Huang faces the US Senate over AI chips smuggled to China; pressed on alleged spy affair."),
    3: ("BITCOIN TUMBLES", "Bitcoin falls nearly 14% as an AI encryption warning rattles markets."),
    4: ("KIM GOES HOME", "Kim Jong Un returns home on Friday after his first state visit to China, meeting Xi Jinping in Beijing."),
    5: ("INDIA VOTES", "Parliament passes women's-reservation and delimitation bills."),
    6: ("UAE QUITS SUDAN QUAD", "The UAE leaves the international group working on the Sudan conflict."),
    7: ("UN APPEAL", "The UN seeks $2.8 billion to fight hunger in the Horn of Africa."),
    8: ("TURKEY QUAKE", "Magnitude 5.5 earthquake strikes Çorum province, Turkey."),
    9: ("CHESS DRAW", "Gukesh draws game 7 vs Sindarov at the World Chess Championship in Geneva."),
    10: ("EL NINO RECORD", "The strongest El Nino ever recorded is set to peak in December-January, the UN says."),
    11: ("NOBEL SHAKE-UP", "Norway's ruling party ousts the chair of the Nobel Peace Prize committee."),
    12: ("EPSTEIN FILES", "The US Senate passes a second Epstein files bill; it goes to President Trump.")
}


# --- HELPER FUNCTIONS ---
def wrap_text(text, font, max_width, draw):
    words = text.split()
    lines = []
    current_line = []
    for word in words:
        test_line = " ".join(current_line + [word])
        bbox = draw.textbbox((0, 0), test_line, font=font)
        w = bbox[2] - bbox[0]
        if w <= max_width:
            current_line.append(word)
        else:
            if current_line:
                lines.append(" ".join(current_line))
            current_line = [word]
    if current_line:
        lines.append(" ".join(current_line))
    return lines


def draw_footer_line(draw, text, y, max_w=IMAGE_SIZE-30, font_size=16):
    font = ImageFont.truetype(FONT_REGULAR, font_size)
    length = draw.textlength(text, font=font)
    display_text = text
    while length > max_w and len(display_text) > 3:
        display_text = display_text[:-4] + "..."
        length = draw.textlength(display_text, font=font)
    draw.text((15, y), display_text, fill=COLOR_PAPER, font=font)


# --- ICON DRAWING FUNCTIONS ---
def draw_icon(draw, icon_type, x, y, size=48):
    if icon_type == "skyline":
        # Buildings
        draw.rectangle([x, y + 16, x + 10, y + size], fill=COLOR_INK)
        draw.rectangle([x + 12, y + 6, x + 24, y + size], fill=COLOR_INK)
        draw.rectangle([x + 26, y + 20, x + 36, y + size], fill=COLOR_INK)
        draw.rectangle([x + 38, y + 10, x + size, y + size], fill=COLOR_INK)
        # Red smoke dot
        draw.ellipse([x + 14, y, x + 22, y + 8], fill=COLOR_RED)
    elif icon_type == "chip":
        draw.rectangle([x + 8, y + 8, x + size - 8, y + size - 8], outline=COLOR_INK, width=3)
        # Pins
        for p in [14, 24, 34]:
            draw.line([x + p, y, x + p, y + 8], fill=COLOR_INK, width=2)
            draw.line([x + p, y + size - 8, x + p, y + size], fill=COLOR_INK, width=2)
            draw.line([x, y + p, x + 8, y + p], fill=COLOR_INK, width=2)
            draw.line([x + size - 8, y + p, x + size, y + p], fill=COLOR_INK, width=2)
    elif icon_type == "coin":
        draw.ellipse([x + 4, y + 4, x + size - 4, y + size - 4], outline=COLOR_RED, width=3)
        font = ImageFont.truetype(FONT_BOLD, 26)
        draw.text((x + 15, y + 8), "B", fill=COLOR_RED, font=font)
    elif icon_type == "train":
        draw.rectangle([x + 4, y + 12, x + size - 4, y + size - 12], fill=COLOR_BLUE)
        draw.rectangle([x + 8, y + 16, x + 20, y + 26], fill=COLOR_PAPER)
        draw.rectangle([x + 28, y + 16, x + 40, y + 26], fill=COLOR_PAPER)
        draw.ellipse([x + 10, y + size - 12, x + 18, y + size - 4], fill=COLOR_INK)
        draw.ellipse([x + 30, y + size - 12, x + 38, y + size - 4], fill=COLOR_INK)
    elif icon_type == "dome":
        draw.arc([x + 12, y + 4, x + 36, y + 28], start=180, end=0, fill=COLOR_INK, width=3)
        draw.line([x + 24, y + 2, x + 24, y + 8], fill=COLOR_INK, width=2)
        draw.rectangle([x + 8, y + 28, x + 40, y + size - 4], fill=COLOR_INK)
    elif icon_type == "bars":
        draw.rectangle([x + 6, y + 12, x + size - 6, y + 22], fill=COLOR_BLUE)
        draw.rectangle([x + 6, y + 26, x + size - 6, y + 36], fill=COLOR_RED)
    elif icon_type == "globe":
        draw.ellipse([x + 4, y + 4, x + size - 4, y + size - 4], outline=COLOR_BLUE, width=2)
        draw.arc([x + 12, y + 4, x + 36, y + size - 4], start=270, end=90, fill=COLOR_BLUE, width=1)
        draw.arc([x + 12, y + 4, x + 36, y + size - 4], start=90, end=270, fill=COLOR_BLUE, width=1)
        draw.line([x + 4, y + 24, x + size - 4, y + 24], fill=COLOR_BLUE, width=1)
    elif icon_type == "quake":
        points = [(x + 24, y + 4), (x + 12, y + 20), (x + 32, y + 20), (x + 20, y + size - 4)]
        draw.line(points, fill=COLOR_RED, width=4)
    elif icon_type == "chess":
        box_size = (size - 8) / 8
        bx = x + 4
        by = y + 4
        for r in range(8):
            for c in range(8):
                if (r + c) % 2 == 1:
                    draw.rectangle([bx + c*box_size, by + r*box_size, bx + (c+1)*box_size, by + (r+1)*box_size], fill=COLOR_INK)
    elif icon_type == "sun_waves":
        draw.ellipse([x + 12, y + 6, x + 36, y + 30], fill=COLOR_RED)
        draw.arc([x + 6, y + 24, x + 42, y + 42], start=0, end=180, fill=COLOR_BLUE, width=3)
    elif icon_type == "medal":
        draw.ellipse([x + 12, y + 4, x + 36, y + 28], fill=COLOR_RED)
        draw.polygon([(x + 16, y + 26), (x + 32, y + 26), (x + 24, y + size - 4)], fill=COLOR_BLUE)
    elif icon_type == "document":
        draw.rectangle([x + 8, y + 4, x + size - 8, y + size - 4], outline=COLOR_INK, width=2)
        draw.line([x + 14, y + 14, x + size - 14, y + 14], fill=COLOR_INK, width=2)
        draw.line([x + 14, y + 22, x + size - 14, y + 22], fill=COLOR_INK, width=2)
        draw.line([x + 14, y + 30, x + size - 20, y + 30], fill=COLOR_INK, width=2)


ICONS_MAP = {
    1: "skyline", 2: "chip", 3: "coin", 4: "train", 5: "dome", 6: "bars",
    7: "globe", 8: "quake", 9: "chess", 10: "sun_waves", 11: "medal", 12: "document"
}


# --- VARIANT 1 ---
def generate_variant_1():
    img = Image.new("RGB", (IMAGE_SIZE, IMAGE_SIZE), COLOR_PAPER)
    draw = ImageDraw.Draw(img)

    # Masthead band
    draw.rectangle([0, 0, IMAGE_SIZE, 65], fill=COLOR_INK)
    font_mast = ImageFont.truetype(FONT_BOLD, 36)
    font_date = ImageFont.truetype(FONT_REGULAR, 20)
    draw.text((20, 14), "THE WORLD IN ONE PAGE", fill=COLOR_PAPER, font=font_mast)
    draw.text((IMAGE_SIZE - 280, 22), "FRIDAY 4 DECEMBER 2026", fill=COLOR_PAPER, font=font_date)

    # Lead panel (Story 1)
    y_lead = 85
    h_lead = 245
    draw.rectangle([20, y_lead, IMAGE_SIZE - 20, y_lead + h_lead], outline=COLOR_MUTED, width=1)
    
    # Text
    font_lead_title = ImageFont.truetype(FONT_BOLD, 32)
    font_lead_sub = ImageFont.truetype(FONT_REGULAR, 19)
    
    max_text_w = IMAGE_SIZE - 20 - 260 - 20 - 40
    title_lines = wrap_text(STORIES[1][0], font_lead_title, max_text_w, draw)
    sub_lines = wrap_text(STORIES[1][1], font_lead_sub, max_text_w, draw)

    ty = y_lead + 20
    for line in title_lines:
        draw.text((40, ty), line, fill=COLOR_RED, font=font_lead_title)
        ty += 38
    ty += 10
    for line in sub_lines:
        draw.text((40, ty), line, fill=COLOR_INK, font=font_lead_sub)
        ty += 24

    # Big skyline icon at right
    draw_icon(draw, "skyline", IMAGE_SIZE - 240, y_lead + 32, size=180)

    # 4x2 Grid for stories 2-9
    grid_y = y_lead + h_lead + 12
    cols = 4
    rows = 2
    cell_w = (IMAGE_SIZE - 40 - (cols - 1) * 12) // cols
    cell_h = 205

    font_grid_title = ImageFont.truetype(FONT_BOLD, 18)
    font_grid_sub = ImageFont.truetype(FONT_REGULAR, 15)

    for idx, s_id in enumerate(range(2, 10)):
        r = idx // cols
        c = idx % cols
        cx = 20 + c * (cell_w + 12)
        cy = grid_y + r * (cell_h + 12)

        draw.rectangle([cx, cy, cx + cell_w, cy + cell_h], outline=COLOR_MUTED, width=1)
        
        # Icon
        draw_icon(draw, ICONS_MAP[s_id], cx + 12, cy + 12, size=36)
        
        # Title
        t_lines = wrap_text(STORIES[s_id][0], font_grid_title, cell_w - 24, draw)[:1]
        draw.text((cx + 12, cy + 54), t_lines[0], fill=COLOR_INK, font=font_grid_title)
        
        # Rule
        draw.line([cx + 12, cy + 80, cx + cell_w - 12, cy + 80], fill=COLOR_MUTED, width=2)

        # Sub
        s_lines = wrap_text(STORIES[s_id][1], font_grid_sub, cell_w - 24, draw)[:3]
        sy = cy + 90
        for sl in s_lines:
            draw.text((cx + 12, sy), sl, fill=COLOR_INK, font=font_grid_sub)
            sy += 18

    # Footer ticker
    draw.rectangle([0, IMAGE_SIZE - 45, IMAGE_SIZE, IMAGE_SIZE], fill=COLOR_RED)
    ticker_text = "TICKER | 10. EL NINO RECORD: strongest ever, peaks Dec-Jan  //  11. NOBEL SHAKE-UP: chair ousted  //  12. EPSTEIN FILES: bill goes to Trump"
    draw_footer_line(draw, ticker_text, IMAGE_SIZE - 33, max_w=IMAGE_SIZE-30, font_size=16)

    return img


# --- VARIANT 2 ---
def generate_variant_2():
    img = Image.new("RGB", (IMAGE_SIZE, IMAGE_SIZE), COLOR_PAPER)
    draw = ImageDraw.Draw(img)

    # Red header band
    draw.rectangle([0, 0, IMAGE_SIZE, 75], fill=COLOR_RED)
    font_mast = ImageFont.truetype(FONT_BOLD, 36)
    font_date = ImageFont.truetype(FONT_REGULAR, 20)
    draw.text((20, 20), "THE WORLD IN ONE PAGE", fill=COLOR_PAPER, font=font_mast)
    draw.text((IMAGE_SIZE - 280, 28), "FRIDAY 4 DECEMBER 2026", fill=COLOR_PAPER, font=font_date)

    # Four large cards (Stories 1-4)
    card_y = 105
    card_h = 160
    card_gap = 10

    font_num = ImageFont.truetype(FONT_BOLD, 42)
    font_title = ImageFont.truetype(FONT_BOLD, 22)
    font_sub = ImageFont.truetype(FONT_REGULAR, 17)

    for i in range(1, 5):
        cy = card_y + (i - 1) * (card_h + card_gap)
        # Background card
        draw.rectangle([20, cy, IMAGE_SIZE - 20, cy + card_h], fill="#ffffff", outline=COLOR_MUTED, width=1)
        # Left red accent bar
        draw.rectangle([20, cy, 28, cy + card_h], fill=COLOR_RED)
        
        # Big red number
        draw.text((45, cy + 20), f"0{i}", fill=COLOR_RED, font=font_num)

        # Text X boundaries
        text_x = 135
        max_w = IMAGE_SIZE - 215 - text_x

        # Title & Sub
        draw.text((text_x, cy + 20), STORIES[i][0], fill=COLOR_INK, font=font_title)
        
        sub_lines = wrap_text(STORIES[i][1], font_sub, max_w, draw)[:2]
        sty = cy + 56
        for sl in sub_lines:
            draw.text((text_x, sty), sl, fill=COLOR_MUTED, font=font_sub)
            sty += 22

        # Icon at right
        draw_icon(draw, ICONS_MAP[i], IMAGE_SIZE - 150, cy + 56, size=48)

    # Bottom strip of stories 5-12
    strip_y = 790
    strip_h = 23
    font_strip_bold = ImageFont.truetype(FONT_BOLD, 16)
    font_strip_reg = ImageFont.truetype(FONT_REGULAR, 16)

    strip_subs = {
        5: "Parliament passes women's-reservation and delimitation bills.",
        6: "The UAE leaves the Sudan peace group.",
        7: "The UN seeks $2.8 billion to fight hunger in the Horn of Africa.",
        8: "Magnitude 5.5 earthquake strikes Çorum province, Turkey.",
        9: "Gukesh draws game 7 vs Sindarov in Geneva.",
        10: "Strongest El Nino ever recorded set to peak in Dec-Jan, UN says.",
        11: "Norway's ruling party ousts the Nobel Peace Prize chair.",
        12: "US Senate passes second Epstein files bill; goes to Trump.",
    }

    for i in range(5, 13):
        sy = strip_y + (i - 5) * strip_h
        num_str = f"{i:2d}"
        title = STORIES[i][0]
        sub = strip_subs[i]
        
        draw.text((30, sy), num_str, fill=COLOR_RED, font=font_strip_bold)
        draw.text((60, sy), f"{title}:", fill=COLOR_RED, font=font_strip_bold)
        
        prefix_len = draw.textlength(f"{num_str}  {title}: ", font=font_strip_bold)
        sub_x = 60 + draw.textlength(f"{title}: ", font=font_strip_bold)
        
        # Measure and truncate sub if needed
        full_sub_text = f"{num_str}  {title}: {sub}"
        while draw.textlength(full_sub_text, font=font_strip_reg) > IMAGE_SIZE - 30 and len(sub) > 3:
            sub = sub[:-4] + "..."
            full_sub_text = f"{num_str}  {title}: {sub}"
            
        draw.text((sub_x, sy), sub, fill=COLOR_INK, font=font_strip_reg)
    # Red footer band
    draw.rectangle([0, IMAGE_SIZE - 45, IMAGE_SIZE, IMAGE_SIZE], fill=COLOR_RED)
    footer_text = "THE WORLD IN ONE PAGE — FRIDAY 4 DECEMBER 2026"
    draw_footer_line(draw, footer_text, IMAGE_SIZE - 33, max_w=IMAGE_SIZE-30, font_size=18)

    return img


# --- VARIANT 3 ---
def generate_variant_3():
    img = Image.new("RGB", (IMAGE_SIZE, IMAGE_SIZE), COLOR_PAPER)
    draw = ImageDraw.Draw(img)

    rail_width = 320

    # Left rail (Story 1)
    draw.rectangle([0, 0, rail_width, IMAGE_SIZE], fill="#eeeae0", outline=COLOR_MUTED, width=1)
    
    font_rail_label = ImageFont.truetype(FONT_BOLD, 14)
    font_rail_title = ImageFont.truetype(FONT_BOLD, 26)
    font_rail_sub = ImageFont.truetype(FONT_REGULAR, 18)

    draw.text((20, 25), "LEAD STORY", fill=COLOR_RED, font=font_rail_label)
    
    rail_text_w = rail_width - 40
    title_lines = wrap_text(STORIES[1][0], font_rail_title, rail_text_w, draw)
    ry = 55
    for line in title_lines:
        draw.text((20, ry), line, fill=COLOR_INK, font=font_rail_title)
        ry += 32

    ry += 20
    draw_icon(draw, "skyline", 60, ry, size=200)
    ry += 220

    sub_lines = wrap_text(STORIES[1][1], font_rail_sub, rail_text_w, draw)
    for line in sub_lines:
        draw.text((20, ry), line, fill=COLOR_INK, font=font_rail_sub)
        ry += 24

    # Right area masthead
    draw.rectangle([rail_width, 0, IMAGE_SIZE, 65], fill=COLOR_INK)
    font_mast = ImageFont.truetype(FONT_BOLD, 30)
    font_date = ImageFont.truetype(FONT_REGULAR, 18)
    draw.text((rail_width + 20, 16), "THE WORLD IN ONE PAGE", fill=COLOR_PAPER, font=font_mast)
    draw.text((IMAGE_SIZE - 250, 22), "FRIDAY 4 DECEMBER 2026", fill=COLOR_PAPER, font=font_date)

    # 3x3 Grid for stories 2-10
    grid_x_start = rail_width + 15
    grid_y_start = 85
    avail_w = IMAGE_SIZE - grid_x_start - 15
    cols = 3
    rows = 3
    cell_w = (avail_w - (cols - 1) * 12) // cols
    cell_h = 285

    font_grid_title = ImageFont.truetype(FONT_BOLD, 16)
    font_grid_sub = ImageFont.truetype(FONT_REGULAR, 14)

    for idx, s_id in enumerate(range(2, 11)):
        r = idx // cols
        c = idx % cols
        cx = grid_x_start + c * (cell_w + 12)
        cy = grid_y_start + r * (cell_h + 12)

        draw.rectangle([cx, cy, cx + cell_w, cy + cell_h], outline=COLOR_MUTED, width=1)
        
        # Icon
        draw_icon(draw, ICONS_MAP[s_id], cx + 12, cy + 12, size=36)
        
        # Title
        t_lines = wrap_text(STORIES[s_id][0], font_grid_title, cell_w - 24, draw)[:2]
        ty = cy + 54
        for tl in t_lines:
            draw.text((cx + 12, ty), tl, fill=COLOR_INK, font=font_grid_title)
            ty += 20
        
        # Rule
        draw.line([cx + 12, cy + 98, cx + cell_w - 12, cy + 98], fill=COLOR_MUTED, width=2)

        # Sub
        s_lines = wrap_text(STORIES[s_id][1], font_grid_sub, cell_w - 24, draw)[:6]
        sy = cy + 108
        for sl in s_lines:
            draw.text((cx + 12, sy), sl, fill=COLOR_INK, font=font_grid_sub)
            sy += 18

    # Footer ticker
    draw.rectangle([0, IMAGE_SIZE - 45, IMAGE_SIZE, IMAGE_SIZE], fill=COLOR_RED)
    ticker_text = "TICKER | 11. NOBEL SHAKE-UP: chair ousted  //  12. EPSTEIN FILES: bill goes to Trump"
    draw_footer_line(draw, ticker_text, IMAGE_SIZE - 33, max_w=IMAGE_SIZE-30, font_size=16)

    return img


# --- MAIN CLI ---
def main():
    parser = argparse.ArgumentParser(description="Generate news image variants using Pillow.")
    parser.add_argument("--variant", type=int, choices=[1, 2, 3], required=True, help="Variant layout number (1, 2, or 3)")
    parser.add_argument("--out", type=str, required=True, help="Output file path for the PNG")
    args = parser.parse_args()

    if args.variant == 1:
        img = generate_variant_1()
    elif args.variant == 2:
        img = generate_variant_2()
    elif args.variant == 3:
        img = generate_variant_3()
    
    img.save(args.out)


if __name__ == "__main__":
    main()
