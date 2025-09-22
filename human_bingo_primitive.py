import numpy as np
import time
import hashlib as _hashlib
_md5 = _hashlib.md5
def _md5_no_usedforsecurity(*args, **kwargs):
    kwargs.pop('usedforsecurity', None)
    return _md5(*args, **kwargs)
_hashlib.md5 = _md5_no_usedforsecurity

from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Table as InnerTable, TableStyle as InnerTableStyle
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, KeepTogether, PageBreak
from reportlab.lib.units import mm
from reportlab.platypus import PageBreak


def main():
    low = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26]
    med = [27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59]
    hig = [60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77]
    no_of_cards = "-1"
    while (not no_of_cards.isdigit()) or int(no_of_cards)<0:
        no_of_cards = input("How many cards do you want? (4 will be printed per page): ")
    no_of_cards = int(no_of_cards)
    cards = []
    for i in range(0, no_of_cards):
        cards.append(randomise_card(low, med, hig))
    styling(cards)

def randomise_card(low, med, hig):
    array = [
        ["high", "low", "med", "low", "high"],
        ["low", "med", "med", "med", "low"],
        ["med", "med", "high", "med", "med"],
        ["low", "med", "med", "med", "low"],
        ["high", "low", "med", "low", "high"]
    ]
    l = low + med + hig
    # low = [0, 1] [0, 3] [1, 0] [1, 4] [3, 0] [3, 4] [4, 1] [4, 3]
    # medium =
    chosen = [-1]
    lowr = [0, len(low)-1]        # 0, 5 (5)
    medr = [len(low), len(low) + len(med)-1] # 6, 10 (4 numbers)
    higr = [medr[1]+1, medr[1]+1 + len(hig)-1] # 11, 15 (4 numbers)
    # print(lowr, medr, higr)
    for i in range(0, 5):
        for j in range(0, 5):
            no = -1
            if array[i][j] == "low":
                inter = lowr
            elif array[i][j] == "med":
                inter = medr
            else:
                inter = higr
            # print(chosen)
            while no in chosen:
                no = np.random.randint(inter[0], inter[1] + 1)
                # print(no)
            chosen.append(no)
            array[i][j] = l[no]
    return array

def make_single_card_table(card, col_w=90, info_h=24, name_h=25, cell_h=80):
    styles = getSampleStyleSheet()
    prompt_style = ParagraphStyle('PromptStyle', parent=styles['Normal'],
                                  fontSize=6.5, leading=7, textColor=colors.black,
                                  alignment=0)
    name_style   = ParagraphStyle('NameStyle',   parent=styles['Normal'],
                                  fontSize=5, textColor=colors.black, alignment = 0)

    # build body 
    body = []
    for row in card:
        row_cells = []
        for num in row:
            prompt = Paragraph(prompts.get(num, f'#{num}'), prompt_style)
            name   = Paragraph("___________________", name_style)
            inner = Table(
                [[prompt], [name]],
                colWidths=[col_w],
                rowHeights=[cell_h*0.75, cell_h*0.25]
            )

            inner.setStyle(TableStyle([
                # center horizontally & vertically in top cell
                ('ALIGN', (0,0), (0,0), 'LEFT'),
                ('VALIGN', (0,0), (0,0), 'TOP'),

                # NAME left align & bottom align in bottom cell
                ('ALIGN', (0,1), (0,1), 'LEFT'),
                ('VALIGN', (0,1), (0,1), 'BOTTOM'),

                # alter name position
                ('LEFTPADDING', (0,1), (0,1), -4),
                ('BOTTOMPADDING', (0,1), (0,1), -5),
                ('LEFTPADDING', (0,0), (0,0), -3),
                ('RIGHTPADDING', (0,0), (0,0), 6),
                ('TOPPADDING', (0,0), (0,0), 10),
            ]))
            row_cells.append(inner)
        body.append(row_cells)

    info_text = "Have a conversation with a UNIQUE person for each prompt throughout the event. Learn their face, write their name and your answer to the prompt on the line. \nFill the card and submit it with your booth passport at the collection booth when both are completed."
    info_text = Paragraph(info_text, ParagraphStyle('InfoStyle', parent=styles['Normal'],
                                  fontSize=7, leading=7, textColor=colors.black,
                                  alignment=0))
    info_row  = [[info_text, "", "", "", ""]]
    name_text = """Name: _____________________  Matric: _____________________  Signature:           
    <br/> <b>FIND SOMEONE WHO...</b>"""
    name_text = Paragraph(name_text, ParagraphStyle('NameTStyle', parent=styles['Normal'],
                                  fontSize=7, leading=9, textColor=colors.black,
                                  alignment=0))
    name_row  = [[name_text, "", "", "", ""]]

    table_data = info_row + name_row + body
    t = Table(table_data,
              colWidths=[col_w]*5,
              rowHeights=[info_h, name_h] + [cell_h]*5)

    t.setStyle(TableStyle([ # 0,2 -1,2 
        ('SPAN',(0,0),(-1,0)),  # info row
        ('SPAN',(0,1),(-1,1)),  # Name row
        ('ALIGN',(0,0),(-1,0),'LEFT'),
        ('VALIGN',(0,0),(-1,0),'MIDDLE'),
        ('FONTSIZE',(0,0),(-1,0),6),
        ('ALIGN',(0,1),(-1,1),'LEFT'),
        ('VALIGN',(0,1),(-1,1),'BOTTOM'),
        ('FONTSIZE',(0,1),(-1,1),7),
        ('GRID',(0,0),(-1,-1),0.2,colors.black),
        ('BOX', (0,0), (-1,-1), 0.5, colors.black),  # outline
    ]))
    return t

def styling(cards):
    doc = SimpleDocTemplate(
        "bingo_cards_4up.pdf",
        pagesize=letter,
        leftMargin=0*mm, rightMargin=0*mm,
        topMargin=0*mm, bottomMargin=0*mm
    )

    # build pdf
    page_w, page_h = letter
    margin =3*mm
    gutter = 2*mm

    avail_w = page_w - 2*margin-gutter
    avail_h = page_h - 2*margin-gutter
    cell_w  = avail_w / 2.03
    cell_h  = avail_h / 2

    col_w    = cell_w /5.0
    header_h = cell_h * 0.03
    name_h   = cell_h * 0.07
    info_h   = cell_h * 0.1
    body_h   = (cell_h - header_h - name_h - info_h)/ 5.0

    card_tables = [
        make_single_card_table(c, col_w=col_w,
                               info_h=info_h,
                               name_h=name_h,
                               cell_h=body_h)
        for c in cards
    ]

    story = []
    for i in range(0, len(card_tables), 4):
        quartet = card_tables[i:i+4]
        while len(quartet) < 4:
            empty = Table([[""]], colWidths=[cell_w], rowHeights=[cell_h])
            empty.setStyle(TableStyle([
                ('LEFTPADDING',(0,0),(-1,-1),0),
                ('RIGHTPADDING',(0,0),(-1,-1),0),
                ('TOPPADDING',(0,0),(-1,-1),0),
                ('BOTTOMPADDING',(0,0),(-1,-1),0),
                ('GRID',(0,0),(-1,-1),0, colors.white),
            ])) # shouldnt happen just in case
            quartet.append(empty)
        outer = Table([[quartet[0],"", quartet[1]],
                       [quartet[2], "", quartet[3]]],
                      colWidths=[cell_w, gutter, cell_w],
                      rowHeights=[cell_h, cell_h])
        outer.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('ALIGN',(0,0),(-1,-1),'LEFT')])) # align to top and left
        story.append(outer)
        if i + 4 < len(card_tables):
            story.append(PageBreak())

    doc.build(story)

prompts = {
    1: "Likes kpop/ kdramas (which?)",
    2: "Has a movie they rewatch a lot (have you seen it ?)",
    3: "Goes to the gym (will you join them?)",
    4: "Has the same number of siblings (is the dynamic the same?)",
    5: "You don't have any mutuals with (double check on ig for mutuals?)",
    6: "Is an international student (not exchange) (how are they finding Singapore?)",
    7: "Has a go to karoake song (what is it, will you sing it too?)",
    8: "Is the same height as you  (play 1 full game with them ?)",
    9: "You think is most likely to end up on TV (why?)",
    10: "Has been to JB/drinking more often than lectures (cannot put yourself?)",
    11: "Has gotten lost abroad (where?)",
    12: "Is left handed (challenge them to a throwing game, both using non-dominant hands?)",
    13: "Has the same interior design style as you  (what is it ?)",
    14: "Can lift a lot (how much?)",
    15: "Is in the same block as you (do they like it?)",
    16: "Lives in punggol (no wonder they are in hall lol?)",
    17: "Likes thrifting (what is their style?)",
    18: "Is in the same ntu school (NBS, CCDS etc) (why did they choose it?)",
    19: "Has a birthday in the same month  (are your zodiac signs accurate?)",
    20: "Knows a food stall on campus worth trying  (which?)",
    21: "Has a hobby you’ve never tried  (what?)",
    22: "The same age as you (did you grow up similarly?)",
    23: "Has the same favourite childhood series (which?)",
    24: "Is a collector of something (what?)",
    25: "Has the same favourite show (what?)",
    26: "Has a pet (what animal and personality?)",
    27: "Looks like they regret coming (why?)",
    28: "Is an exchange student (likes and dislikes on NTU, do you agree?)",
    29: "You think would look good (or decent) bald (why?)",
    30: "Knows a secret NTU shortcut (what?)",
    31: "Has a surprising hidden talent (what is it, make them show it?)",
    32: "Has been to a country you've never visited (which?)",
    33: "Knows a hall ghost story (what?)",
    34: "Is taking a module outside their major (why?)",
    35: "Likes doing the same things on the weekend as you (what?)",
    36: "Has made a youtube video (what about?)",
    37: "Likes the same movie genre as you (what?)",
    38: "Goes for workout classes (will you join them?)",
    39: "You like the vibes/ style of  (add each other on tele/ ig ?)",
    40: "Has/had a niche pet (what?)",
    41: "Almost went to another university (which one, why NTU?)",
    42: "Has gone on a spontaneous trip (why and where?)",
    43: "Had a major crashout (bonus if it was in NTU) (how did they cope?)",
    44: "Has the same favourite snack (what is it ?)",
    45: "You think has similar vibes to you (were you right, if yes take a pic?)",
    46: "Believes in a conspiracy theory (can they convince you?)",
    47: "You think looks like they travel a lot (where have they been?)",
    48: "You think can do a backflip (DONT ASK THEM TO PROVE IT?)",
    49: "Has a different intended career than their childhood dream job (why?)",
    50: "You think could pull off a bright hair colour (which?)",
    51: "You think resembles a celebrity (who?)",
    52: "Won at a casino (how much?)",
    53: "Did not go for hall orientation BUT if you did not go, find someone who did (",
    54: "Has been in hall 9 IHRG  (for what?)",
    55: "Lives in/near yishun (have they been in a scary situation?)",
    56: "Came solo/ in a duo to this welcome back event  (what do you have in common?)",
    57: "Has joined a CCA you’ve never heard of  (what?)",
    58: "Has tried a sport you’ve never played (what?)",
    59: "Has decorated their hall room with a theme  (what theme?)",
    60: "You've seen around but haven't spoken to (where?)",
    61: "You think is most likely to get a high paying job (connect on linkedin?)",
    62: "You think is most likely to go to jail (why, can they convince you otherwise?)",
    63: "Doesnt have tiktok (why dont they?)",
    64: "You think you can convince that you are the organiser(s) of this event (good luck?)",
    65: "You think can guess your MBTI from 1 conversation (let them guess?)",
    66: "You think you can guess their MBTI/sign from 1 conversation (were you right?)",
    67: "You think would win in a reality show (which and why?)",
    68: "You think you can convince that you are from another country (did you?)",
    69: "You think looks like they can cook (why?)",
    70: "Is taking the same module as you (what is it?)",
    71: "Is on the same floor and block as you (no roommates) (do you have a similar routine?)",
    72: "Can recommend a hidden study spot  (where?)",
    73: "Has a name you might want to name your future children (did they change your mind?)",
    74: "Has cooked a full meal in the hall pantry  (what?)",
    75: "Has met a celebrity (who?)",
    76: "Has a dream job unrelated to their major (what?)",
    77: "Shares your MBTI (are you two similar?)",
    


}

if __name__ == '__main__':
    main()
