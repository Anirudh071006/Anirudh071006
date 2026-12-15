"""Generate an SVG from GitHub's contribution calendar (standard library only)."""
import json
import math
import os
import urllib.request
from pathlib import Path
from xml.sax.saxutils import escape


def fetch_calendar(login, token):
    query = '''query($login: String!) {
      user(login: $login) { contributionsCollection { contributionCalendar {
        totalContributions weeks { contributionDays { date weekday contributionCount contributionLevel } }
      } } }
    }'''
    req = urllib.request.Request('https://api.github.com/graphql',
        data=json.dumps({'query': query, 'variables': {'login': login}}).encode(),
        headers={'Authorization': 'Bearer ' + token, 'Content-Type': 'application/json',
                 'User-Agent': 'anirudh-profile-artwork'})
    with urllib.request.urlopen(req, timeout=30) as response:
        result = json.load(response)
    if result.get('errors'):
        raise RuntimeError(str(result['errors']))
    return result['data']['user']['contributionsCollection']['contributionCalendar']


def render(calendar):
    palette = {'NONE': '#21262d', 'FIRST_QUARTILE': '#532831', 'SECOND_QUARTILE': '#86323f',
               'THIRD_QUARTILE': '#c04354', 'FOURTH_QUARTILE': '#ff6979'}
    weeks = calendar['weeks']
    width = max(820, 35 + 14 * len(weeks))
    end = 24 + 14 * max(0, len(weeks) - 1)
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} 190" width="{width}" height="190" role="img" aria-label="Anirudh contribution web">',
             '<rect width="100%" height="100%" rx="12" fill="#0d1117"/>',
             '<text x="24" y="25" font-family="monospace" font-size="16" font-weight="bold" fill="#f0f6fc">ANIRUDH / CONTRIBUTION WEB</text>',
             f'<text x="24" y="44" font-family="monospace" font-size="10" fill="#aab0b9">{calendar["totalContributions"]} visible contributions in the past year</text>']
    for col, week in enumerate(weeks):
        for day in week['contributionDays']:
            x, y = 24 + col * 14, 55 + day['weekday'] * 14
            title = escape(f"{day['date']}: {day['contributionCount']} contributions")
            color = palette[day['contributionLevel']]
            parts.append(f'<rect x="{x}" y="{y}" width="11" height="11" rx="2" fill="{color}"><title>{title}</title></rect>')
    cx, cy = width - 60, 18
    parts.append('<g stroke="#8b949e" stroke-width="0.65" fill="none" opacity="0.6">')
    for i in range(10):
        a = i * math.tau / 10
        parts.append(f'<path d="M{cx} {cy} L{cx+44*math.cos(a):.1f} {cy+44*math.sin(a):.1f}"/>')
    for r in (11, 22, 33, 44):
        points = ' '.join(f'{cx+r*math.cos(i*math.tau/10):.1f},{cy+r*math.sin(i*math.tau/10):.1f}' for i in range(10))
        parts.append(f'<polygon points="{points}"/>')
    parts.append('</g>')
    # The spider crawls along a silk thread below the calendar; cells stay accurate.
    parts += [f'<path d="M24 164 H{end}" stroke="#41464e" stroke-width="1" stroke-dasharray="3 4"/>',
              '<g transform="translate(24 164)">', '<g>',
              f'<animateTransform attributeName="transform" type="translate" values="0 0;{end-24} 0;0 0" dur="24s" repeatCount="indefinite"/>',
              '<g fill="none" stroke="#f0f6fc" stroke-width="1.1" stroke-linecap="round">'
              '<path d="M-2 -3L-7 -7L-5 -10 M-3 -1L-9 -3L-12 -6 M-3 2L-9 5L-11 9 M-2 4L-6 8L-4 11 M2 -3L7 -7L5 -10 M3 -1L9 -3L12 -6 M3 2L9 5L11 9 M2 4L6 8L4 11"/>'
              '</g><ellipse cy="-2" rx="2.8" ry="3.5" fill="#f0f6fc"/><ellipse cy="3" rx="3.5" ry="4.5" fill="#f0f6fc"/></g></g>',
              '<text x="24" y="183" font-family="monospace" font-size="9" fill="#8b949e">Every contribution adds a thread to the web.</text>', '</svg>']
    return '\n'.join(parts) + '\n'


if __name__ == '__main__':
    token = os.environ.get('GH_TOKEN') or os.environ.get('GITHUB_TOKEN')
    if not token:
        raise SystemExit('GH_TOKEN is required; no contribution data was generated.')
    login = os.environ.get('GITHUB_REPOSITORY_OWNER', 'Anirudh071006')
    svg = render(fetch_calendar(login, token))
    Path(__file__).resolve().parent.parent.joinpath('contribution-web.svg').write_text(svg, encoding='utf-8')
    print('Generated contribution-web.svg')
