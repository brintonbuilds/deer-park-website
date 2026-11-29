#!/usr/bin/env python3
"""Generates the static pages for the Deer Park–Vineland Road redesign.
Run:  python3 build.py     (outputs index.html, updates.html, roads.html, ...)
All community content is taken from https://deerpark-vinelandroad.com/ — anything not on the
current site is marked on-page as a 'Design placeholder'."""
import html, os

OUT = os.path.dirname(os.path.abspath(__file__))
U = 'https://deerpark-vinelandroad.com/wp-content/uploads/'
A = 'https://tenthavenuemedia.com/deerparkbackup/wp-content/uploads/'
e = html.escape

# ───────────────────────── icons ─────────────────────────
ICONS = {
 'snow': '<path d="M12 2v20M4.9 7l14.2 10M19.1 7 4.9 17M9 3.5l3 2.5 3-2.5M9 20.5l3-2.5 3 2.5"/>',
 'road': '<path d="M5 3 2 21M19 3l3 18M12 3v3M12 10v4M12 18v3"/>',
 'dollar': '<path d="M12 2v20M17 6.5C16 5 14.3 4.5 12 4.5c-2.8 0-4.5 1.2-4.5 3.2 0 4.8 9.5 2.3 9.5 7.1 0 2-1.8 3.5-5 3.5-2.4 0-4.2-.7-5.3-2.3"/>',
 'card': '<rect x="2" y="5" width="20" height="14" rx="2"/><path d="M2 10h20"/>',
 'doc': '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M8 13h8M8 17h8"/>',
 'flame': '<path d="M12 22c4 0 7-2.8 7-7 0-3-1.8-5-3-6.5-.3 1.8-1.4 2.7-2.5 3C14 8 12.500 4.500 10 2c0 4-5 7-5 13 0 4.200 3 7 7 7z"/>',
 'trash': '<path d="M3 6h18M8 6V4h8v2M6 6l1 14h10l1-14M10 10v6M14 10v6"/>',
 'alert': '<path d="M10.3 3.9 1.8 18a2 2 0 0 0 1.7 3h17a2 2 0 0 0 1.7-3L13.700 3.900a2 2 0 0 0-3.400 0z"/><path d="M12 9v4M12 17h.01"/>',
 'calendar': '<rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/>',
 'users': '<path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.900M16 3.100a4 4 0 0 1 0 7.800"/>',
 'phone': '<path d="M22 16.900v3a2 2 0 0 1-2.200 2 19.800 19.800 0 0 1-8.600-3.100 19.500 19.500 0 0 1-6-6A19.800 19.800 0 0 1 2.100 4.200 2 2 0 0 1 4.100 2h3a2 2 0 0 1 2 1.700c.1 1 .4 1.900.7 2.800a2 2 0 0 1-.5 2.100L8.100 9.900a16 16 0 0 0 6 6l1.300-1.300a2 2 0 0 1 2.100-.4c.9.3 1.800.6 2.800.7a2 2 0 0 1 1.700 2z"/>',
 'mail': '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/>',
 'pin': '<path d="M20 10c0 6-8 12-8 12S4 16 4 10a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/>',
 'arrow': '<path d="M5 12h14M13 6l6 6-6 6"/>',
 'menu': '<path d="M3 6h18M3 12h18M3 18h18"/>',
 'x': '<path d="M18 6 6 18M6 6l12 12"/>',
 'download': '<path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4M7 10l5 5 5-5M12 15V3"/>',
 'ext': '<path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6M15 3h6v6M10 14 21 3"/>',
 'check': '<path d="M20 6 9 17l-5-5"/>',
 'checkc': '<circle cx="12" cy="12" r="10"/><path d="m8 12 3 3 5-6"/>',
 'info': '<circle cx="12" cy="12" r="10"/><path d="M12 16v-4M12 8h.01"/>',
 'search': '<circle cx="11" cy="11" r="8"/><path d="m21 21-4.300-4.300"/>',
 'chev': '<path d="m9 18 6-6-6-6"/>',
 'vote': '<path d="m9 11 3 3L22 4"/><path d="M21 12v7a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11"/>',
 'clock': '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
 'gauge': '<path d="M12 14l4-4"/><path d="M3.300 19a10 10 0 1 1 17.400 0"/>',
 'shield': '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>',
 'box': '<path d="M21 16V8a2 2 0 0 0-1-1.700l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.700l7 4a2 2 0 0 0 2 0l7-4a2 2 0 0 0 1-1.700z"/><path d="M3.300 7 12 12l8.700-5M12 22V12"/>',
 'bell': '<path d="M18 8a6 6 0 0 0-12 0c0 7-3 9-3 9h18s-3-2-3-9M13.700 21a2 2 0 0 1-3.400 0"/>',
 'map': '<path d="M1 6v16l7-4 8 4 7-4V2l-7 4-8-4zM8 2v16M16 6v16"/>',
 'wrench': '<path d="M14.700 6.300a1 1 0 0 0 0 1.400l1.600 1.600a1 1 0 0 0 1.400 0l3.800-3.800a6 6 0 0 1-7.900 7.900l-6.900 6.900a2.100 2.100 0 0 1-3-3l6.900-6.900a6 6 0 0 1 7.900-7.900z"/>',
 'megaphone': '<path d="m3 11 18-5v12L3 14v-3z"/><path d="M11.600 16.800a3 3 0 1 1-5.800-1.600"/>',
}
def ic(n, cls=''):
    return f'<svg class="icon {cls}" aria-hidden="true" focusable="false"><use href="#i-{n}"/></svg>'
SPRITE = '<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>' + ''.join(
    f'<symbol id="i-{k}" viewBox="0 0 24 24">{v}</symbol>' for k, v in ICONS.items()) + '</defs></svg>'

# ───────────────────────── site data ─────────────────────────
NAV = [  # file, short label, desktop-hidden suffix
 ('updates.html', 'Updates', ''),
 ('roads.html', 'Roads &amp; Services', ''),
 ('financials.html', 'Fees &amp; Financials', ''),
 ('meetings.html', 'Meetings', ' &amp; Governance'),
 ('safety.html', 'Safety', ' &amp; Emergency'),
 ('contact.html', 'Contact', ''),
]
EMAIL = 'deerpark_lsd@outlook.com'
ETRANSFER = 'dplsd@outlook.com'

MEMBERS = [
 ('Dave Chaulk', 'dave.chaulk@icloud.com', '709-689-9290'),
 ('Kevin O’Regan', 'kevin@oregan.ca', '709-579-6952'),
 ('David Hiscock', 'davehiscock@gmail.com', '867-444-6800'),
 ('Matthew Daley', 'matthewdaley234@hotmail.com', None),
 ('Corey Butler', 'butlerc011779@gmail.com', None),
 ('Jim Buckingham', 'jbuckingham@avalonsports.ca', '(709) 746-8977'),
 ('Charlie Noseworthy', 'beavernoseworthy@gmail.com', None),
]

def doc(label, url, fmt='PDF', sub=''):
    return dict(label=label, url=url, fmt=fmt, sub=sub)

MINUTES = {
 '2026': [
  doc('June 3, 2026 — Committee meeting', U+'2026/07/Minutes-June-3-2026.docx', 'DOCX', 'Contingency fund, road work approval, culvert project, AGM planning'),
  doc('April 19, 2026 — Committee meeting', U+'2026/06/LSD-Exec-Mtg-Minutes-19-April-2026_.pdf', 'PDF', '2026 budget, financial position, road planning, emergency egress'),
  doc('April 2026 — Road update', U+'2026/04/2026-road-update-april-9.docx', 'DOCX', 'Record snowfall and spring grading (filed with the minutes)'),
 ],
 '2025': [
  doc('October 2, 2025 — Election meeting', U+'2025/11/DPVR-LSD-Election-Meeting-2025-Minutes.pdf', 'PDF', 'Committee election'),
  doc('September 16, 2025 — Committee meeting', U+'2025/11/Minutes-September-16-2025-ws.pdf'),
  doc('April 23, 2025 — Committee meeting', U+'2025/09/Minutes-April-23-2025.pdf'),
 ],
 '2024': [
  doc('August 8, 2024 — Committee meeting', U+'2024/10/Minutes-aug-8-2024-meeting.docx', 'DOCX'),
  doc('July 2, 2024 — Committee meeting', U+'2024/10/Minutes-July-2-2024.docx', 'DOCX'),
  doc('May 1, 2024 — Committee meeting', U+'2024/10/Minutes-May-1-2024.docx', 'DOCX'),
 ],
 '2023': [
  doc('December 12, 2023 — 2023 AGM minutes', U+'2024/11/Minutes-2023-AGM-Dec-12-2023.pdf'),
  doc('2023 AGM — Summary', U+'2024/02/2023-AGM-Summary-.pdf', 'PDF', 'Annual General Meeting'),
  doc('2023 AGM — Presentation', U+'2024/02/2023-AGM-Presentation-for-Website.pdf', 'PDF', 'Annual General Meeting'),
  doc('September 27, 2023 — Committee meeting', U+'2024/02/Minutes-Sept-27-2023.pdf'),
  doc('August 16, 2023 — Committee meeting', U+'2024/02/Minutes-Aug-16-2023.pdf'),
  doc('July 27, 2023 — Committee meeting', U+'2024/02/Minutes-July-27-2023.pdf'),
  doc('April 27, 2023 — Committee meeting', U+'2024/02/Minutes-April-27-2023.pdf'),
 ],
 '2022': [
  doc('December 13, 2022 — Committee meeting', U+'2024/02/Minutes-Dec-13-2022.pdf'),
  doc('May 4, 2022 — Committee meeting', U+'2024/02/Minutes-May-4-2022.pdf'),
  doc('January 19, 2022 — Committee meeting', U+'2024/02/Minutes-Jan-19-2022.pdf'),
 ],
 '2021': [
  doc('2021 AGM minutes (held June 7, 2022)', U+'2024/02/2021-AGM-Minutes-held-June72022.pdf', 'PDF', 'Annual General Meeting'),
  doc('November 17, 2021 — Committee meeting', U+'2024/02/Minutes-Nov-17-2021.pdf'),
  doc('March 4, 2021 — Committee meeting', U+'2024/02/Minutes-March-4-2021.pdf'),
 ],
 '2020 & earlier': [
  doc('December 14, 2020 — Committee meeting', U+'2024/02/Minutes-December-14th-2020.pdf'),
  doc('September 28, 2020 — Committee meeting', U+'2024/02/Minutes-September-28-2020.pdf'),
  doc('April 28, 2020 — Committee meeting', U+'2024/02/Minutes-April-28-2020.pdf'),
  doc('September 10, 2019 — AGM minutes', U+'2024/02/Minutes-AGM-SEpt-10-2019.pdf', 'PDF', 'Annual General Meeting'),
  doc('2020 AGM minutes', A+'2022/06/2020-AGM-Minutes.pdf', 'PDF', 'Archived copy'),
  doc('2020 AGM agenda (March 9, 2021)', A+'2021/03/2020-AGM-Agenda.docx', 'DOCX', 'Archived copy'),
  doc('August 15, 2019 — Committee meeting', A+'2020/10/minutes_august_15_2019.pdf', 'PDF', 'Archived copy'),
  doc('LSD Update — July 2020', A+'2020/10/LSD-Update-July-2020.pdf', 'PDF', 'Archived copy'),
 ],
}

FINSTATE = [
 doc('Financial statements — December 31, 2025', U+'2026/08/Dec-31-2025-FS-Deer-Park-Vineland-Road-002.pdf', 'PDF', 'Newest · unaudited · reviewed July 27, 2026'),
 doc('Financial statements — December 31, 2024', U+'2026/04/Dec-31-2024-FS-Deer-Park-Vineland-Road.pdf'),
 doc('Financial statements — December 31, 2023', U+'2024/11/Dec-31-2023-FS-Deer-Park-Vineland-Road.pdf'),
 doc('Financial statements — December 31, 2022', U+'2024/02/Dec-31-2022-FS-Deer-Park-Vineland-Road.pdf'),
 doc('Financial statements — December 31, 2021', U+'2024/02/Dec-31-2021-FS-Deer-Park-Vineland-Road.pdf'),
 doc('Financial statements — December 31, 2020', U+'2024/02/Dec-31-2020-FS-Deer-Park-Vineland-Road-002.pdf'),
]
FINARCH = [
 doc('2019 financial statements', A+'2021/03/Dec-31-2019-FS-Deer-Park-Vineland-Road.pdf', 'PDF', 'Archived copy'),
 doc('2018 financial statements', A+'2020/10/dpvrlsd_2018_financials.pdf', 'PDF', 'Archived copy'),
 doc('2017 financial statements', A+'2020/10/2017_finacials.pdf', 'PDF', 'Archived copy'),
 doc('2015 financial statements', A+'2020/10/deer_park_financials_2015.pdf', 'PDF', 'Archived copy'),
 doc('2014 financial statements', A+'2020/10/deer_park_vineland_road_lsd_financial_statements_year_ending_december_2014.pdf', 'PDF', 'Archived copy'),
]

# Verified against the December 31, 2025 statements (revenue and expense lines sum to the reported totals)
REV25 = [('Road fees', 229201, 218365), ('Fire protection', 29380, 21600), ('Interest income', 1653, 1538), ('Provincial grant', 0, 2565)]
EXP25 = [('Road maintenance — grading', 144052, 176008), ('Road maintenance — snow clearing', 73043, 72116),
         ('Fire prevention', 29380, 22820), ('Office', 4598, 4224), ('Insurance', 2018, 1932), ('Interest & bank charges', 282, 528)]
assert sum(r[1] for r in REV25) == 260234 and sum(r[2] for r in REV25) == 244068
assert sum(r[1] for r in EXP25) == 253373 and sum(r[2] for r in EXP25) == 277628
def money(n): return f'${n:,.0f}'

FEED = [
 dict(why='Grading will happen as soon as the roads dry out, possibly in December or early January. Expect crews and equipment, and keep to 30 km/h.', id='fall-winter-2026', iso='2026-11-25', d='25', m='Nov', y='2026', cat='road', title='Fall/Winter road update',
      summary='Grading is approved for bad spots in the road system. Constant fall rain has delayed it; crews will start once potholes are water-free and the road dries out.',
      full='<p>We have received a couple of inquiries regarding the road work of our cottage/cabin road system. We would like to thank everyone for their patience and provide an update.</p><p>We have approved grading to grade/repair bad spots in our road system. Unfortunately, we have had constant rain this fall. We can only grade the system when potholes are water-free and the road dries out. Last year we graded in December and early January, and we are hoping to catch a week to ten days for this again so we can commence with our grading before the snow starts.</p><p>We want to remind vehicle drivers and ATV operators that our cottage/cabin road system will require you to pay attention to the signage, follow instructions, and be cautious of our contractor, equipment and workers.</p><p>Thank you for your patience, and again, please drive safely and carefully on our cabin roads. Please pay attention to the posted <strong>30 km/h</strong> speed limit whether you are driving a vehicle or operating an all-terrain vehicle.</p><p>The DP/VR LSD Committee would like to thank everyone for their patience and understanding.</p><p><em>— DP/VR LSD Committee</em></p>'),
 dict(why='Shows what to expect around road crews: 30 km/h, signage and possible full stops. This is the August notice; newer notices will appear at the top of the site.', id='summer-2026', iso='2026-08-10', d='10', m='Aug', y='2026', cat='road', title='Summer road update',
      summary='Road work has started on the cabin road system. Some projects will stop all traffic for longer periods — follow signage and keep to 30 km/h.',
      full='<p>We have received a couple of inquiries regarding the road work of our cottage/cabin road system. We would like to thank everyone for their patience and provide an update.</p><p>Road work has started. Please drive the posted speed limit, with caution, and pay attention to signage and equipment.</p><p>Some of the projects through our cottage/cabin road system will require all traffic to stop for longer periods of time. Please follow instructions and be cautious of our contractor, equipment and workers. This applies to vehicle drivers and ATV operators alike.</p><p>Please pay attention to the posted <strong>30 km/h</strong> speed limit whether you are driving a vehicle or operating an all-terrain vehicle.</p><p><em>— DP/VR LSD Committee</em></p>',
      img=('assets/img/grader.jpg', 'A road grader with a Road Work Ahead sign')),
 dict(why='Shows how 2025 road fees were spent: $253,373 of expenses against $260,234 of revenue.', id='fs-2025', iso='2026-08', d=None, m='Aug', y='2026', cat='fin', title='2025 financial statements posted',
      summary='Statements for the year ended December 31, 2025 are available to download. Prepared by Coombs & Associates; unaudited.',
      link=('financials.html#statements', 'See the statements')),
 dict(why='Fire risk changes day to day, so check the index before lighting any outdoor fire.', id='fire-index', iso='2026-07', d=None, m='Jul', y='2026', cat='safety', title='Planning a campfire? Check the Fire Weather Index',
      summary='Before lighting a fire, check the Newfoundland and Labrador Fire Weather Index. Report wildfires to 1-866-709-FIRE (3473).',
      link=('safety.html#fire', 'Fire safety information'), img=('assets/img/fire-index.jpg', 'Government of Newfoundland and Labrador campfire notice: Check the Fire Weather Index')),
 dict(why='Records how fee and road money is being used this season.', id='min-jun-2026', iso='2026-07', d=None, m='Jul', y='2026', cat='gov', title='Minutes of the June 3, 2026 meeting posted',
      summary='Includes a $10,000 transfer to the emergency contingency fund, approval of this season’s road work and a decision to end the culvert capital-works project.',
      link=('meetings.html#decisions', 'See the decisions')),
 dict(why='Sets the 2026 budget that road work is paid from.', id='min-apr-2026', iso='2026-06', d=None, m='Jun', y='2026', cat='gov', title='Minutes of the April 19, 2026 meeting posted',
      summary='The 2026 budget was approved. The committee noted the LSD is positioned to budget $170,000 toward road work this year.',
      link=('meetings.html#decisions', 'See the decisions')),
 dict(why='Explains why spring road conditions were slow to improve.', id='road-apr-2026', iso='2026-04-10', d='10', m='Apr', y='2026', cat='road', title='Road update: record snowfall slows spring grading',
      summary='The winter of 2026 broke 20-year snowfall records. Roads must dry out before a full grading; the contractor is working in small sections meanwhile.',
      full='<p>The winter of 2026 broke 20-year snowfall records. The massive amount of snow has left snowbanks still melting at the roadside, leaving the surface and roadbed super-saturated.</p><p>To complete a full grading, the road network needs to dry out so equipment is working with road materials and not simply moving mud. Our contractor has been given the go-ahead to start as soon as possible, even in small sections until conditions improve.</p><p>Thank you for your patience.</p>',
      link=(U+'2026/04/2026-road-update-april-9.docx', 'Original notice (DOCX)')),
 dict(why='Decides who sits on the committee that runs the LSD.', id='election-2025', iso='2025-10-02', d='02', m='Oct', y='2025', cat='gov', title='Committee election meeting — October 2, 2025',
      summary='Held at 7 pm in the Bonavista A meeting room, Sandman Hotel, 227 Kenmount Road. Minutes are available.',
      link=(U+'2025/11/DPVR-LSD-Election-Meeting-2025-Minutes.pdf', 'Election meeting minutes (PDF)'), img=('assets/img/election.jpg', 'Poster for the October 2, 2025 election meeting')),
 dict(why='Tells owners what they pay, and how paying early lowers the bill.', id='fees-2025', iso='2025-01', d=None, m='Jan', y='2025', cat='fin', title='2025 road fee schedule approved',
      summary='The approved 2025 road fee was $525, with an early-payment incentive and late-payment penalties. Plus the Holyrood fire & emergency fee.',
      link=('financials.html#fees', 'See the fee table')),
]
CATS = {'road': ('Road work', 'road'), 'safety': ('Safety', 'safety'), 'fin': ('Fees & finance', 'fin'), 'gov': ('Governance', 'gov')}

DECISIONS = [
 dict(when='June 3, 2026', tag='fin', title='$10,000 moved into the emergency contingency fund',
      text='The committee voted to move $10,000 from operating funds into a cashable GIC. It can only be used in an emergency and needs a committee vote. The long-term goal is a $100,000 fund. The discussion cited rising equipment costs and the province’s 2025 forest-fire and flood damage.', src=('Minutes · June 3, 2026', U+'2026/07/Minutes-June-3-2026.docx')),
 dict(when='June 3, 2026', tag='road', title='This season’s road work approved',
      text='After a survey with the contractor, the committee approved the work as defined. Two members will survey the rest of the LSD so a complete plan can be finalized. Some over-widened sections will be narrowed, and hazard-marker signs donated by a member will go in narrow sections.', src=('Minutes · June 3, 2026', U+'2026/07/Minutes-June-3-2026.docx')),
 dict(when='April 19 & June 3, 2026', tag='gov', title='Culvert project under the Municipal Capital Works program ended',
      text='Cost-sharing was available, but managing the project is not feasible for a volunteer committee. The committee agreed not to proceed with any of the identified culvert replacements.', src=('Minutes · April 19, 2026', U+'2026/06/LSD-Exec-Mtg-Minutes-19-April-2026_.pdf')),
 dict(when='April 19, 2026', tag='fin', title='2026 budget approved',
      text='The draft budget was accepted. The minutes record $202,916 in the operating account, about $32,000 in 2026 fees still outstanding at that date, and that the LSD is positioned to budget $170,000 toward 2026 road work.', src=('Minutes · April 19, 2026', U+'2026/06/LSD-Exec-Mtg-Minutes-19-April-2026_.pdf')),
 dict(when='June 3, 2026', tag='fin', title='Fee collection and overdue accounts',
      text='Collection is going well, with about 29 properties still outstanding. A Statement of Claim has been served on one owner with multi-year arrears, and further action on other overdue accounts is being started.', src=('Minutes · June 3, 2026', U+'2026/07/Minutes-June-3-2026.docx')),
]

# ───────────────────────── community notices ─────────────────────────
# The notice bar under the main navigation only renders notices that are BOTH confirmed active and not past
# their expiry date. With none, it renders nothing and takes no space.
# Levels:  urgent    = needs immediate attention (warning colours)
#          important = active announcement residents should see (yellow)
#          info      = reference / standing policy (quiet green)
# The August 10, 2026 summer road-work update is deliberately NOT listed: it hasn't been confirmed as still
# ongoing in November. To publish a notice, add e.g.:
#   dict(level='important', title='Road work continues', text='...', link=('updates.html#summer-2026','Details'),
#        posted='Nov 6, 2026', expires='2026-11-20', confirmed=True)
import datetime
NOTICES = []
NOTICE_LABEL = {'urgent': 'Urgent', 'important': 'Important', 'info': 'Notice'}
def notices_html():
    today = datetime.date.today().isoformat()
    live = [n for n in NOTICES if n.get('confirmed') and n['expires'] >= today]
    if not live: return ''
    out = ''
    for n in live:
        lvl = n['level']
        ico = 'alert' if lvl in ('urgent', 'important') else 'info'
        role = ' role="alert"' if lvl == 'urgent' else ''
        link = f' <a href="{n["link"][0]}">{n["link"][1]} →</a>' if n.get('link') else ''
        out += (f'<div class="notice-bar {lvl}" data-expires="{n["expires"]}"{role}><div class="wrap">{ic(ico)}'
                f'<span class="nb-label">{NOTICE_LABEL[lvl]}</span><span class="nb-text"><strong>{n["title"]}</strong> {n["text"]}{link}</span>'
                f'<span class="nb-date">Posted {n["posted"]}</span></div></div>')
    return f'<section class="notices" aria-label="Community notices">{out}</section>'

# ───────────────────────── layout ─────────────────────────
def header(active):
    items = ''
    for f, label, extra in NAV:
        cur = ' aria-current="page"' if f == active else ''
        x = f'<span class="x">{extra}</span>' if extra else ''
        items += f'<a href="{f}"{cur}>{label}{x}</a>'
    return f'''<a class="skip" href="#main">Skip to main content</a>

<header class="site-header"><div class="wrap">
<a class="brand" href="index.html" aria-label="Deer Park–Vineland Road — home"><img src="assets/img/logo.png" alt="Deer Park – Vineland Road, a community built by friends" width="225" height="46"></a>
<button class="menu-btn" aria-expanded="false" aria-controls="site-nav">{ic('menu')}<span class="label">Menu</span></button>
<nav class="nav" id="site-nav" aria-label="Main">{items}<a class="btn btn-primary" href="contact.html#report">Report an issue</a></nav>
</div></header>
{notices_html()}'''

def footer():
    links = ''.join(f'<li><a href="{f}">{l.replace("&amp;","&amp;")}{x}</a></li>' for f, l, x in NAV)
    return f'''<div class="divider-sun"></div>
<footer class="site-footer"><div class="wrap">
<div class="footer-top">
<div class="footer-brand"><img src="assets/img/logo.png" alt="Deer Park – Vineland Road" width="254" height="52">
<p>The Local Service District of Deer Park–Vineland Road. A community built by friends.</p></div>
<div><h2>Explore</h2><ul><li><a href="index.html">Home</a></li>{links}</ul></div>
<div><h2>Most used</h2><ul>
<li><a href="roads.html#snow">Snow clearing</a></li><li><a href="financials.html#fees">Pay road fees</a></li>
<li><a href="financials.html#statements">Financial statements</a></li><li><a href="meetings.html#minutes">Meeting minutes</a></li>
<li><a href="safety.html#plans">Emergency plans</a></li><li><a href="contact.html#report">Report an issue</a></li></ul></div>
<div><h2>Contact the committee</h2>
<p>530 Salmonier Line<br>Holyrood, NL A0A 2R0</p>
<p><a href="mailto:{EMAIL}">{EMAIL}</a></p>
<p>Road fee e-transfers:<br><a href="mailto:{ETRANSFER}">{ETRANSFER}</a></p></div>
</div>
<div class="footer-bottom"><span>Design prototype — content adapted from deerpark-vinelandroad.com. Items marked “Design placeholder” are not yet published by the committee.</span><span>© Deer Park–Vineland Road LSD</span></div>
</div></footer>'''

def page(fname, title, desc, body, head_extra=''):
    return f'''<!doctype html>
<html lang="en-CA"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#2E7026">
<link rel="icon" href="assets/img/mark.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Lato:wght@400;700;900&family=Lora:wght@600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/styles.css?v=8">{head_extra}
</head><body>
{SPRITE}
{header(fname)}
<main id="main">
{body}
</main>
{footer()}
<script src="assets/js/main.js?v=4"></script>
</body></html>'''

def banner(title, lead, img, updated, crumb):
    return f'''<section class="page-head"><img src="assets/img/{img}" alt="" loading="eager"><div class="wrap">
<nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span aria-hidden="true">/</span><span>{crumb}</span></nav>
<h1>{title}</h1><p>{lead}</p>
<span class="stamp">{ic('clock')} {updated}</span></div></section>'''

def toc(items):
    return '<div class="toc"><nav class="wrap" aria-label="On this page">' + ''.join(f'<a href="#{i}">{l}</a>' for i, l in items) + '</nav></div>'

def docrow(d, show_sub=True):
    sub = f'<small>{e(d["sub"])}</small>' if d['sub'] and show_sub else ''
    return f'<a class="docrow" href="{d["url"]}" target="_blank" rel="noopener">{"<span class=ico>"+ic("doc")+"</span>"}<span class="t"><b>{e(d["label"])}</b>{sub}</span><span class="fmt">{d["fmt"]}</span>{ic("download")}<span class="sr-only">(opens original document)</span></a>'

def doclist(docs): return '<div class="doclist">' + ''.join(docrow(d) for d in docs) + '</div>'

def datebox(p):
    if p['d']:
        return f'<div class="datebox"><span class="m">{p["m"]}</span> <span class="d">{p["d"]}</span> <span class="y">{p["y"]}</span></div>'
    return f'<div class="datebox"><span class="m">{p["y"]}</span> <span class="d">{p["m"]}</span></div>'

def post(p, full=False):
    label, cls = CATS[p['cat']]
    time_txt = f'{p["m"]} {p["d"]}, {p["y"]}' if p['d'] else f'{p["m"]} {p["y"]}'
    body = f'<p>{p["summary"]}</p>' + (f'<p class="why"><strong>Why it matters:</strong> {p["why"]}</p>' if p.get('why') else '')
    if full and p.get('full'):
        body = f'<details open><summary>Full notice</summary><div class="more">{p["full"]}</div></details>'
    img = f'<img class="post-img" src="{p["img"][0]}" alt="{e(p["img"][1])}" loading="lazy">' if full and p.get('img') else ''
    link = ''
    if p.get('link'):
        ext = p['link'][0].startswith('http')
        link = f'<a class="link-arrow" href="{p["link"][0]}"{" target=_blank rel=noopener" if ext else ""}>{p["link"][1]} {ic("arrow")}</a>'
    return f'''<article class="post" id="{p["id"]}" data-cat="{p["cat"]}">{datebox(p)}<div>
<div class="meta"><span class="chip {cls}">{label}</span><span class="muted sr-only">Posted <time datetime="{p["iso"]}">{time_txt}</time></span></div>
<h3>{p["title"]}</h3>{body}{link}{img}</div></article>'''


def home_post(p):
    label, cls = CATS[p['cat']]
    when = f'{p["m"]} {p["d"]}, {p["y"]}' if p['d'] else f'{p["m"]} {p["y"]}'
    href, txt = p['link'] if p.get('link') else (f'updates.html#{p["id"]}', 'Read the update')
    ext = href.startswith('http')
    return (f'<article class="ucard"><div class="meta"><span class="chip {cls}">{label}</span><time datetime="{p["iso"]}">{when}</time></div>'
            f'<h3>{p["title"]}</h3><p>{p["summary"]}</p><p class="why"><strong>Why it matters:</strong> {p["why"]}</p>'
            f'<a class="link-arrow" href="{href}"{" target=_blank rel=noopener" if ext else ""}>{txt} {ic("arrow")}</a></article>')

def stay_form(idp='s'):
    topics = [('road', 'Road &amp; snow-clearing alerts'), ('meet', 'Meetings &amp; minutes'), ('fin', 'Fees &amp; financial statements')]
    checks = ''.join(f'<label><input type="checkbox" name="topic" value="{v}" checked> {t}</label>' for v, t in topics)
    return f'''<div><form data-demo novalidate>
<div class="field"><label for="{idp}-email">Email address</label><input id="{idp}-email" type="email" name="email" autocomplete="email" required placeholder="you@example.com"></div>
<fieldset class="checks"><legend>Send me</legend>{checks}</fieldset>
<button class="btn btn-primary" type="submit">Subscribe to updates</button>
<p class="hint"><span class="proto">Prototype</span>Subscriptions aren’t connected yet — submitting shows the confirmation a resident would see.</p></form>
<div class="form-ok" role="status">{ic('checkc')}<div><p><strong>You’re on the list.</strong></p><p>In the live site, a confirmation email would be sent and you could change topics any time.</p><p><button class="btn btn-ghost btn-sm" type="button" data-reset>Back to form</button></p></div></div></div>'''

def stay_section(pad=True):
    return f'''<section class="section {"" if pad else "tight"}" aria-labelledby="stay-h"><div class="wrap"><div class="stay on-dark"><img src="assets/img/canoe.jpg" alt="" loading="lazy"><div class="inner">
<div><p class="eyebrow">Stay informed</p><h2 id="stay-h">Important news, straight to your inbox</h2>
<p>Get road notices, snow-clearing reminders, meeting dates and new financial statements as they’re posted. A few emails a year, never spam, and you can leave any time.</p></div>
{stay_form()}</div></div></div></section>'''

def qa(href, icon, title, sub):
    return f'<a class="qa" href="{href}"><span class="ico">{ic(icon)}</span><span class="txt"><strong>{title}</strong><span class="sub">{sub}</span></span>{ic("chev","go")}</a>'

def tile(href, icon, title, sub):
    return f'<a class="tile" href="{href}"><span class="ico">{ic(icon)}</span><strong>{title}</strong><span class="sub">{sub}</span><span class="go">{ic("arrow")}</span></a>'

def person(name, email, phone):
    ini = ''.join(w[0] for w in name.split()[:2])
    ph = f'<a href="tel:{"".join(c for c in phone if c.isdigit())}">{ic("phone")}{phone}</a>' if phone else ''
    return f'<article class="card person"><span class="av" aria-hidden="true">{ini}</span><h3>{name}</h3><a href="mailto:{email}">{ic("mail")}{email}</a>{ph}</article>'

# ───────────────────────── pages ─────────────────────────
pages = {}

# HOME ----------------------------------------------------
tot_rev, tot_exp = 260234, 253373
legend = ''
bar = ''
for i, (n, v, _) in enumerate(EXP25, 1):
    pct = v / tot_exp * 100
    bar += f'<i class="c{i}" style="width:{pct:.2f}%"></i>'
    legend += f'<li><span class="sw c{i}"></span><span>{n}</span><b>{money(v)}</b><span class="pct">{pct:.1f}%</span></li>'

pages['index.html'] = page('index.html', 'Deer Park–Vineland Road — Your community. All in one place.', 'Road updates, community notices, financial reports and committee information for Deer Park–Vineland Road.', f'''
<section class="hero compact"><img class="bg" src="assets/img/hero-cabin.jpg" alt="" fetchpriority="high"><div class="wrap">
<p class="eyebrow">Local Service District · Holyrood, NL</p>
<h1>Your community. <em>All in one place.</em></h1>
<p class="lead">Road updates, community notices, financial reports and committee information for Deer Park–Vineland Road.</p>
</div></section>

<section class="qa-wrap" aria-labelledby="quick-h"><div class="wrap"><h2 id="quick-h" class="sr-only">Quick access</h2>
<nav class="qa-grid" aria-label="Quick access">
{qa('roads.html#snow','snow','Snow Clearing','How and when roads are cleared')}
{qa('financials.html#fees','card','Road Fees &amp; Payments','Fee table and e-transfer details')}
{qa('financials.html#statements','dollar','Financial Reports','Statements for 2020 – 2025')}
{qa('meetings.html#minutes','doc','Meeting Minutes','Browse by year, 2019 – 2026')}
</nav>
<p class="qa-more">Also: <a href="safety.html#plans">Emergency plans</a> <a href="roads.html#garbage">Garbage &amp; recycling</a> <a href="contact.html#report">Report an issue</a> <a href="contact.html">Contact the committee</a></p>
</div></section>

<section class="section tight" aria-labelledby="feed-h"><div class="wrap">
<div class="section-head"><div><p class="eyebrow">Latest community updates</p><h2 id="feed-h">What’s new</h2></div><a class="link-arrow" href="updates.html">All updates {ic('arrow')}</a></div>
<div class="ugrid">{''.join(home_post(p) for p in FEED[:4])}</div></div></section>

<section class="section tight band-soft" aria-labelledby="roads-h"><div class="wrap">
<div class="section-head"><div><p class="eyebrow">Roads &amp; winter services</p><h2 id="roads-h">How our roads are managed</h2></div><a class="link-arrow" href="roads.html">Full Roads &amp; Services {ic('arrow')}</a></div>
<p class="policy-note"><span class="chip">Standing policy</span><span>These are permanent policies, <strong>not live road conditions</strong>. The committee doesn’t publish current road or plowing status here. Follow any signage on site and use caution.</span></p>
<dl class="policies">
<div class="policy"><dt>Posted speed limit</dt><dd><span class="big">30 <small>km/h</small></span><span class="t">All vehicles, including ATVs and snowmobiles.</span></dd></div>
<div class="policy"><dt>Snow-clearing threshold</dt><dd><span class="big">10 <small>cm</small></span><span class="t">Cleared when snowfall reaches 10 cm or more, once snowfall has ceased.</span></dd></div>
<div class="policy warn"><dt>Routine ice control</dt><dd><span class="big">Not provided</span><span class="t">Roads are “use at your own risk.” Sandboxes are available to residents.</span></dd></div>
</dl></div></section>

<section class="section band-green on-dark" aria-labelledby="fin-h"><div class="wrap">
<div class="section-head"><div><p class="eyebrow">Community financial transparency</p><h2 id="fin-h">Where our road fees go</h2>
<p>Every year an accountant reviews the LSD’s books and the committee posts the statements. Here’s 2025 at a glance.</p></div><a class="btn btn-sun" href="financials.html">Fees &amp; financials {ic('arrow')}</a></div>
<div class="stats">
<div class="stat"><span class="n">{money(tot_rev)}</span><span class="l">Revenue in 2025 (road fees {money(229201)})</span></div>
<div class="stat"><span class="n">{money(tot_exp)}</span><span class="l">Spent in 2025</span></div>
<div class="stat gain"><span class="n">+{money(6861)}</span><span class="l">Surplus (2024: −{money(33560)} deficit)</span></div>
<div class="stat"><span class="n">{money(135137)}</span><span class="l">Net assets, Dec 31, 2025</span></div></div>
<h3 style="font:800 1.05rem var(--sans)">How each dollar was spent in 2025</h3>
<div class="stackbar" role="img" aria-label="Spending breakdown: grading 57 percent, snow clearing 29 percent, fire prevention 12 percent, other 2 percent">{bar}</div>
<ul class="legend">{legend}</ul>
<p style="font-size:.95rem;margin-top:1rem;color:#b9d2ae">Source: Financial Statements, December 31, 2025 (unaudited; review engagement report dated July 27, 2026). <a href="{FINSTATE[0]['url']}" target="_blank" rel="noopener">Read the original PDF</a></p>
</div></section>

<section class="section" aria-labelledby="gov-h"><div class="wrap"><div class="layout-2">
<div><div class="section-head"><div><p class="eyebrow">Meetings &amp; committee</p><h2 id="gov-h">Recent committee decisions</h2></div><a class="link-arrow" href="meetings.html#decisions">All decisions {ic('arrow')}</a></div>
<div class="feed">{''.join(f'<article class="post" style="grid-template-columns:1fr"><div><div class="meta"><span class="chip {CATS[d["tag"]][1]}">{CATS[d["tag"]][0]}</span><span class="muted" style="font-weight:700;font-size:.95rem">{d["when"]}</span></div><h3>{d["title"]}</h3><a class="link-arrow" href="{d["src"][1]}" target="_blank" rel="noopener">{d["src"][0]} {ic("ext")}</a></div></article>' for d in DECISIONS[:3])}</div></div>
<aside class="side-stack" aria-label="Meetings and minutes">
<div class="placeholder"><span class="tag">Design placeholder</span><h3>Next committee meeting</h3><p>Date, time and place aren’t published on the current site. When announced, they’ll appear here with an “Add to calendar” link.</p><p class="muted" style="margin:0;font-size:.95rem">Last meeting on record: June 3, 2026.</p></div>
<div class="card"><h3>Latest minutes</h3><div class="doclist" style="border:0;box-shadow:none;margin:0 -1.4rem -1.4rem">{docrow(MINUTES['2026'][0])}{docrow(MINUTES['2026'][1])}</div></div>
</aside></div></div></section>

{stay_section()}
''')

# UPDATES -------------------------------------------------
filt = '<button type="button" data-filter="all" aria-pressed="true">All</button>' + ''.join(f'<button type="button" data-filter="{k}" aria-pressed="false">{v[0]}</button>' for k, v in CATS.items())
pages['updates.html'] = page('updates.html', 'Community Updates — Deer Park–Vineland Road', 'Announcements, road advisories and community news for Deer Park–Vineland Road.', f'''
{banner('Community Updates','Announcements, road advisories, notices and news — newest first.','fall-cabin.jpg','Latest post: November 25, 2026','Community Updates')}
<section class="section"><div class="wrap"><div class="layout-2">
<div><div class="filters" role="group" aria-label="Filter updates by category">{filt}</div>
<p class="sr-only" id="filter-status" role="status" aria-live="polite"></p>
<div class="feed">{''.join(post(p, True) for p in FEED)}</div></div>
<aside class="side-stack">
<div class="card"><h3>Standing notices</h3><p style="font-size:1rem">These apply all year, on every road in the network.</p>
<ul style="font-size:1rem;margin:0;padding-left:1.1rem;display:grid;gap:.5rem"><li><strong>30 km/h</strong> speed limit for all vehicles, including ATVs and snowmobiles.</li><li>All roads are <strong>“use at your own risk.”</strong></li><li>There are <strong>no ice-control measures.</strong></li><li>Roads are signed as <strong>RCMP patrolled.</strong></li></ul>
<p style="margin:1rem 0 0"><a class="link-arrow" href="roads.html#safety">Road safety details {ic('arrow')}</a></p></div>
<div class="card"><h3>Get updates by email</h3><p style="font-size:1rem">New notices and documents, delivered to you.</p>{stay_form('u')}</div>
</aside></div></div></section>''')

# ROADS ---------------------------------------------------
pages['roads.html'] = page('roads.html', 'Roads & Services — Deer Park–Vineland Road', 'Snow clearing, ice control, road maintenance, speed limits and garbage collection for Deer Park–Vineland Road.', f'''
{banner('Roads &amp; Services','How the cabin road network is looked after — in every season.','winter.jpg','Reviewed against the committee’s published notices · Aug 2026','Roads &amp; Services')}
{toc([('snow','Snow clearing'),('ice','Ice &amp; sanding'),('work','Road work'),('safety','Speed &amp; safety'),('garbage','Garbage'),('status','Road status')])}
<section class="section tight" id="snow"><div class="wrap"><div class="split">
<div><p class="eyebrow">Snow clearing</p><h2>Cleared at 10 cm or more</h2>
<ol class="steps"><li><div><strong>Snow clearing happens only when snowfall reaches 10 cm or more.</strong><br>Lighter falls aren’t cleared.</div></li>
<li><div><strong>Work begins once the snow has stopped.</strong><br>Crews don’t plow during a storm.</div></li>
<li><div><strong>Please don’t park on the road.</strong><br>Vehicles obstruct the equipment and slow clearing for everyone.</div></li></ol></div>
<figure class="photo" style="margin:0"><img src="assets/img/ice-and-snow.png" alt="Ice and Snow — Take it slow sign" style="aspect-ratio:auto;object-fit:contain;background:#fff;padding:1.5rem;max-height:360px"></figure></div></div></section>

<section class="section tight band-sun" id="ice"><div class="wrap"><div class="callout"><span>{ic('alert')}</span><div><h3>Caution: no ice control</h3><p>The roads in the cabin access road network are never treated for ice. Please be prepared and use caution.</p></div></div>
<div class="cols-2" style="margin-top:1.2rem"><article class="card svc"><span class="ico">{ic('box')}</span><h3>Sandboxes for residents</h3><p>The LSD has sandboxes placed strategically throughout the network for resident use.</p></article>
<article class="card svc"><span class="ico">{ic('megaphone')}</span><h3>A sandbox needs refilling?</h3><p>Tell the committee which box and where.</p><p style="margin:0"><a class="btn btn-primary btn-sm" href="contact.html#report">Report an empty sandbox</a></p></article></div></div></section>

<section class="section" id="work"><div class="wrap"><div class="split">
<figure class="photo" style="margin:0"><img src="assets/img/grader.jpg" alt="A road grader with a Road Work Ahead sign" style="aspect-ratio:4/5;max-height:520px"></figure>
<div><p class="eyebrow">Road maintenance</p><h2>Grading, repairs and this year’s work</h2>
<p>Road maintenance is the LSD’s largest expense: grading and snow clearing together were about 86% of 2025 spending.</p>
<ul class="timeline"><li><b>April 2026</b>Record winter snowfall left the roadbed saturated. The contractor began in small sections. <a href="updates.html#road-apr-2026">Read the update</a></li>
<li><b>April 19, 2026</b>Budget approved; the LSD was positioned to budget $170,000 toward 2026 road work. Members were asked to assess sections of the road system. <a href="{MINUTES['2026'][1]['url']}" target="_blank" rel="noopener">Minutes</a></li>
<li><b>June 3, 2026</b>Survey with the contractor completed; work as defined approved. Some over-widened sections will be narrowed. <a href="{MINUTES['2026'][0]['url']}" target="_blank" rel="noopener">Minutes</a></li>
<li><b>August 10, 2026</b>Notice posted that work had started and some projects would stop traffic. Current status isn’t published here. <a href="updates.html#summer-2026">Read the notice</a></li></ul></div></div></div></section>

<section class="section band-soft" id="safety"><div class="wrap"><p class="eyebrow">Speed &amp; road safety</p><h2>Driving on our roads</h2>
<div class="cols-3">
<article class="card svc"><span class="ico">{ic('gauge')}</span><h3>30 km/h for everyone</h3><p>The posted limit applies to every vehicle using the system, including ATVs and snowmobiles.</p></article>
<article class="card svc warn"><span class="ico">{ic('alert')}</span><h3>Use at your own risk</h3><p>All cabin access roads are deemed “use at your own risk.” Always be in control and adjust to road conditions.</p></article>
<article class="card svc"><span class="ico">{ic('shield')}</span><h3>RCMP patrolled</h3><p>Signs mark the area as RCMP patrolled. Drive with caution and due diligence.</p></article></div>
<p style="margin-top:1.2rem">Because ATV use on our roads has increased, watch for recreational vehicles all year. Government regulations on ATV use and safety are linked from the <a href="contact.html#links">contact page</a>.</p></div></section>

<section class="section" id="garbage"><div class="wrap"><div class="split"><div><p class="eyebrow">Garbage &amp; recycling</p><h2>Run by the Eastern Regional Service Board</h2>
<p>Garbage collection in the LSD is administered by the Eastern Regional Service Board (ERSB). Questions and concerns go to them directly.</p>
<a class="btn btn-ghost" href="{A}2023/06/Your-Recycling-and-Bulk-Waste-Guide.pdf" target="_blank" rel="noopener">{ic('download')} Recycling &amp; bulk waste guide (2023)</a></div>
<article class="card"><h3>ERSB contact</h3><p style="margin:0">255 Major’s Path, Suite 3<br>St. John’s, NL A1A 0L5</p><p style="margin:.6rem 0 0"><a href="tel:7095797960">{ic('phone')} (709) 579-7960</a><br><a href="mailto:info@ersbnl.ca">{ic('mail')} info@ersbnl.ca</a></p><p class="hint">Fax: (709) 579-5392. Email ERSB to be added to their alerts list.</p></article></div></div></section>

<section class="section tight band-soft" id="status"><div class="wrap"><p class="eyebrow">Road status</p><h2>Road conditions at a glance</h2>
<div class="placeholder"><span class="tag">Design placeholder</span><h3>Future: a simple road-status banner</h3><p>The committee doesn’t currently publish live conditions. This shows how a status could appear on every page once there’s a process to update it.</p>
<div class="cols-3"><div class="card"><span class="chip">Open</span><p style="margin:.5rem 0 0">Roads open, normal conditions.</p></div><div class="card"><span class="chip road">Work zone</span><p style="margin:.5rem 0 0">Expect stops; follow signage.</p></div><div class="card"><span class="chip safety">Winter clearing</span><p style="margin:.5rem 0 0">Snow clearing in progress.</p></div></div></div>
<h3 style="margin-top:2rem">Historical: 2016–2017 snow-clearing/grading contract</h3><p>The earlier tender was awarded to Triple “A” Excavating Ltd. Documents are kept for reference.</p>
<p><a class="link-arrow" href="{A}2020/10/public_tender_notice_deerpark-vineland_road_tender_16_dp.pdf" target="_blank" rel="noopener">Tender notice (PDF) {ic('ext')}</a> &nbsp; <a class="link-arrow" href="{A}2020/10/deer_park_newspaper_ad.pdf" target="_blank" rel="noopener">Newspaper ad (PDF) {ic('ext')}</a></p></div></section>''')

# FINANCIALS ----------------------------------------------
def tbl_rows(rows, t1, t2):
    out = ''
    for n, a, b in rows:
        out += f'<tr><th scope="row" style="font-weight:700">{n}</th><td class="num">{money(a) if a else "—"}</td><td class="num">{money(b) if b else "—"}</td></tr>'
    return out
pages['financials.html'] = page('financials.html', 'Fees & Financials — Deer Park–Vineland Road', 'Road fees, how to pay, and financial statements for the Deer Park–Vineland Road LSD.', f'''
{banner('Fees &amp; Financials','What residents pay, how to pay it, and where the money goes.','sunset.jpg','Newest statements: December 31, 2025 · posted August 2026','Fees &amp; Financials')}
{toc([('fees','Road fees'),('summary','2025 summary'),('statements','Statements'),('archive','Archive')])}
<section class="section" id="fees"><div class="wrap"><div class="section-head"><div><p class="eyebrow">Annual road fees</p><h2>The 2025 fee schedule</h2><p>Pay early and save. The 2025 road fee was <strong>$525</strong>. Fees are in addition to the Town of Holyrood fire &amp; emergency fee.</p></div></div>
<div class="table-wrap"><table class="fee-table"><caption>Total fee payable by when payment is received (2025)</caption>
<thead><tr><th scope="col">Cost</th><th scope="col" class="num">Jan 1 – Mar 31<small>Early-payment incentive: $75</small></th><th scope="col" class="num">Apr 1 – May 30</th><th scope="col" class="num">Jun 1 – Jul 31<small>20% late penalty</small></th><th scope="col" class="num">Aug 1 – Dec 31<small>40% late penalty</small></th></tr></thead>
<tbody><tr><th scope="row">DP/VR road fee</th><td class="num best">$450</td><td class="num">$525</td><td class="num late">$630</td><td class="num late">$735</td></tr>
<tr><th scope="row">Holyrood fire &amp; emergency fee<br><small style="font-weight:400">set by the Town of Holyrood</small></th><td class="num">$65</td><td class="num">$65</td><td class="num">$65</td><td class="num">$65</td></tr>
<tr class="total"><th scope="row">Total payable</th><td class="num">$515</td><td class="num">$590</td><td class="num">$695</td><td class="num">$800</td></tr></tbody></table></div>
<div class="cols-2" style="margin-top:1.2rem">
<article class="card"><span class="ico" style="display:none"></span><h3>How to pay</h3><p>Send an e-transfer to the road-fee address:</p><p style="font-size:1.25rem;font-weight:900;margin:0"><a href="mailto:{ETRANSFER}">{ETRANSFER}</a></p><p class="hint">Questions about a payment? Email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p></article>
<div class="placeholder"><span class="tag">Design placeholder</span><h3>2026 fee schedule</h3><p style="margin:0">The 2026 schedule isn’t on the current site. The June 3, 2026 minutes say the structure — an early-payment incentive and charges for late payment — is working well. The committee’s published 2026 table will go here.</p></div></div></div></section>

<section class="section band-green on-dark light-text" id="summary"><div class="wrap"><div class="section-head"><div><p class="eyebrow">Financial summary</p><h2>2025: a small surplus after a deficit year</h2><p>From the statements for the year ended December 31, 2025 (unaudited). Figures compare 2025 with 2024.</p></div></div>
<div class="stats"><div class="stat"><span class="n">{money(tot_rev)}</span><span class="l">Total revenue (2024: {money(244068)})</span></div><div class="stat"><span class="n">{money(tot_exp)}</span><span class="l">Total expenses (2024: {money(277628)})</span></div><div class="stat gain"><span class="n">+{money(6861)}</span><span class="l">Surplus (2024: −{money(33560)})</span></div><div class="stat"><span class="n">{money(135137)}</span><span class="l">Net assets (2024: {money(128276)})</span></div></div>
<div class="cols-2" style="align-items:start">
<div><h3>Where the money went in 2025</h3><div class="stackbar" role="img" aria-label="Spending breakdown">{bar}</div><ul class="legend">{legend}</ul></div>
<div class="table-wrap" style="color:var(--ink)"><table><caption>Revenue &amp; expenses</caption><thead><tr><th scope="col">Item</th><th scope="col" class="num">2025</th><th scope="col" class="num">2024</th></tr></thead><tbody>
<tr class="total"><th scope="row" colspan="3">Revenue</th></tr>{tbl_rows(REV25,0,0)}
<tr class="total"><th scope="row" colspan="3">Expenses</th></tr>{tbl_rows(EXP25,0,0)}
<tr class="total"><th scope="row">Surplus (deficit)</th><td class="num good">{money(6861)}</td><td class="num bad">({money(33560)})</td></tr></tbody></table></div></div>
<p style="font-size:.95rem;margin-top:1.2rem;color:#b9d2ae">Fire protection revenue and fire prevention expense are equal in 2025 ($29,380). Statements are prepared by Coombs &amp; Associates under a review engagement (not an audit). <a href="{FINSTATE[0]['url']}" target="_blank" rel="noopener">Open the full statements (PDF)</a> for notes and the balance sheet.</p></div></section>

<section class="section" id="statements"><div class="wrap"><div class="section-head"><div><p class="eyebrow">Financial statements</p><h2>Download the official statements</h2><p>Each year’s statements, newest first. Every file opens the original document.</p></div></div>{doclist(FINSTATE)}</div></section>
<section class="section tight band-soft" id="archive"><div class="wrap"><h2>Earlier years</h2><p class="muted">Archived copies from the committee’s previous website.</p>{doclist(FINARCH)}</div></section>
''')

# MEETINGS ------------------------------------------------
years_html = ''
for i, (yr, docs) in enumerate(MINUTES.items()):
    years_html += f'<details class="year"{" open" if i == 0 else ""}><summary>{ic("chev")} {yr}<span class="count">{len(docs)} document{"s" if len(docs)!=1 else ""}</span></summary>{"".join(docrow(d) for d in docs)}</details>'
dec_html = ''.join(f'<article class="decision"><div class="when">{d["when"]}</div><div><div class="tagrow"><span class="chip {CATS[d["tag"]][1]}">{CATS[d["tag"]][0]}</span></div><h3>{d["title"]}</h3><p>{d["text"]}</p><a class="src link-arrow" href="{d["src"][1]}" target="_blank" rel="noopener">{d["src"][0]} {ic("ext")}</a></div></article>' for d in DECISIONS)
pages['meetings.html'] = page('meetings.html', 'Meetings & Governance — Deer Park–Vineland Road', 'Meeting minutes, committee decisions, AGM information and committee members for Deer Park–Vineland Road.', f'''
{banner('Meetings &amp; Governance','Minutes, decisions, the AGM and the people who volunteer to run our LSD.','aerial.jpg','Latest minutes: June 3, 2026','Meetings &amp; Governance')}
{toc([('next','Next meeting'),('decisions','Recent decisions'),('minutes','Minutes'),('elections','AGM &amp; elections'),('committee','Committee')])}
<section class="section tight" id="next"><div class="wrap"><div class="split">
<div class="placeholder"><span class="tag">Design placeholder</span><h2 style="font-size:1.6rem">Next committee meeting</h2><p><strong>Date · time · place:</strong> to be announced.</p><p style="margin:0">The current site doesn’t list upcoming meetings. This card would show the next date, agenda link and an “Add to calendar” button.</p></div>
<div class="card"><h3>From the June 3, 2026 minutes: 2026 AGM</h3><p style="margin:0">The committee discussed holding the AGM in the community in summer. Salmonier Nature Park is willing to host and prefers a Sunday. A date had not been set in those minutes. The last attempt to meet locally lacked a quorum, and recent AGMs have been in St. John’s.</p></div></div></div></section>

<section class="section band-soft" id="decisions"><div class="wrap"><div class="section-head"><div><p class="eyebrow">Committee decisions</p><h2>What the committee decided</h2><p>Summaries of motions in the 2026 minutes. They’re not official minutes — each links to the original.</p></div></div><div class="decisions">{dec_html}</div>
<p class="hint" style="margin-top:1rem"><span class="proto">Note</span>Summaries were written for this prototype from the posted minutes. In production, the committee would publish its own plain-language summary alongside each set of minutes.</p></div></section>

<section class="section" id="minutes"><div class="wrap"><div class="section-head"><div><p class="eyebrow">Minutes &amp; AGM documents</p><h2>Browse by year</h2><p>Minutes from 2019 to 2026. Use search to find a month, year or topic.</p></div></div>
<div class="search" style="margin-bottom:1.2rem"><label for="doc-search" class="sr-only">Search minutes</label>{ic('search')}<input id="doc-search" type="search" placeholder="Search e.g. “AGM” or “2023”" autocomplete="off"></div><p class="sr-only" id="search-status" role="status" aria-live="polite"></p>
{years_html}</div></section>

<section class="section tight band-sun" id="elections"><div class="wrap"><div class="split"><div><p class="eyebrow">AGM &amp; elections</p><h2>Committee election: October 2, 2025</h2><p>The most recent election meeting was held Thursday, October 2, 2025 at 7 pm in the Bonavista A meeting room, Sandman Hotel, 227 Kenmount Road.</p>
<p><a class="btn btn-primary" href="{U}2025/11/DPVR-LSD-Election-Meeting-2025-Minutes.pdf" target="_blank" rel="noopener">{ic('doc')} Election meeting minutes</a></p>
<p style="margin:0"><a class="link-arrow" href="{U}2024/02/2023-AGM-Summary-.pdf" target="_blank" rel="noopener">2023 AGM summary {ic('ext')}</a></p></div>
<figure class="photo" style="margin:0"><img src="assets/img/election.jpg" alt="Election meeting poster: Thursday, October 2, 2025, 7 pm" style="aspect-ratio:auto;max-height:420px;object-fit:contain;background:#f2b21c"></figure></div></div></section>

<section class="section" id="committee"><div class="wrap"><div class="section-head"><div><p class="eyebrow">The committee</p><h2>Your LSD committee</h2><p>Seven volunteers. Mailing address: 530 Salmonier Line, Holyrood, NL A0A 2R0.</p></div></div>
<div class="people">{''.join(person(*m) for m in MEMBERS)}</div>
<p class="hint" style="margin-top:1rem"><span class="proto">Placeholder</span>Committee roles (chair, treasurer, etc.) aren’t listed on the current site, so none are shown. Phone numbers appear only where already published.</p></div></section>''')

# SAFETY --------------------------------------------------
pages['safety.html'] = page('safety.html', 'Safety & Emergency — Deer Park–Vineland Road', 'Emergency plans, forest-fire information and safety resources for Deer Park–Vineland Road.', f'''
{banner('Safety &amp; Emergency','Be prepared: fire safety, emergency plans and who to call.','sunset.jpg','Fire Weather Index notice posted July 2026','Safety &amp; Emergency')}
{toc([('call','Who to call'),('fire','Fire safety'),('plans','Emergency plans'),('road','On the road')])}
<section class="section tight" id="call"><div class="wrap"><div class="cols-3">
<article class="card svc warn"><span class="ico">{ic('phone')}</span><h3>Emergency: 911</h3><p style="margin:0">For any immediate danger to life or property.</p></article>
<article class="card svc"><span class="ico">{ic('flame')}</span><h3>Report wildfires</h3><p style="margin:0"><a href="tel:18667093473" style="font:900 1.3rem var(--sans)">1-866-709-FIRE (3473)</a></p></article>
<article class="card svc"><span class="ico">{ic('shield')}</span><h3>Speeding or suspicious activity</h3><p style="margin:0">Holyrood RCMP <a href="tel:7092293892">(709) 229-3892</a><br>Crime Stoppers <a href="tel:18002223892">1-800-222-3892</a><br><a href="mailto:holyroodcabins@gmail.com">holyroodcabins@gmail.com</a></p></article></div></div></section>

<section class="section band-soft" id="fire"><div class="wrap"><div class="split"><figure class="photo" style="margin:0"><img src="assets/img/fire-index.jpg" alt="Planning a campfire? Check the Fire Weather Index. Report wildfires 1.866.709.FIRE" style="aspect-ratio:4/5;max-height:560px;object-fit:contain;background:#0b0b0b"></figure>
<div><p class="eyebrow">Fire safety</p><h2>Check the Fire Weather Index before you light a fire</h2>
<p class="lead">Newfoundland and Labrador publishes a Fire Weather Index so you can see current fire risk. Check it before lighting any outdoor fire.</p>
<p>The committee noted on June 3, 2026 that suitable fire warnings and cautions would be placed on this website. In 2025, the province’s forest-fire and flood damage was part of the committee’s reason for increasing the emergency contingency fund.</p>
<p><a class="btn btn-primary" href="https://www.gov.nl.ca/ffa/ers/forest-fire-contact-information/" target="_blank" rel="noopener">Forest fire contact information {ic('ext')}</a></p></div></div></div></section>

<section class="section" id="plans"><div class="wrap"><div class="section-head"><div><p class="eyebrow">Emergency plans</p><h2>Plans and agreements</h2><p>Know your exit route and who responds. These are the official documents.</p></div></div>
{doclist([doc('Forest Fire Exit Plan (map)', A+'2020/10/map_deer_park_fire_exit_plan.pdf', 'PDF', 'Emergency access and exit routes'),
 doc('Deer Park–Vineland Road Emergency Management Plan', A+'2020/10/emergency_plan.pdf', 'PDF', 'DP/VR Emergency Management Plan'),
 doc('Holyrood Fire Service Agreement', A+'2020/10/memo_fire_protection_holyrood_and_lsdc_may_27_2015.pdf', 'PDF', 'Town of Holyrood fire and emergency services (memo, May 27, 2015)')])}
<div class="cols-2" style="margin-top:1.2rem"><article class="card"><h3>Emergency access in progress</h3><p style="margin:0">The April 19, 2026 minutes record that attention to the “Prison Camp fire road” is warranted, and that contacting a local contact about improving it for emergency egress would be prudent. The Emergency Procedures Plan update is to be presented at a future meeting.</p></article>
<article class="card"><h3>Civic numbering for 911</h3><p style="margin:0">A project to improve civic addressing for emergency responders was reported at about the 90% point in April 2026, with small but critical changes still needed.</p></article></div></div></section>

<section class="section tight band-sun" id="road"><div class="wrap"><div class="callout"><span>{ic('alert')}</span><div><h3>On the road</h3><p>Roads are “use at your own risk,” with a <strong>30 km/h</strong> limit and <strong>no ice control</strong>. Watch for ATVs and snowmobiles year-round. <a href="roads.html#safety">Road safety details</a> · <a href="contact.html#links">Government ATV regulations</a></p></div></div></div></section>''')

# CONTACT -------------------------------------------------
pages['contact.html'] = page('contact.html', 'Contact — Deer Park–Vineland Road', 'Contact the Deer Park–Vineland Road LSD committee or report an issue.', f'''
{banner('Contact','Reach the committee, report an issue, or find the right agency.','contact-hero.jpg','Contact details as published on the existing site, Aug 2026','Contact')}
<section class="section" id="report"><div class="wrap"><div class="split" style="align-items:start">
<div><p class="eyebrow">Report an issue</p><h2>Tell the committee what you’ve seen</h2><p class="lead">An empty sandbox, a hazard on the road, or a concern about speeding — the committee wants to hear it.</p>
<div class="cols-2"><article class="card"><h3>General inquiries</h3><p style="margin:0">530 Salmonier Line<br>Holyrood, NL A0A 2R0</p><p style="margin:.6rem 0 0"><a href="mailto:{EMAIL}">{ic('mail')} {EMAIL}</a></p></article>
<article class="card"><h3>Road-fee e-transfers</h3><p style="margin:0"><a href="mailto:{ETRANSFER}">{ic('mail')} {ETRANSFER}</a></p></article></div></div>
<div class="card" style="padding:1.6rem"><form data-demo novalidate><div class="field"><label for="r-type">What is this about?</label><select id="r-type" required><option value="">Choose one…</option><option>Sandbox needs refilling</option><option>Road hazard or condition</option><option>Speeding or suspicious activity</option><option>Fees or payment</option><option>General question</option></select></div>
<div class="field"><label for="r-name">Your name</label><input id="r-name" type="text" autocomplete="name" required></div>
<div class="field"><label for="r-email">Email</label><input id="r-email" type="email" autocomplete="email" required></div>
<div class="field"><label for="r-msg">Details (where on the road?)</label><textarea id="r-msg" required></textarea></div>
<button class="btn btn-primary" type="submit">Send to the committee</button>
<p class="hint"><span class="proto">Prototype</span>Messages aren’t sent yet. For anything urgent, email the committee directly. For emergencies call 911.</p></form>
<div class="form-ok" role="status">{ic('checkc')}<div><p><strong>Thanks — message ready to send.</strong></p><p>In the live site this would go to the committee and you’d receive a confirmation.</p><p><button class="btn btn-ghost btn-sm" type="button" data-reset>Send another</button></p></div></div></div></div></div></section>

<section class="section band-soft" id="committee"><div class="wrap"><div class="section-head"><div><p class="eyebrow">Committee members</p><h2>Contact a committee member</h2></div></div><div class="people">{''.join(person(*m) for m in MEMBERS)}</div></div></section>

<section class="section tight" id="rcmp"><div class="wrap"><div class="card" style="border-left:8px solid var(--green-700)"><h3>RCMP &amp; cabin owners communication strategy</h3><p>Report speeding or suspicious activity to:</p><p style="margin:0"><strong>Holyrood RCMP:</strong> <a href="tel:7092293892">(709) 229-3892</a> &nbsp;·&nbsp; <strong>Crime Stoppers:</strong> <a href="tel:18002223892">1-800-222-3892</a> &nbsp;·&nbsp; <strong>Email:</strong> <a href="mailto:holyroodcabins@gmail.com">holyroodcabins@gmail.com</a></p></div></div></section>

<section class="section tight" id="links"><div class="wrap"><h2>Useful links</h2><div class="cols-3">
<a class="tile" href="https://www.gov.nl.ca/ti/roads/cameras/" target="_blank" rel="noopener"><span class="ico">{ic('map')}</span><strong>NL road cameras</strong><span class="sub">Government of Newfoundland &amp; Labrador</span><span class="go">{ic('ext')}</span></a>
<a class="tile" href="https://www.wildlife.gov.nl.ca/" target="_blank" rel="noopener"><span class="ico">{ic('shield')}</span><strong>Wildlife information &amp; ATV regulations</strong><span class="sub">NL Wildlife Division</span><span class="go">{ic('ext')}</span></a>
<a class="tile" href="https://www.gov.nl.ca/ffa/ers/forest-fire-contact-information/" target="_blank" rel="noopener"><span class="ico">{ic('flame')}</span><strong>Forest fire contacts</strong><span class="sub">Fisheries, Forestry &amp; Agriculture</span><span class="go">{ic('ext')}</span></a>
<a class="tile" href="https://www.nlcrimestoppers.com/" target="_blank" rel="noopener"><span class="ico">{ic('phone')}</span><strong>Crime Stoppers</strong><span class="sub">NL Crime Stoppers</span><span class="go">{ic('ext')}</span></a>
<a class="tile" href="https://vocm.com/" target="_blank" rel="noopener"><span class="ico">{ic('bell')}</span><strong>VOCM news</strong><span class="sub">Local news &amp; weather</span><span class="go">{ic('ext')}</span></a>
</div></div></section>''')

for fn, content in pages.items():
    with open(os.path.join(OUT, fn), 'w', encoding='utf-8') as f:
        f.write(content)
print('built', ', '.join(pages))
