#!/usr/bin/env python3
"""Builds the sennit.app pages from one template and two string tables.

    python3 build.py

Writes index.html (English), de/index.html (German), the guides under
/guides/ (from guides.py), the Sennit Pro thank-you pages, the redirect pages and sitemap.xml. Edit the strings below, run it,
commit the output: GitHub Pages serves the repository as it is, there is no
build step on the server.
"""

import datetime
import html
import re
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = 'https://sennit.app'
APP_STORE = 'https://apps.apple.com/app/sennit-messenger/id6804951341'
PLAY = 'https://play.google.com/store/apps/details?id=com.bostrot.weft'
GITHUB = 'https://github.com/bostrot/sennit'
RELEASES = 'https://github.com/bostrot/sennit/releases/latest'
LEGAL = 'https://erictrenkel.com/apps/sennit/'
PRIVACY = LEGAL + 'privacy.html'
TERMS = LEGAL + 'terms.html'
IMPRINT = 'https://erictrenkel.com/imprint.html'
MATRIX_ROOM = 'https://matrix.to/#/#sennit:matrix.aachen.dev'
MASTODON = 'https://mastodon.social/@bostrot_dev'
BLUESKY = 'https://bsky.app/profile/bostrot.com'
# The "as seen on" badge opensourcealternatives.to asks for on free listings,
# their snippet unchanged except for the size.
OSA_BADGE = ('<p class="osa"><a href="https://www.opensourcealternatives.to"><img '
             'src="https://www.opensourcealternatives.to/badge-osa.svg" '
             'alt="As seen on Open Source Alternatives" width="216" height="16"></a></p>')

# Plausible on analytics.bostrot.com, site "website.sennit.app": the website's
# own site, apart from the app's "sennit.app". Cookieless; the script sets
# its domain and the outbound-link and file-download tracking. Clicks on
# links with a plausible-event-name class count as goals.
ANALYTICS = '''<script async src="https://analytics.bostrot.com/js/pa-eCix7dilxrqQ80bx3yn-F.js"></script>
<script>
  window.plausible=window.plausible||function(){(plausible.q=plausible.q||[]).push(arguments)},plausible.init=plausible.init||function(i){plausible.o=i||{}};
  plausible.init()
</script>'''


def goal(name):
    return 'plausible-event-name=' + name.replace(' ', '+')

NETWORKS = [
    ('WhatsApp', '#25D366'), ('Signal', '#3A76F0'), ('Telegram', '#2AABEE'),
    ('Instagram', '#E1306C'), ('Messenger', '#0084FF'), ('LinkedIn', '#0A66C2'),
    ('Discord', '#5865F2'), ('Slack', '#611F69'), ('Google Messages', '#1B72E8'),
    ('Bluesky', '#0085FF'), ('Mattermost', '#1C58D9'),
    ('SMS', '#B0742A'), ('Matrix', '#0DBD8B'),
]

# Feature icons: 24x24 strokes, drawn here so the page loads no icon font.
ICONS = {
    'inbox': '<path d="M3 13h5l2 3h4l2-3h5"/><path d="M5 5h14l2 8v6H3v-6z"/>',
    'merge': '<path d="M6 3v6a6 6 0 0 0 6 6h0a6 6 0 0 1 6 6"/><path d="M18 3v6a6 6 0 0 1-6 6"/><circle cx="12" cy="15" r="1"/>',
    'ai': '<path d="M12 3l1.8 4.6L18 9.5l-4.2 1.9L12 16l-1.8-4.6L6 9.5l4.2-1.9z"/><path d="M19 15l.8 2.2L22 18l-2.2.8L19 21l-.8-2.2L16 18l2.2-.8z"/>',
    'lock': '<rect x="4" y="10" width="16" height="11" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/>',
    'bell': '<path d="M6 16V11a6 6 0 0 1 12 0v5l2 2H4z"/><path d="M10 21h4"/>',
    'poll': '<path d="M5 20V10M12 20V4M19 20v-7"/>',
    'broadcast': '<path d="M4 11v2a1 1 0 0 0 1 1h2l5 4V6L7 10H5a1 1 0 0 0-1 1z"/><path d="M16 9a4 4 0 0 1 0 6M19 6a8 8 0 0 1 0 12"/>',
    'devices': '<rect x="2" y="4" width="14" height="10" rx="1.5"/><path d="M6 18h6"/><rect x="17" y="8" width="5" height="12" rx="1.2"/>',
}

STRINGS = {
    'en': {
        'path': '/',
        'title': 'Sennit – all your chats in one app, with an assistant',
        'description': 'WhatsApp, Signal, Telegram and more in one inbox, with an assistant that keeps a to-do list from your chats. Open source, on your own Matrix server or ours.',
        'skip': 'Skip to content',
        'nav_features': 'Features', 'nav_privacy': 'Privacy', 'nav_download': 'Download',
        'tagline': 'All your chats in one app, with an assistant that keeps track.',
        'lines': [
            'WhatsApp, Signal, Telegram and more in one inbox. Someone who writes to you on three of them can be one chat.',
            'The assistant keeps a to-do list from your chats, turns voice messages into text and suggests replies.',
            'You choose where it runs: your own Matrix server and bridges, or our community server.',
        ],
        # (section it leads to, who it is for, second line, link)
        'entries': [
            ('own-server', 'I run Matrix with bridges', 'Sign in with the account you have. Sennit looks for the bridges on your server. Chatting is free.', 'Use my own server'),
            ('start', 'I want an assistant for my chats', 'Create an account on our free community server and connect your first messenger. The assistant is part of Sennit Pro and uses the AI you pick.', 'Start without a server'),
        ],
        'server_note': 'Open source. On our community server the bridges have to read your messages to pass them on, so technically we could too. We don’t.',
        'server_note_link': 'What that means',
        # The small card on the phone picture. Invented names.
        'todo_title': 'From your chats',
        'todos': [
            ('Tell Nora which cake to order', 'Nora · today'),
            ('Look for the tent for Ida', 'Ida · Friday'),
        ],
        'desktop_link': 'Desktop downloads',
        'shot_alt': 'Sennit inbox with chats from WhatsApp, Signal and Telegram',
        'video_title': 'See it in 58 seconds',
        'video_note': 'Demo data, real app. The voice-over is AI-generated. The end-to-end encryption in the video is for chats between Matrix users; bridges have to read messages to pass them on.',
        'video_fallback': 'Your browser cannot play this video.',
        'networks_title': 'Bring the networks you already use',
        'networks_note': 'Other messengers connect through a bridge, on our community server or on your own. You connect each one in Sennit, with a code or by signing in. Some need a second screen for that.',
        'features_title': 'Everything in one place',
        'features': [
            ('inbox', 'One inbox via Matrix bridges', 'WhatsApp, Signal, Telegram, Instagram, LinkedIn and more, sorted into one list, with a rail to filter by network.'),
            ('merge', 'Merged contacts', 'The same person on three networks becomes one chat. Every bubble keeps its badge, so you know where a reply goes.'),
            ('ai', 'AI replies and drafts', 'Reply suggestions and drafts that sound like you, from a model on your device or your own OpenAI-compatible endpoint.'),
            ('lock', 'Private by design', 'No ads, no tracking. No account with us required: bring your own Matrix server and local AI. Our community server and Sennit AI are optional.'),
            ('bell', 'Reminders and scheduling', 'Remind yourself about a message, or schedule one to go out later.'),
            ('poll', 'Polls and any emoji', 'Ask the group with a poll and react with any emoji, synced across your devices.'),
            ('broadcast', 'Broadcast lists', 'Send one message to a saved list of chats, each delivered on its own.'),
            ('devices', 'Desktop, mobile and web', 'Android, iOS, macOS, Windows and Linux, plus Sennit Web: your chats in any browser, served from your phone.'),
        ],
        'showcase_title': 'Made for big screens, too',
        'showcase_text': 'Two panes, right-click menus, hover actions and keyboard shortcuts on the desktop. The same chats, the same merged threads.',
        'desktop_alt': 'Sennit on the desktop: the inbox next to a merged chat with Anna across WhatsApp, Signal and Telegram',
        'privacy_title': 'You choose where your chats run.',
        'privacy_points': [
            'Sennit is the client. Messages live on the Matrix homeserver you choose: your own, or our optional community server.',
            'Chats between Matrix users can be end-to-end encrypted, with device verification, cross-signing and key backup. A bridge to another messenger has to read messages to pass them on, so whoever runs the server can read bridged chats.',
            'Voice transcription, semantic search and AI can run entirely on your device.',
            'No analytics in the app unless you opt in. No ads, no tracking.',
            'This website counts visits with Plausible, hosted by us in the EU: no cookies, no personal data.',
            'Open source under AGPL-3.0. Read it, build it, host it.',
        ],
        'media_title': 'Media on the Sennit community server',
        'media_text': 'To keep the server fast and free, we no longer keep copies of photos, videos and files forever. Bridged chats (WhatsApp, Telegram, Signal …) now load media straight from the original network when you open it, like WhatsApp does. Files sent in encrypted chats and files you upload from Sennit are kept for **30 days**. After that, older media may no longer be shown. Messages themselves stay. Save anything you want to keep to your device.',
        'how_title': 'How it works',
        'own_title': 'With your own server',
        'own': [
            ('Install Sennit', 'From the App Store or Google Play, or the desktop app from GitHub.'),
            ('Sign in with your account', 'On the sign-in screen, choose “Change server” and enter the address of your Matrix server.'),
            ('Check your bridges', '“Settings → Messengers” shows the bridges Sennit found. You can also add one by its address.'),
        ],
        'own_link': 'No server yet? Set up your own with Docker',
        'start_title': 'Without a server',
        'start': [
            ('Install Sennit and create an account', 'Our free community server is already filled in. Pick a user name and a password.'),
            ('Connect your first messenger', 'Open “Settings → Messengers” and select “Connect”. Sennit shows you each step: a code or a sign-in. Some need a second screen.'),
            ('Pick the AI for your assistant', 'Under “Settings → AI”: a model on your device, your own server or Sennit AI, our optional service in the EU. The assistant is part of Sennit Pro.'),
            ('Turn on the to-do list', 'Open the to-do list from the inbox menu and switch on “Keep the list with AI” in its settings.'),
        ],
        # Shown in step 2, before the first connection.
        'terms_note': 'Some messengers don’t allow connections like this in their terms. Accounts are rarely blocked, but it can happen.',
        'start_link': 'Step-by-step guide',
        'pro_title': 'Free to message. Pro if you want the extras.',
        'pro_text': 'Every network, merged chats, calls, SMS, search and backups are free. Sennit Pro is a one-time purchase, no subscription, for AI replies, semantic search, voice transcription, the MCP server and the smart-home integrations. A licence key for the downloaded builds works on up to five of your devices at a time. Building from source gets you everything.',
        'download_title': 'Get Sennit',
        'phones': 'Phones and tablets',
        'desktop': 'Desktop',
        'mac': 'macOS with Homebrew',
        'other_desktop': 'Windows, Linux and macOS builds are on every GitHub release.',
        'releases': 'GitHub releases',
        'source': 'Source code',
        'room': 'Say hi in our Matrix room',
        'copy': 'Copy',
        'copied': 'Copied',
        'privacy': 'Privacy policy', 'terms': 'Terms', 'imprint': 'Imprint', 'support': 'Support',
        'license': 'Open source under AGPL-3.0',
        'press': 'Press kit',
        'guides': 'Guides',
        'lang_other': ('de', '/de/', 'Deutsch'),
        'badge_apple': 'Download on the App Store', 'badge_play': 'Get it on Google Play',
    },
    'de': {
        'path': '/de/',
        'title': 'Sennit – alle Chats in einer App, mit einem Assistenten',
        'description': 'WhatsApp, Signal, Telegram und mehr in einem Posteingang, mit einem Assistenten, der eine To-do-Liste aus deinen Chats führt. Open Source, auf deinem Matrix-Server oder unserem.',
        'skip': 'Zum Inhalt springen',
        'nav_features': 'Funktionen', 'nav_privacy': 'Datenschutz', 'nav_download': 'Download',
        'tagline': 'Alle Chats in einer App, mit einem Assistenten, der den Überblick behält.',
        'lines': [
            'WhatsApp, Signal, Telegram und mehr in einem Posteingang. Wer dir über drei davon schreibt, kann ein einziger Chat sein.',
            'Der Assistent führt eine To-do-Liste aus deinen Chats, macht Sprachnachrichten zu Text und schlägt Antworten vor.',
            'Du entscheidest, wo es läuft: auf deinem Matrix-Server mit deinen Bridges oder auf unserem Community-Server.',
        ],
        # (section it leads to, who it is for, second line, link)
        'entries': [
            ('own-server', 'Ich habe Matrix mit Bridges', 'Melde dich mit deinem Konto an. Sennit sucht die Bridges auf deinem Server. Chatten ist kostenlos.', 'Mit meinem Server'),
            ('start', 'Ich will einen Assistenten für meine Chats', 'Leg ein Konto auf unserem kostenlosen Community-Server an und verbinde deinen ersten Messenger. Der Assistent gehört zu Sennit Pro und nutzt die KI, die du wählst.', 'Ohne Server starten'),
        ],
        'server_note': 'Open Source. Auf unserem Community-Server müssen die Bridges deine Nachrichten lesen, um sie weiterzugeben. Technisch könnten wir das also auch. Wir tun es nicht.',
        'server_note_link': 'Was das heißt',
        # The small card on the phone picture. Invented names.
        'todo_title': 'Aus deinen Chats',
        'todos': [
            ('Nora sagen, welche Torte', 'Nora · heute'),
            ('Das Zelt für Ida suchen', 'Ida · Freitag'),
        ],
        'desktop_link': 'Für den Desktop',
        'shot_alt': 'Sennit-Posteingang mit Chats aus WhatsApp, Signal und Telegram',
        'video_title': 'In 58 Sekunden erklärt',
        'video_note': 'Echte App, Demodaten. Die Stimme ist KI-generiert. Video auf Englisch. Die Ende-zu-Ende-Verschlüsselung im Video gilt für Chats zwischen Matrix-Nutzern; Bridges müssen Nachrichten lesen, um sie weiterzugeben.',
        'video_fallback': 'Dein Browser kann dieses Video nicht abspielen.',
        'networks_title': 'Bring die Netzwerke mit, die du schon nutzt',
        'networks_note': 'Andere Messenger verbinden sich über eine Bridge, auf unserem Community-Server oder auf deinem eigenen. Du verbindest jeden in Sennit, mit einem Code oder per Anmeldung. Manche brauchen dafür einen zweiten Bildschirm.',
        'features_title': 'Alles an einem Ort',
        'features': [
            ('inbox', 'Ein Posteingang über Matrix-Bridges', 'WhatsApp, Signal, Telegram, Instagram, LinkedIn und mehr in einer Liste, mit einer Leiste zum Filtern nach Netzwerk.'),
            ('merge', 'Zusammengeführte Kontakte', 'Dieselbe Person in drei Netzwerken wird ein Chat. Jede Nachricht behält ihr Abzeichen, damit du weißt, wohin deine Antwort geht.'),
            ('ai', 'KI-Antworten und Entwürfe', 'Antwortvorschläge und Entwürfe, die nach dir klingen, von einem Modell auf deinem Gerät oder deinem eigenen OpenAI-kompatiblen Endpunkt.'),
            ('lock', 'Privat von Grund auf', 'Keine Werbung, kein Tracking. Kein Konto bei uns nötig: Bring deinen eigenen Matrix-Server und lokale KI mit. Unser Community-Server und Sennit AI sind optional.'),
            ('bell', 'Erinnerungen und Planen', 'Lass dich an eine Nachricht erinnern oder plane eine für später.'),
            ('poll', 'Umfragen und jedes Emoji', 'Frag die Gruppe per Umfrage und reagiere mit jedem Emoji, synchron auf all deinen Geräten.'),
            ('broadcast', 'Broadcast-Listen', 'Eine Nachricht an eine gespeicherte Liste von Chats, jede einzeln zugestellt.'),
            ('devices', 'Desktop, Handy und Web', 'Android, iOS, macOS, Windows und Linux, dazu Sennit Web: deine Chats in jedem Browser, direkt vom Handy.'),
        ],
        'showcase_title': 'Auch für große Bildschirme',
        'showcase_text': 'Zwei Spalten, Rechtsklick-Menüs, Hover-Aktionen und Tastenkürzel auf dem Desktop. Dieselben Chats, dieselben zusammengeführten Verläufe.',
        'desktop_alt': 'Sennit auf dem Desktop: der Posteingang neben einem zusammengeführten Chat mit Anna über WhatsApp, Signal und Telegram',
        'privacy_title': 'Du wählst, wo deine Chats laufen.',
        'privacy_points': [
            'Sennit ist der Client. Nachrichten liegen auf dem Matrix-Homeserver deiner Wahl: deinem eigenen oder unserem optionalen Community-Server.',
            'Chats zwischen Matrix-Nutzern können Ende-zu-Ende-verschlüsselt sein, mit Geräteverifizierung, Cross-Signing und Schlüssel-Backup. Eine Bridge zu einem anderen Messenger muss Nachrichten lesen, um sie weiterzugeben. Wer den Server betreibt, kann verbundene Chats also lesen.',
            'Sprach-Transkription, semantische Suche und KI können komplett auf deinem Gerät laufen.',
            'Keine Statistik in der App ohne deine Zustimmung. Keine Werbung, kein Tracking.',
            'Diese Website zählt Besuche mit Plausible, von uns in der EU gehostet: keine Cookies, keine personenbezogenen Daten.',
            'Open Source unter AGPL-3.0. Lesen, bauen, selbst hosten.',
        ],
        'media_title': 'Medien auf dem Sennit-Community-Server',
        'media_text': 'Damit der Server schnell und kostenlos bleibt, speichern wir Fotos, Videos und Dateien nicht mehr dauerhaft. In verbundenen Chats (WhatsApp, Telegram, Signal …) werden Medien jetzt beim Öffnen direkt aus dem ursprünglichen Netzwerk geladen, so wie bei WhatsApp. Dateien aus verschlüsselten Chats und Dateien, die du in Sennit hochlädst, bleiben **30 Tage** gespeichert. Danach werden ältere Medien eventuell nicht mehr angezeigt. Die Nachrichten selbst bleiben erhalten. Was du behalten willst, speichere bitte auf deinem Gerät.',
        'how_title': 'So funktioniert’s',
        'own_title': 'Mit deinem Server',
        'own': [
            ('Sennit installieren', 'Aus dem App Store oder von Google Play, oder die Desktop-App von GitHub.'),
            ('Mit deinem Konto anmelden', 'Wähle auf der Anmeldeseite „Server ändern“ und gib die Adresse deines Matrix-Servers ein.'),
            ('Bridges prüfen', '„Einstellungen → Messenger“ zeigt die Bridges, die Sennit gefunden hat. Du kannst auch eine über ihre Adresse hinzufügen.'),
        ],
        'own_link': 'Noch kein Server? Mit Docker selbst einrichten (Englisch)',
        'start_title': 'Ohne Server',
        'start': [
            ('Sennit installieren und Konto anlegen', 'Unser kostenloser Community-Server ist schon eingetragen. Wähle einen Benutzernamen und ein Passwort.'),
            ('Ersten Messenger verbinden', 'Öffne „Einstellungen → Messenger“ und wähle „Verbinden“. Sennit zeigt dir jeden Schritt: ein Code oder eine Anmeldung. Manche brauchen einen zweiten Bildschirm.'),
            ('KI für deinen Assistenten wählen', 'Unter „Einstellungen → KI“: ein Modell auf deinem Gerät, dein eigener Server oder Sennit AI, unser optionaler Dienst in der EU. Der Assistent gehört zu Sennit Pro.'),
            ('To-do-Liste einschalten', 'Öffne die To-do-Liste über das Menü im Posteingang und schalte in ihren Einstellungen „Liste per KI pflegen“ ein.'),
        ],
        # Shown in step 2, before the first connection.
        'terms_note': 'Manche Messenger erlauben solche Verbindungen in ihren Bedingungen nicht. Konten werden selten gesperrt, aber es kann passieren.',
        'start_link': 'Schritt-für-Schritt-Anleitung (Englisch)',
        'pro_title': 'Kostenlos schreiben. Pro für die Extras.',
        'pro_text': 'Alle Netzwerke, zusammengeführte Chats, Anrufe, SMS, Suche und Backups sind kostenlos. Sennit Pro ist ein einmaliger Kauf ohne Abo, für KI-Antworten, semantische Suche, Sprach-Transkription, den MCP-Server und die Smart-Home-Integrationen. Ein Lizenzschlüssel für die heruntergeladenen Builds gilt auf bis zu fünf deiner Geräte gleichzeitig. Wer aus dem Quellcode baut, bekommt alles.',
        'download_title': 'Sennit holen',
        'phones': 'Smartphones und Tablets',
        'desktop': 'Desktop',
        'mac': 'macOS mit Homebrew',
        'other_desktop': 'Builds für Windows, Linux und macOS liegen jedem GitHub-Release bei.',
        'releases': 'GitHub-Releases',
        'source': 'Quellcode',
        'room': 'Sag Hallo in unserem Matrix-Raum',
        'copy': 'Kopieren',
        'copied': 'Kopiert',
        'privacy': 'Datenschutz', 'terms': 'Nutzungsbedingungen', 'imprint': 'Impressum', 'support': 'Support',
        'license': 'Open Source unter AGPL-3.0',
        'press': 'Presse',
        'guides': 'Anleitungen (Englisch)',
        'lang_other': ('en', '/', 'English'),
        'badge_apple': 'Laden im App Store', 'badge_play': 'Jetzt bei Google Play',
    },
}


def e(text):
    return html.escape(text, quote=True)


def strong(text):
    """Escapes [text] and turns **bold** into <strong>."""
    return re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', e(text))


def icon(name):
    return (f'<svg class="ic" viewBox="0 0 24 24" aria-hidden="true" fill="none" '
            f'stroke="currentColor" stroke-width="1.8" stroke-linecap="round" '
            f'stroke-linejoin="round">{ICONS[name]}</svg>')


def badges(s, prefix):
    return f'''<div class="badges">
        <a class="{goal('App Store click')}" href="{APP_STORE}"><img src="{prefix}assets/badge-app-store.svg" width="144" height="48" alt="{e(s['badge_apple'])}"></a>
        <a class="{goal('Play click')}" href="{PLAY}"><img src="{prefix}assets/badge-google-play.webp" width="161" height="48" alt="{e(s['badge_play'])}"></a>
      </div>'''


def page(lang):
    s = STRINGS[lang]
    p = '../' if lang != 'en' else ''
    url = SITE + s['path']
    other_lang, other_path, other_name = s['lang_other']
    features = '\n'.join(
        f'''        <li class="card">{icon(i)}<h3>{e(t)}</h3><p>{e(d)}</p></li>'''
        for i, t, d in s['features'])
    networks = '\n'.join(
        f'        <li style="--c:{c}">{e(n)}</li>' for n, c in NETWORKS)
    points = '\n'.join(f'          <li>{e(t)}</li>' for t in s['privacy_points'])
    lines = '\n'.join(f'        <li>{e(t)}</li>' for t in s['lines'])
    entries = '\n'.join(
        f'''        <a class="card entry" href="#{a}"><h2>{e(t)}</h2><p>{e(d)}</p><span>{e(l)}&nbsp;→</span></a>'''
        for a, t, d, l in s['entries'])
    todos = '\n'.join(f'          <li>{e(t)}<small>{e(d)}</small></li>' for t, d in s['todos'])
    own = '\n'.join(
        f'          <li><h4>{e(t)}</h4><p>{e(d)}</p></li>' for t, d in s['own'])
    start = '\n'.join(
        f'          <li><h4>{e(t)}</h4>'
        + (f'''<p class="note">{e(s['terms_note'])}</p>''' if i == 1 else '')
        + f'<p>{e(d)}</p></li>' for i, (t, d) in enumerate(s['start']))
    og = f"{SITE}/assets/og{'-de' if lang == 'de' else ''}.jpg"
    shot = f'{p}assets/phone-{lang}'
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(s['title'])}</title>
<meta name="description" content="{e(s['description'])}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="en" href="{SITE}/">
<link rel="alternate" hreflang="de" href="{SITE}/de/">
<link rel="alternate" hreflang="x-default" href="{SITE}/">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" content="#f7f6fd" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#110f1a" media="(prefers-color-scheme: dark)">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Sennit">
<meta property="og:title" content="{e(s['title'])}">
<meta property="og:description" content="{e(s['description'])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{og}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="{'de_DE' if lang == 'de' else 'en_US'}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(s['title'])}">
<meta name="twitter:description" content="{e(s['description'])}">
<meta name="twitter:image" content="{og}">
<meta name="apple-itunes-app" content="app-id=6804951341">
<link rel="icon" href="{p}favicon.ico" sizes="32x32">
<link rel="icon" href="{p}assets/icon-192.png" type="image/png" sizes="192x192">
<link rel="apple-touch-icon" href="{p}apple-touch-icon.png">
<link rel="stylesheet" href="{p}style.css">
<link rel="me" href="{MASTODON}">
{ANALYTICS}
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"SoftwareApplication","name":"Sennit","applicationCategory":"CommunicationApplication","operatingSystem":"Android, iOS, macOS, Windows, Linux","url":"{SITE}/","image":"{SITE}/assets/icon-512.png","offers":{{"@type":"Offer","price":"0","priceCurrency":"EUR"}},"license":"https://www.gnu.org/licenses/agpl-3.0.html","codeRepository":"{GITHUB}"}}</script>
</head>
<body>
<a class="skip" href="#main">{e(s['skip'])}</a>
<header class="top">
  <nav class="wrap nav">
    <a class="brand" href="{s['path']}"><img src="{p}assets/icon-192.png" width="32" height="32" alt="">Sennit</a>
    <ul>
      <li class="hide-s"><a href="#features">{e(s['nav_features'])}</a></li>
      <li class="hide-s"><a href="#privacy">{e(s['nav_privacy'])}</a></li>
      <li><a href="#download">{e(s['nav_download'])}</a></li>
      <li><a href="{GITHUB}" aria-label="GitHub"><svg class="gh" viewBox="0 0 16 16" aria-hidden="true"><path fill="currentColor" d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.013 8.013 0 0016 8c0-4.42-3.58-8-8-8z"/></svg></a></li>
      <li><a class="lang" href="{other_path}" hreflang="{other_lang}" lang="{other_lang}">{other_lang.upper()}</a></li>
    </ul>
  </nav>
</header>
<main id="main">
  <section class="hero wrap">
    <div class="hero-text">
      <h1>{e(s['tagline'])}</h1>
      <div class="get-s">{badges(s, p)}<p><a href="#start">{e(s['entries'][1][3])}&nbsp;→</a></p></div>
      <ul class="lines">
{lines}
      </ul>
      <div class="entries">
{entries}
      </div>
      <div class="get-l">{badges(s, p)}</div>
      <p class="small"><a href="#download">{e(s['desktop_link'])} →</a></p>
      <p class="small">{e(s['server_note'])} <a href="#privacy">{e(s['server_note_link'])}&nbsp;→</a></p>
    </div>
    <div class="hero-shot">
      <picture>
        <source srcset="{shot}-03_inbox_dark.webp" media="(prefers-color-scheme: dark)">
        <img src="{shot}-01_inbox_light.webp" width="440" height="956" alt="{e(s['shot_alt'])}" fetchpriority="high">
      </picture>
      <div class="todo" aria-hidden="true">
        <p>{e(s['todo_title'])}</p>
        <ul>
{todos}
        </ul>
      </div>
    </div>
  </section>

  <section class="video wrap" aria-labelledby="video-title">
    <h2 id="video-title">{e(s['video_title'])}</h2>
    <div class="frame">
      <video controls playsinline preload="none" poster="{p}assets/sennit-intro-poster.webp" width="1280" height="720">
        <source src="{p}assets/sennit-intro.webm" type="video/webm">
        <source src="{p}assets/sennit-intro.mp4" type="video/mp4">
        {e(s['video_fallback'])}
      </video>
    </div>
    <p class="small center">{e(s['video_note'])}</p>
  </section>

  <section class="networks wrap" aria-labelledby="net-title">
    <h2 id="net-title">{e(s['networks_title'])}</h2>
    <ul class="chips">
{networks}
    </ul>
    <p class="center muted">{e(s['networks_note'])}</p>
  </section>

  <section id="features" class="wrap" aria-labelledby="feat-title">
    <h2 id="feat-title">{e(s['features_title'])}</h2>
    <ul class="grid">
{features}
    </ul>
  </section>

  <section class="showcase wrap" aria-labelledby="show-title">
    <div class="show-text">
      <h2 id="show-title">{e(s['showcase_title'])}</h2>
      <p class="muted">{e(s['showcase_text'])}</p>
    </div>
    <picture>
      <source srcset="{p}assets/desktop-dark.webp" media="(prefers-color-scheme: dark)">
      <img class="desk" src="{p}assets/desktop-light.webp" width="1400" height="900" alt="{e(s['desktop_alt'])}" loading="lazy">
    </picture>
    <div class="phones">
      <img src="{shot}-02_chat_light.webp" width="440" height="956" alt="" loading="lazy">
      <img src="{shot}-04_chat_dark.webp" width="440" height="956" alt="" loading="lazy">
    </div>
  </section>

  <section id="privacy" class="privacy" aria-labelledby="priv-title">
    <div class="wrap two">
      <div>
        <h2 id="priv-title">{e(s['privacy_title'])}</h2>
        <ul class="checks">
{points}
        </ul>
        <p><a href="{PRIVACY}">{e(s['privacy'])} →</a></p>
      </div>
      <div class="media-note">
        <h3>{e(s['media_title'])}</h3>
        <p>{strong(s['media_text'])}</p>
      </div>
    </div>
  </section>

  <section class="how wrap" aria-labelledby="how-title">
    <h2 id="how-title">{e(s['how_title'])}</h2>
    <div class="two">
      <div id="own-server">
        <h3>{e(s['own_title'])}</h3>
        <ol class="steps">
{own}
        </ol>
        <p><a href="/guides/self-host-matrix-bridges/">{e(s['own_link'])} →</a></p>
      </div>
      <div id="start">
        <h3>{e(s['start_title'])}</h3>
        <ol class="steps">
{start}
        </ol>
        <p><a href="/guides/get-started/">{e(s['start_link'])} →</a></p>
      </div>
    </div>
  </section>

  <section class="pro wrap narrow" aria-labelledby="pro-title">
    <h2 id="pro-title">{e(s['pro_title'])}</h2>
    <p class="muted">{e(s['pro_text'])}</p>
  </section>

  <section id="download" class="download wrap" aria-labelledby="dl-title">
    <h2 id="dl-title">{e(s['download_title'])}</h2>
    <div class="dl">
      <div class="card">
        <h3>{e(s['phones'])}</h3>
        {badges(s, p)}
      </div>
      <div class="card">
        <h3>{e(s['desktop'])}</h3>
        <p class="small">{e(s['mac'])}</p>
        <div class="cmd"><code>brew install --cask bostrot/tap/sennit</code><button type="button" data-copy="brew install --cask bostrot/tap/sennit" data-event="Homebrew copy" data-done="{e(s['copied'])}">{e(s['copy'])}</button></div>
        <p class="small">{e(s['other_desktop'])}</p>
        <p class="links"><a class="btn {goal('GitHub releases download')}" href="{RELEASES}">{e(s['releases'])}</a> <a class="btn ghost" href="{GITHUB}">{e(s['source'])}</a></p>
      </div>
    </div>
    <p class="center"><a href="{MATRIX_ROOM}">{e(s['room'])} →</a></p>
  </section>
</main>
<footer class="foot">
  <div class="wrap">
    <p class="brand"><img src="{p}assets/icon-192.png" width="24" height="24" alt="">Sennit</p>
    <ul>
      <li><a href="{PRIVACY}">{e(s['privacy'])}</a></li>
      <li><a href="{TERMS}">{e(s['terms'])}</a></li>
      <li><a href="{LEGAL}">{e(s['support'])}</a></li>
      <li><a href="{IMPRINT}">{e(s['imprint'])}</a></li>
      <li><a href="{GITHUB}">GitHub</a></li>
      <li><a href="{MASTODON}" rel="me">Mastodon</a></li>
      <li><a href="{BLUESKY}">Bluesky</a></li>
      <li><a href="/guides/">{e(s['guides'])}</a></li>
      <li><a href="/press/">{e(s['press'])}</a></li>
      <li><a href="{other_path}" hreflang="{other_lang}" lang="{other_lang}">{e(other_name)}</a></li>
    </ul>
    {OSA_BADGE}
    <p class="small muted">{e(s['license'])} · © {datetime.date.today().year} Eric Trenkel</p>
  </div>
</footer>
<script>
document.querySelectorAll('[data-copy]').forEach(function (b) {{
  b.addEventListener('click', function () {{
    var label = b.textContent;
    if (b.dataset.event) plausible(b.dataset.event);
    navigator.clipboard.writeText(b.dataset.copy).then(function () {{
      b.textContent = b.dataset.done;
      setTimeout(function () {{ b.textContent = label; }}, 1500);
    }});
  }});
}});
</script>
</body>
</html>
'''


# The page Stripe sends a Sennit Pro buyer to after paying (the Payment Link's
# after-completion redirect). The key goes out by email only, never in the
# URL, so this page is the same for everyone.
LICENSE_EMAIL = 'license@bostrot.com'

THANKS = {
    'en': {
        'path': '/thanks/',
        'title': 'Thank you for buying Sennit Pro',
        'lead': 'Your licence key is on its way by email, usually within a minute.',
        'mail': 'It comes from eric@bostrot.com to the address you paid with. Nothing there? Check your spam folder.',
        'steps_title': 'How to activate',
        'steps': [
            ('Open Sennit', 'The version from the GitHub releases page or Homebrew.'),
            ('Go to Settings → Sennit Pro', 'Paste the key from the email into the licence key field.'),
            ('Press Activate', 'One key works on up to five of your devices at a time, and it never expires.'),
        ],
        'store': 'Sennit from Google Play or the App Store sells Pro in the store instead; the key is for the downloaded builds.',
        'help': 'No email after ten minutes, or a question? Write to',
        'help_tail': 'with the address you paid with.',
        'back': 'Back to Sennit',
        'download': 'Download Sennit',
        'lang_other': ('de', '/de/thanks/', 'Deutsch'),
    },
    'de': {
        'path': '/de/thanks/',
        'title': 'Danke für deinen Kauf von Sennit Pro',
        'lead': 'Dein Lizenzschlüssel ist per E-Mail unterwegs, meist innerhalb einer Minute.',
        'mail': 'Er kommt von eric@bostrot.com an die Adresse, mit der du bezahlt hast. Nichts da? Schau in den Spam-Ordner.',
        'steps_title': 'So aktivierst du ihn',
        'steps': [
            ('Sennit öffnen', 'Die Version von der GitHub-Release-Seite oder aus Homebrew.'),
            ('Einstellungen → Sennit Pro', 'Füge den Schlüssel aus der E-Mail in das Feld für den Lizenzschlüssel ein.'),
            ('Auf Aktivieren tippen', 'Ein Schlüssel gilt auf bis zu fünf deiner Geräte gleichzeitig und läuft nie ab.'),
        ],
        'store': 'Sennit aus Google Play oder dem App Store verkauft Pro direkt im Store; der Schlüssel ist für die heruntergeladenen Builds.',
        'help': 'Nach zehn Minuten keine E-Mail, oder eine Frage? Schreib an',
        'help_tail': 'mit der Adresse, mit der du bezahlt hast.',
        'back': 'Zurück zu Sennit',
        'download': 'Sennit herunterladen',
        'lang_other': ('en', '/thanks/', 'English'),
    },
}


def thanks_page(lang):
    t = THANKS[lang]
    home = STRINGS[lang]['path']
    other_lang, other_path, other_name = t['lang_other']
    steps = '\n'.join(
        f'        <li><h3>{e(a)}</h3><p>{e(b)}</p></li>' for a, b in t['steps'])
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(t['title'])} – Sennit</title>
<meta name="robots" content="noindex">
<meta name="referrer" content="no-referrer">
<meta name="color-scheme" content="light dark">
<link rel="alternate" hreflang="en" href="{SITE}/thanks/">
<link rel="alternate" hreflang="de" href="{SITE}/de/thanks/">
<link rel="icon" href="/favicon.ico" sizes="32x32">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="stylesheet" href="/style.css">
{ANALYTICS}
</head>
<body>
<header class="top">
  <nav class="wrap nav">
    <a class="brand" href="{home}"><img src="/assets/icon-192.png" width="32" height="32" alt="">Sennit</a>
    <ul>
      <li><a class="lang" href="{other_path}" hreflang="{other_lang}" lang="{other_lang}">{other_lang.upper()}</a></li>
    </ul>
  </nav>
</header>
<main id="main" class="wrap narrow" style="padding-block:64px 24px">
  <h1>{e(t['title'])}</h1>
  <p class="lead">{e(t['lead'])}</p>
  <p class="muted">{e(t['mail'])}</p>
  <h2>{e(t['steps_title'])}</h2>
  <ol class="steps">
{steps}
  </ol>
  <p class="small">{e(t['store'])}</p>
  <p class="small">{e(t['help'])} <a href="mailto:{LICENSE_EMAIL}">{LICENSE_EMAIL}</a> {e(t['help_tail'])}</p>
  <p class="links"><a class="btn" href="{home}">{e(t['back'])}</a> <a class="btn ghost" href="{RELEASES}">{e(t['download'])}</a></p>
</main>
<footer class="foot">
  <div class="wrap">
    <ul>
      <li><a href="{PRIVACY}">{e(STRINGS[lang]['privacy'])}</a></li>
      <li><a href="{IMPRINT}">{e(STRINGS[lang]['imprint'])}</a></li>
      <li><a href="{other_path}" hreflang="{other_lang}" lang="{other_lang}">{e(other_name)}</a></li>
    </ul>
  </div>
</footer>
</body>
</html>
'''


def designs_page():
    # Reachable by address only: noindex, and in no menu, sitemap or other page.
    s = STRINGS['en']
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Four designs – Sennit</title>
<meta name="robots" content="noindex">
<meta name="color-scheme" content="light dark">
<link rel="icon" href="/favicon.ico" sizes="32x32">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="stylesheet" href="/style.css">
{ANALYTICS}
</head>
<body>
<header class="top">
  <nav class="wrap nav">
    <a class="brand" href="/"><img src="/assets/icon-192.png" width="32" height="32" alt="">Sennit</a>
  </nav>
</header>
<main id="main" class="wrap" style="padding-block:64px 24px">
  <h1>Same chats. Four designs.</h1>
  <p class="lead">Classic, Clean, Bold and Now are four designs for Sennit. The look changes, your chats stay the same.</p>
  <div class="videos" style="margin-top:32px">
    <figure>
      <div class="frame"><video controls playsinline preload="none" poster="poster-horizontal.webp" width="1920" height="1080" aria-label="The four designs, landscape video"><source src="sennit-designs-horizontal.mp4" type="video/mp4">{e(s['video_fallback'])}</video></div>
      <figcaption>Landscape, 16:9</figcaption>
    </figure>
    <figure class="tall">
      <div class="frame"><video controls playsinline preload="none" poster="poster-vertical.webp" width="1080" height="1920" aria-label="The four designs, portrait video"><source src="sennit-designs-vertical.mp4" type="video/mp4">{e(s['video_fallback'])}</video></div>
      <figcaption>Portrait, 9:16</figcaption>
    </figure>
  </div>
  <p class="small" style="margin-top:28px">AI features: Sennit Pro, in-app purchase. The people and chats shown are invented.</p>
</main>
<footer class="foot">
  <div class="wrap">
    <ul>
      <li><a href="{PRIVACY}">{e(s['privacy'])}</a></li>
      <li><a href="{IMPRINT}">{e(s['imprint'])}</a></li>
    </ul>
  </div>
</footer>
</body>
</html>
'''


def redirect(target, title):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{e(title)} – Sennit</title>
<meta name="robots" content="noindex">
<link rel="canonical" href="{target}">
<meta http-equiv="refresh" content="0; url={target}">
</head>
<body><p><a href="{target}">{e(title)}</a></p></body>
</html>
'''


REDIRECTS = {
    'privacy': (PRIVACY, 'Privacy policy'),
    'terms': (TERMS, 'Sennit terms'),
    'support': (LEGAL, 'Support'),
    'imprint': (IMPRINT, 'Imprint'),
}


# The press kit at /press/: texts, screenshots, the video, logos and one zip
# with all of it. English only; German outlets get the German short text in
# the same page. The files live in press/assets/ and press/sennit-press-kit.zip
# (see README.md for how the zip is made).
MATRIX_CONTACT = '@bostrot:matrix.aachen.dev'
MATRIX_CONTACT_URL = 'https://matrix.to/#/' + MATRIX_CONTACT
PRESS_ZIP = 'sennit-press-kit.zip'

PRESS = {
    'title': 'Sennit press kit',
    'description': 'Descriptions, screenshots, the video, logos and facts about Sennit, the open-source messenger that brings your chat networks into one inbox.',
    'short': 'Sennit is an open-source messenger for Android, iOS and desktop that brings WhatsApp, Signal, Telegram and more into one inbox through Matrix bridges, which read messages to pass them on. The same person across networks becomes one chat. Chats between Matrix users can be end-to-end encrypted. Self-hostable, no ads or tracking. Messaging is free; Sennit Pro adds private AI features.',
    'long': 'Sennit is an open-source messenger that brings WhatsApp, Signal, Telegram, Instagram, LinkedIn, Discord, Google Messages, SMS and more into a single inbox. It is a Matrix client built around bridges: each network connects through a bridge on a Matrix homeserver, either one the user runs or Sennit’s optional community server, and you connect each network in the app, with a code or by signing in; some need a second screen. When the same person writes on several networks, Sennit merges them into one conversation, and every message keeps a badge that shows where it came from and where a reply goes. Sennit runs on Android, iPhone and iPad, macOS, Windows and Linux, and Sennit Web opens the same chats in any browser. Messaging, calls, merged chats, search and backups are free. Sennit Pro, a one-time purchase with no subscription, adds AI reply suggestions, auto-replies, dates and to-dos picked up from chats, reply reminders, semantic search, voice transcription, an MCP server and smart-home integrations. The AI runs on a model the user brings, on their own server or on the device, or on Sennit AI, an optional service hosted in the EU. Sennit is open source under the AGPL-3.0 and made by independent developer Eric Trenkel.',
    'short_de': 'Sennit ist ein Open-Source-Messenger für Android, iOS und Desktop, der WhatsApp, Signal, Telegram und mehr in einem Posteingang vereint, über Matrix-Bridges, die Nachrichten lesen, um sie weiterzugeben. Dieselbe Person in mehreren Netzwerken wird ein Chat. Chats zwischen Matrix-Nutzern können Ende-zu-Ende-verschlüsselt sein. Selbst hostbar, ohne Werbung und Tracking. Schreiben ist kostenlos; Sennit Pro bringt private KI-Funktionen.',
    'free': [
        ('One inbox', 'WhatsApp, Signal, Telegram, Instagram, Messenger, LinkedIn, Discord, Slack, Google Messages, Bluesky, Mattermost, SMS and Matrix in one list, with a rail to filter by network.'),
        ('Merged contacts', 'The same person on several networks becomes one chat. Each message shows its network, and replies go where the last message came from or where you choose.'),
        ('Encryption', 'Chats between Matrix users can be end-to-end encrypted, with device verification, cross-signing and key backup. Bridges have to read messages to pass them on.'),
        ('Everyday messaging', 'Calls, voice messages, polls, reactions with any emoji, location sharing, scheduled messages, reminders, broadcast lists and disappearing messages.'),
        ('Notifications without Google', 'A built-in connection service or UnifiedPush, besides the regular push on the store builds.'),
        ('Every screen', 'Android, iPhone, iPad, macOS, Windows and Linux, widgets and watch companions, and Sennit Web: your chats in any browser, served from your phone.'),
    ],
    'pro': [
        ('Smart replies', 'Reply suggestions right on the notification, quick messages and auto-reply rules that only run during the hours you set.'),
        ('Dates and to-dos', 'Sennit spots a date in a chat and puts it in your calendar with one tap; requests land on a to-do list and tick off when you answer.'),
        ('Reply reminders', 'A reminder when you read a message and forgot to answer, with a short note on why it matters.'),
        ('Personal memory', 'What matters about people, kept only on your device and used by every AI feature.'),
        ('Search and transcription', 'Semantic search across all networks and transcription of voice messages, on the device or on your own server.'),
        ('Integrations', 'An MCP server for your own agents, Home Assistant, paperless-ngx and shared calendars.'),
    ],
    'privacy': [
        ('Chats between Matrix users can be end-to-end encrypted.', 'Then only the devices in the conversation can read messages, not the server.'),
        ('Bridged chats are decrypted on the bridge.', 'To reach WhatsApp, Signal, Telegram and the others, a bridge on the Matrix server signs in to your account on that network. The network’s own encryption ends at the bridge, because the bridge has to decrypt each message to pass it on to your devices. On our community server that bridge is ours: we respect your privacy and don’t read your messages.'),
        ('You can host it all yourself.', 'If you would rather not trust anyone with your bridged chats, run the homeserver and the bridges yourself. Sennit’s repository includes a Docker Compose stack that sets up the server, every bridge, calls and push in one go.'),
        ('AI stays where you put it.', 'The AI features run on your device or on a server you choose. Sennit AI, the optional hosted service, runs an open model at an AI inference provider in the EU, behind our own gateway, and does not store prompts or replies.'),
        ('Push carries no content.', 'Notifications on the store builds contain no message text and no sender; the phone fetches and decrypts the message itself. The release builds and the connection service work without Google.'),
        ('No ads, no tracking.', 'No analytics in the app unless you opt in.'),
    ],
    'facts': [
        ('Developer', 'Eric Trenkel, independent developer'),
        ('Category', 'Messaging, Matrix client'),
        ('Price', 'Free; Sennit Pro is a one-time purchase, no subscription'),
        ('Licence', 'AGPL-3.0'),
        ('Languages', 'English, German, Chinese, Hindi, Spanish, Arabic, French, Portuguese'),
    ],
}

PRESS_SHOTS = [
    # (file stem, kind, caption)
    ('sennit-desktop-light', 'wide', 'Desktop: the inbox next to a chat merged across WhatsApp, Signal and Telegram'),
    ('sennit-desktop-dark', 'wide', 'Desktop, dark theme'),
    ('sennit-phone-inbox-light', 'phone', 'Phone: one inbox for every network'),
    ('sennit-phone-merged-chat-light', 'phone', 'A merged chat: each message shows its network'),
    ('sennit-phone-inbox-dark', 'phone', 'Inbox, dark theme'),
    ('sennit-phone-merged-chat-dark', 'phone', 'Merged chat, dark theme'),
    ('sennit-phone-media-dark', 'phone', 'Photos and video in a chat'),
    ('sennit-tablet-inbox-light', 'tablet', 'iPad: inbox and chat side by side'),
]

PRESS_LOGOS = [
    ('sennit-icon-1024.png', 'logo-icon', 'App icon, 1024 px'),
    ('sennit-mark-transparent-1024.png', 'logo-mark', 'Mark on transparent, 1024 px'),
    ('sennit-icon-dark-512.png', 'logo-dark', 'Dark icon, 512 px'),
    ('sennit-icon-mono-512.png', 'logo-mono', 'Monochrome icon, 512 px'),
]


def file_size(path):
    size = os.path.getsize(os.path.join(HERE, path))
    if size >= 1024 * 1024:
        return f'{size / (1024 * 1024):.1f} MB'
    return f'{max(1, round(size / 1024))} KB'


def png_size(path):
    with open(os.path.join(HERE, path), 'rb') as f:
        head = f.read(24)
    return int.from_bytes(head[16:20], 'big'), int.from_bytes(head[20:24], 'big')


def press_page():
    s = STRINGS['en']
    t = PRESS
    free = '\n'.join(f'        <li class="card"><h3>{e(a)}</h3><p>{e(b)}</p></li>' for a, b in t['free'])
    pro = '\n'.join(f'        <li class="card"><h3>{e(a)}</h3><p>{e(b)}</p></li>' for a, b in t['pro'])
    privacy = '\n'.join(f'          <li><strong>{e(a)}</strong> {e(b)}</li>' for a, b in t['privacy'])
    facts = '\n'.join(f'        <dt>{e(a)}</dt><dd>{e(b)}</dd>' for a, b in t['facts'])
    shots = []
    for stem, kind, caption in PRESS_SHOTS:
        png = f'press/assets/screenshots/{stem}.png'
        w, h = png_size(png)
        pw, ph = (1400, 900) if kind == 'wide' else ((640, 853) if kind == 'tablet' else (440, round(440 * h / w)))
        shots.append(f'''      <figure class="shot {kind}">
        <a href="assets/screenshots/{stem}.png"><img src="assets/preview/{stem}.webp" width="{pw}" height="{ph}" alt="{e(caption)}" loading="lazy"></a>
        <figcaption>{e(caption)}<br><a href="assets/screenshots/{stem}.png" download>PNG, {w}×{h}, {file_size(png)}</a></figcaption>
      </figure>''')
    shots = '\n'.join(shots)
    logos = '\n'.join(f'''      <figure class="logo">
        <a href="assets/logo/{name}"><img src="assets/preview/{prev}.webp" width="128" height="128" alt="{e(label)}" loading="lazy"></a>
        <figcaption>{e(label)}<br><a href="assets/logo/{name}" download>PNG, {file_size('press/assets/logo/' + name)}</a></figcaption>
      </figure>''' for name, prev, label in PRESS_LOGOS)
    hv = 'press/assets/video/sennit-pro-horizontal-1080p.mp4'
    vv = 'press/assets/video/sennit-pro-vertical-1080x1920.mp4'
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(t['title'])}</title>
<meta name="description" content="{e(t['description'])}">
<link rel="canonical" href="{SITE}/press/">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" content="#f7f6fd" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#110f1a" media="(prefers-color-scheme: dark)">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Sennit">
<meta property="og:title" content="{e(t['title'])}">
<meta property="og:description" content="{e(t['description'])}">
<meta property="og:url" content="{SITE}/press/">
<meta property="og:image" content="{SITE}/assets/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="../favicon.ico" sizes="32x32">
<link rel="icon" href="../assets/icon-192.png" type="image/png" sizes="192x192">
<link rel="apple-touch-icon" href="../apple-touch-icon.png">
<link rel="stylesheet" href="../style.css">
{ANALYTICS}
</head>
<body>
<a class="skip" href="#main">{e(s['skip'])}</a>
<header class="top">
  <nav class="wrap nav">
    <a class="brand" href="/"><img src="../assets/icon-192.png" width="32" height="32" alt="">Sennit</a>
    <ul>
      <li class="hide-s"><a href="#about">About</a></li>
      <li class="hide-s"><a href="#media">Media</a></li>
      <li><a href="#contact">Contact</a></li>
      <li><a class="btn {goal('Press kit download')}" href="{PRESS_ZIP}" download>Download all</a></li>
    </ul>
  </nav>
</header>
<main id="main" class="press">
  <section class="wrap narrow press-head">
    <h1>Press kit</h1>
    <p class="lead">Everything you need to write about Sennit: descriptions, facts, screenshots, the video and logos. Use them freely in coverage of Sennit.</p>
    <p class="links"><a class="btn {goal('Press kit download')}" href="{PRESS_ZIP}" download>Download everything (ZIP, {file_size('press/' + PRESS_ZIP)})</a> <a class="btn ghost" href="#contact">Contact</a></p>
    <p class="small">Writing about Sennit? Ask for free access to Sennit AI, which includes every Pro feature, so you can try everything.</p>
  </section>

  <section id="about" class="wrap narrow" aria-labelledby="about-title">
    <h2 id="about-title">About Sennit</h2>
    <h3>In 60 words</h3>
    <p class="quote">{e(t['short'])}</p>
    <h3>In one paragraph</h3>
    <p class="quote">{e(t['long'])}</p>
    <h3 lang="de">Auf Deutsch, kurz</h3>
    <p class="quote" lang="de">{e(t['short_de'])}</p>
    <dl class="facts">
{facts}
        <dt>Website</dt><dd><a href="{SITE}/">sennit.app</a></dd>
        <dt>Source code</dt><dd><a href="{GITHUB}">github.com/bostrot/sennit</a></dd>
    </dl>
  </section>

  <section class="wrap" aria-labelledby="feat-title">
    <h2 id="feat-title">Key features</h2>
    <h3 class="center">Free</h3>
    <ul class="grid">
{free}
    </ul>
    <h3 class="center pro-h">Sennit Pro, bought once</h3>
    <ul class="grid">
{pro}
    </ul>
  </section>

  <section id="privacy" class="privacy" aria-labelledby="priv-title">
    <div class="wrap narrow">
      <h2 id="priv-title">The privacy model in plain words</h2>
      <ul class="checks">
{privacy}
      </ul>
      <p><a href="{PRIVACY}">{e(s['privacy'])} →</a></p>
    </div>
  </section>

  <section class="wrap" aria-labelledby="plat-title">
    <h2 id="plat-title">Platforms</h2>
    <div class="dl">
      <div class="card">
        <h3>Phones and tablets</h3>
        <ul class="plain">
          <li><a href="{APP_STORE}">iPhone and iPad on the App Store</a></li>
          <li><a href="{PLAY}">Android on Google Play</a></li>
        </ul>
        {badges(s, '../')}
      </div>
      <div class="card">
        <h3>Desktop and web</h3>
        <ul class="plain">
          <li>macOS (Apple silicon, macOS 14 or later): <code>brew install --cask bostrot/tap/sennit</code></li>
          <li>Windows (x64), Linux (x64) and macOS: <a href="{RELEASES}">GitHub releases</a></li>
          <li>Sennit Web: your chats in any browser, served from your phone</li>
        </ul>
      </div>
    </div>
  </section>

  <section class="wrap narrow" aria-labelledby="lic-title">
    <h2 id="lic-title">Open source</h2>
    <p>Sennit is free software under the <a href="https://www.gnu.org/licenses/agpl-3.0.html">GNU Affero General Public License v3.0</a>. The code, the server setup and the issue tracker are on GitHub: <a href="{GITHUB}">github.com/bostrot/sennit</a>. The licence covers the code; the name and the icon identify the official builds (<a href="{GITHUB}/blob/main/TRADEMARKS.md">trademarks</a>).</p>
  </section>

  <section id="media" class="wrap" aria-labelledby="shots-title">
    <h2 id="shots-title">Screenshots</h2>
    <p class="center muted">Demo data in the real app. Click a picture for the full-size PNG.</p>
    <div class="shots">
{shots}
    </div>
  </section>

  <section class="wrap" aria-labelledby="vid-title">
    <h2 id="vid-title">Video</h2>
    <p class="center muted">Sennit Pro in under a minute, in English. Demo data, real app; the voice-over is AI-generated. Subtitles are included. The end-to-end encryption in the video is for chats between Matrix users; bridges have to read messages to pass them on.</p>
    <div class="videos">
      <figure>
        <div class="frame"><video controls playsinline preload="none" poster="assets/preview/video-horizontal.webp" width="1920" height="1080"><source src="assets/video/sennit-pro-horizontal-1080p.mp4" type="video/mp4"><track kind="subtitles" src="assets/video/sennit-pro-horizontal.en.vtt" srclang="en" label="English">{e(s['video_fallback'])}</video></div>
        <figcaption>Landscape, 16:9 · <a href="assets/video/sennit-pro-horizontal-1080p.mp4" download>MP4, 1920×1080, {file_size(hv)}</a> · <a href="assets/video/sennit-pro-horizontal.en.srt" download>SRT</a> · <a href="assets/video/sennit-pro-horizontal-poster.png" download>Poster</a></figcaption>
      </figure>
      <figure class="tall">
        <div class="frame"><video controls playsinline preload="none" poster="assets/preview/video-vertical.webp" width="1080" height="1920"><source src="assets/video/sennit-pro-vertical-1080x1920.mp4" type="video/mp4"><track kind="subtitles" src="assets/video/sennit-pro-vertical.en.vtt" srclang="en" label="English">{e(s['video_fallback'])}</video></div>
        <figcaption>Portrait, 9:16 · <a href="assets/video/sennit-pro-vertical-1080x1920.mp4" download>MP4, 1080×1920, {file_size(vv)}</a> · <a href="assets/video/sennit-pro-vertical.en.srt" download>SRT</a> · <a href="assets/video/sennit-pro-vertical-poster.png" download>Poster</a></figcaption>
      </figure>
    </div>
  </section>

  <section class="wrap" aria-labelledby="logo-title">
    <h2 id="logo-title">Logos</h2>
    <p class="center muted">Please don’t change the colours or the shape of the icon.</p>
    <div class="logos">
{logos}
    </div>
  </section>

  <section id="contact" class="wrap narrow center" aria-labelledby="contact-title">
    <h2 id="contact-title">Contact</h2>
    <p>Questions, interviews or free Sennit AI access for your review: message Eric Trenkel on Matrix.</p>
    <p class="contact"><a href="{MATRIX_CONTACT_URL}">{MATRIX_CONTACT}</a></p>
    <p class="small">Or say hi in the community room: <a href="{MATRIX_ROOM}">#sennit:matrix.aachen.dev</a></p>
  </section>
</main>
<footer class="foot">
  <div class="wrap">
    <p class="brand"><img src="../assets/icon-192.png" width="24" height="24" alt="">Sennit</p>
    <ul>
      <li><a href="/">sennit.app</a></li>
      <li><a href="{PRIVACY}">{e(s['privacy'])}</a></li>
      <li><a href="{IMPRINT}">{e(s['imprint'])}</a></li>
      <li><a href="{GITHUB}">GitHub</a></li>
      <li><a href="{MASTODON}" rel="me">Mastodon</a></li>
      <li><a href="{BLUESKY}">Bluesky</a></li>
    </ul>
    {OSA_BADGE}
    <p class="small muted">{e(s['license'])} · © {datetime.date.today().year} Eric Trenkel</p>
  </div>
</footer>
</body>
</html>
'''


def press_text():
    """The plain-text descriptions that go into the zip as press-text.txt."""
    t = PRESS
    lines = ['Sennit press kit', '', 'Website: ' + SITE + '/', 'Press kit: ' + SITE + '/press/',
             'Source code: ' + GITHUB, 'Contact (Matrix): ' + MATRIX_CONTACT, '',
             'In 60 words', '', t['short'], '', 'In one paragraph', '', t['long'], '',
             'Auf Deutsch, kurz', '', t['short_de'], '', 'Key features (free)', '']
    lines += [f'- {a}: {b}' for a, b in t['free']]
    lines += ['', 'Sennit Pro, bought once', '']
    lines += [f'- {a}: {b}' for a, b in t['pro']]
    lines += ['', 'The privacy model in plain words', '']
    lines += [f'- {a} {b}' for a, b in t['privacy']]
    lines += ['', 'Facts', '']
    lines += [f'- {a}: {b}' for a, b in t['facts']]
    lines += ['', 'Platforms', '', '- iPhone and iPad: ' + APP_STORE, '- Android: ' + PLAY,
              '- macOS: brew install --cask bostrot/tap/sennit', '- Windows, Linux, macOS: ' + RELEASES, '']
    return '\n'.join(lines)


def press_zip():
    """Packs press-text.txt, the screenshots, logos and videos into one zip.

    Entries are sorted and carry a fixed date, so the zip only changes when a
    file in it does.
    """
    import zipfile
    files = ['press/press-text.txt']
    for sub in ('screenshots', 'logo', 'video'):
        folder = os.path.join(HERE, 'press/assets', sub)
        files += [f'press/assets/{sub}/{n}' for n in sorted(os.listdir(folder))
                  if not n.startswith('.') and not n.endswith('.vtt')]
    with zipfile.ZipFile(os.path.join(HERE, 'press', PRESS_ZIP), 'w') as z:
        for path in files:
            info = zipfile.ZipInfo('sennit-press-kit/' + path.split('/', 2)[-1].replace('assets/', ''),
                                   date_time=(2026, 1, 1, 0, 0, 0))
            info.external_attr = 0o644 << 16
            text = path.endswith(('.txt', '.srt'))
            info.compress_type = zipfile.ZIP_DEFLATED if text else zipfile.ZIP_STORED
            with open(os.path.join(HERE, path), 'rb') as f:
                z.writestr(info, f.read())


def srt_to_vtt(src, dst):
    with open(os.path.join(HERE, src), encoding='utf-8') as f:
        body = f.read().replace('\r\n', '\n')
    body = '\n'.join(l.replace(',', '.') if '-->' in l else l for l in body.split('\n'))
    write(dst, 'WEBVTT\n\n' + body.strip() + '\n')


def write(path, text):
    full = os.path.join(HERE, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, 'w', encoding='utf-8') as f:
        f.write(text)


def main():
    write('index.html', page('en'))
    write('de/index.html', page('de'))
    write('thanks/index.html', thanks_page('en'))
    write('de/thanks/index.html', thanks_page('de'))
    write('designs/index.html', designs_page())
    write('press/press-text.txt', press_text())
    press_zip()
    write('press/index.html', press_page())
    for name in ('horizontal', 'vertical'):
        srt_to_vtt(f'press/assets/video/sennit-pro-{name}.en.srt',
                   f'press/assets/video/sennit-pro-{name}.en.vtt')
    import guides  # imports this module, so only once it is fully loaded
    guide_paths = guides.write_all(write)
    for name, (target, title) in REDIRECTS.items():
        write(f'{name}/index.html', redirect(target, title))
    today = datetime.date.today().isoformat()
    urls = '\n'.join(
        f'  <url><loc>{SITE}{STRINGS[l]["path"]}</loc><lastmod>{today}</lastmod>'
        f'<xhtml:link rel="alternate" hreflang="en" href="{SITE}/"/>'
        f'<xhtml:link rel="alternate" hreflang="de" href="{SITE}/de/"/></url>'
        for l in STRINGS)
    urls += f'\n  <url><loc>{SITE}/press/</loc><lastmod>{today}</lastmod></url>'
    urls += ''.join(f'\n  <url><loc>{SITE}{path}</loc><lastmod>{guides.UPDATED}</lastmod></url>'
                    for path in guide_paths)
    write('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n'
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
          'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + urls + '\n</urlset>\n')


if __name__ == '__main__':
    main()
