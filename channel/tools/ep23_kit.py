#!/usr/bin/env python3
"""Write channel/out/ep23_401k_2027.upload.json from the rendered chapters + ep23_numbers.json (run after the render)."""
import json
import os

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(HERE, 'out')
D = json.load(open(os.path.join(HERE, 'data', 'ep23_numbers.json')))
K = D['k401']
chap = open(os.path.join(OUT, 'ep23_chapters.txt')).read().strip().splitlines()
chap = ['0:00 Every stock market year since 1928'] + [c for c in chap if not c.startswith('0:00')]
H = D['hold']

desc = f"""What will your 401(k) do in 2027? Nobody knows, so this video doesn't guess. Instead, we drop all 98 calendar years of the S&P 500 (1928-2025) onto one board and read what a normal year really looks like: up in {D['up']} of {D['n_years']} years, a 10%+ dip inside most of them, and one real account followed straight through 2008.

{chr(10).join(chap)}

The numbers (S&P 500 price index, calendar year close to close, unless marked):
- Up in {D['up']} of {D['n_years']} years (1928-2025), down in {D['down']}, and 1947 ended exactly flat (15.30 to 15.30). Since 1950: up in {D['since1950']['up']} of {D['since1950']['years']}
- Average year: up {D['mean']:.1f}%. Median (middle) year: up {D['median']:.1f}%. Only 6 years ended within 2 points of the average (1959, 1965, 1968, 1993, 2004, 2016). Busiest bucket: up 10-20% (24 years)
- Up more than 20%: {len(D['over20'])} years. Down more than 20%: only 6 (1930, 1931, 1937, 1974, 2002, 2008). Worst: 1931, -47.1%; 2008, -38.5%. Best: 1954, up 45.0%
- Of the 31 down years: 11 lost less than 10%, 14 lost 10-20%, 6 lost more than 20%
- After an up year, the next year rose {D['after_up']['up']} of {D['after_up']['n']} times; after a down year, {D['after_down']['up']} of {D['after_down']['n']} times
- Down-year streaks: 1929-32 (4 years, the longest), 1939-41, 1973-74, 2000-02
- The dip inside the year (lowest close vs. the highest close so far that year): median {abs(D['dip_median']):.1f}%; {D['years_dip10']} of 98 years had a 10%+ dip, including {len(D['up_with_dip10'])} of the {D['up']} up years. 2025 fell 18.9% (Feb 19 to Apr 8) and still ended up 16.4%
- 2026: record close Oct 6 ({D['hi2026'][1]:,.2f}); 11.6% below it on Nov 20; up {D['ytd2026']['latest'][2]:.1f}% for the year through December 10, 2026 (latest close in our data)
- Every n-year stretch that ended up (price only): 1 year {H['1']['positive']} of {H['1']['windows']}, 5 years {H['5']['positive']} of {H['5']['windows']}, 10 years {H['10']['positive']} of {H['10']['windows']}, 15 years {H['15']['positive']} of {H['15']['windows']}, 20 years {H['20']['positive']} of {H['20']['windows']}. Worst 20 years: 1929-1948, -37.6% before dividends
- With dividends (S&P 500 Total Return index), 1989-2025: {D['tr_up']} of {D['tr_n']} years up; dividends added about {D['tr_minus_price_avg']:.1f} points a year on average
- Maya (a made-up saver, real index): $10,000 on Jan 2, 2008 plus $500 on the first trading day of every month, total return index, no fees, taxes or employer match. Dec 31, 2008: ${K['eoy2008'][1]:,.0f} worth vs ${K['eoy2008'][2]:,.0f} put in. Mar 9, 2009: ${K['worst'][1]:,.0f} vs ${K['worst'][2]:,.0f}. Back above everything put in on Mar 11, 2010. Nov 23, 2026: ${K['end'][1]:,.0f} vs ${K['end'][2]:,.0f} put in
- $500 at the start of 2008 grew to about ${D['dca']['jan2008_500']:,.0f} by Nov 23, 2026; $500 in March 2009 (about 2x the shares) grew to about ${D['dca']['mar2009_500']:,.0f}
One path and one start date are an example, not a forecast. Past returns don't tell you what 2027 will do.

Sources:
- S&P 500 index (^GSPC) daily closes since 1927, Yahoo Finance: https://finance.yahoo.com/quote/%5EGSPC/history/
- S&P 500 Total Return index (^SP500TR), Yahoo Finance: https://finance.yahoo.com/quote/%5ESP500TR/history/
- 2026 closes through December 10, 2026: S&P Dow Jones Indices via FRED, series SP500: https://fred.stlouisfed.org/series/SP500
Every number is recomputed from these files in our open script (fetch_ep23.py).

Which year did you start investing? Find your ball on the board and tell me in the comments.

Watch next: https://youtu.be/jV7Ze5Z9sE0
Full series: https://www.youtube.com/playlist?list=PLNhbrEuBC-7M

This video is for education only and is not financial advice.
Original script and animation. Narrated with an AI voice."""

kit = {
    'video': 'channel/out/ep23_401k_2027.mp4',
    'title': 'Your 401(k) in 2027? What 98 Years Say',
    'title_alt': 'Stock Market 2027: What 98 Years of Data Say',
    'description': desc,
    'tags': ['stock market 2027', '401k 2027', 'stock market history', 'stock market outlook 2027', 'S&P 500 history',
             'S&P 500 returns by year', 'will the stock market go up in 2027', 'how often does the stock market go up',
             'stock market down years', '401k explained', 'index funds', 'dollar cost averaging', 'coin theory',
             'money explained'],
    'categoryId': 27,
    'thumbnail': 'channel/out/thumbs/ep23_401k_2027_A.jpg',
    'captions': 'channel/out/ep23_401k_2027.en.srt',
    'privacy': 'private',
    'madeForKids': False,
    'syntheticMedia': True,
    'custom_time': True,  # the channel's long slot is 4:30 PM ET now; qa.py still assumes 2 PM
    'language': 'en',
    'thumb_bets': {k: f'channel/out/thumbs/ep23_401k_2027_{k}.jpg' for k in 'ABC'},
    'thumb_live': 'channel/out/thumbs/ep23_401k_2027_A.jpg',
}
assert len(desc) < 5000, len(desc)
assert desc.endswith('This video is for education only and is not financial advice.\n'
                     'Original script and animation. Narrated with an AI voice.')
json.dump(kit, open(os.path.join(OUT, 'ep23_401k_2027.upload.json'), 'w'), indent=1, ensure_ascii=False)
print(len(desc), 'chars')
print(desc[:600])
