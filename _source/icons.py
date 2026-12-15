"""Small inline icons. All interactive icons have a text or accessible label."""
PATHS = {
    'Email': '<rect x="2" y="4.5" width="20" height="15" rx="2"/><path d="m3 6 9 7 9-7"/>',
    'Google Scholar': '<path fill="currentColor" stroke="none" d="M12 1 0 10l4.8 4.1a7.5 7.5 0 0 1 14.4 0L24 10Z"/><circle cx="12" cy="16.25" r="5.95" stroke="none" fill="currentColor"/>',
    'GitHub': '<path stroke="none" fill="currentColor" d="M12 .7a11.6 11.6 0 0 0-3.67 22.61c.58.1.79-.25.79-.56v-2.16c-3.23.7-3.9-1.37-3.9-1.37-.53-1.35-1.3-1.7-1.3-1.7-1.05-.72.08-.71.08-.71 1.17.08 1.79 1.2 1.79 1.2 1.03 1.78 2.72 1.27 3.38.97.1-.76.4-1.27.74-1.56-2.58-.3-5.29-1.29-5.29-5.74 0-1.27.46-2.31 1.2-3.12-.12-.29-.52-1.48.12-3.08 0 0 .97-.32 3.19 1.19a11 11 0 0 1 5.8 0c2.22-1.51 3.19-1.19 3.19-1.19.64 1.6.24 2.79.12 3.08.74.81 1.2 1.85 1.2 3.12 0 4.46-2.72 5.44-5.31 5.73.42.36.79 1.07.79 2.16v3.18c0 .31.21.67.8.56A11.6 11.6 0 0 0 12 .7Z"/>',
    'LinkedIn': '<rect x="1" y="1" width="22" height="22" rx="2" fill="currentColor" stroke="none"/><path fill="var(--paper)" stroke="none" d="M4.5 9h3.2v10.4H4.5zM6.1 4a1.87 1.87 0 1 0 0 3.74A1.87 1.87 0 1 0 6.1 4M10 9h3.1v1.43c.62-1.1 1.78-1.7 3.15-1.7 3.36 0 3.99 2.18 3.99 5.03v5.64H17v-5.01c0-1.2-.03-2.75-1.68-2.75-1.68 0-2.05 1.31-2.05 2.66v5.1H10Z"/>',
    'ORCID': '<circle cx="12" cy="12" r="11.5" fill="currentColor" stroke="none"/><path stroke="var(--paper)" stroke-linecap="butt" d="M7 9v9m0-12v1.7M10.7 7h2.6a5.25 5.25 0 0 1 0 10.5h-2.6Z"/>',
    'moon': '<path d="M20.9 14A9.3 9.3 0 0 1 10 3.1 9.3 9.3 0 1 0 20.9 14Z"/>',
    'sun': '<circle cx="12" cy="12" r="4"/><path d="M12 1v2m0 18v2M1 12h2m18 0h2M4.2 4.2l1.5 1.5m12.6 12.6 1.5 1.5M4.2 19.8l1.5-1.5M18.3 5.7l1.5-1.5"/>',
    'right': '<path d="M3 12h17m-7-7 7 7-7 7"/>',
    'chevron': '<path d="m5 9 7 7 7-7"/>',
    'left': '<path d="M21 12H4m7 7-7-7 7-7"/>',
    'external': '<path d="M5 19 19 5M6 5h13v13"/>',
    'download': '<path d="M12 2v13m-5-5 5 5 5-5M3 16v5h18v-5"/>',
    'pin': '<path d="M20 10c0 5.2-8 12-8 12S4 15.2 4 10a8 8 0 1 1 16 0Z"/><circle cx="12" cy="10" r="2.6"/>',
}

def icon(name):
    return (f'<svg class="icon icon-{name.lower().replace(" ", "-")}" aria-hidden="true" '
            'viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
            f'stroke-linecap="round" stroke-linejoin="round">{PATHS[name]}</svg>')
