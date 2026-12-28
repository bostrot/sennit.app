"""The how-to guides at /guides/: their text and the page template.

build.py calls write_all() from main(). The facts come from the Sennit
repository (README.md, tooling/selfhost/README.md, tooling/relay/README.md,
docs/architecture/ and the app's English strings); keep them in step with it
when the app changes. English only for now.

Each guide's body is plain HTML written by hand. Steps listed in 'howto'
become the HowTo structured data, so keep them in the same order as the page.
"""

import datetime
import json

from build import (OSA_BADGE, ANALYTICS, APP_STORE, GITHUB, IMPRINT, MASTODON, BLUESKY,
                   MATRIX_ROOM, PLAY, PRIVACY, RELEASES, SITE, STRINGS, badges,
                   e)

REPO_FILE = GITHUB + '/blob/main/'
SELFHOST = REPO_FILE + 'tooling/selfhost/README.md'
RELAY = REPO_FILE + 'tooling/relay/README.md'

# Date shown on the pages and used as dateModified. Bump it when a guide's
# content changes, not on every build.
UPDATED = '2026-12-28'


def code(text):
    return f'<pre><code>{e(text)}</code></pre>'


GUIDES = [
    {
        'slug': 'ai-assistant',
        'title': 'Let your chats keep your to-do list: Sennit’s AI assistant',
        'short': 'A to-do list that fills itself from your chats, voice messages as text, reply suggestions, auto-replies, calendar entries and reply reminders.',
        'description': 'How Sennit’s AI assistant works across WhatsApp, Signal, Telegram and your other chats: a self-maintaining to-do list, voice message transcription, reply suggestions, auto-replies, calendar suggestions and reply reminders, with your own model.',
        'image': None,
        'howto': [
            ('Connect an AI', 'Settings → AI: a model on this device, your own OpenAI-compatible server, or Sennit AI.'),
            ('Turn on the to-do assistant', 'Open the To-do list from the inbox menu, tap the settings at the top and switch on Keep the list with AI.'),
            ('Transcribe voice messages', 'Download a speech model under Settings → AI → Manage models and switch on Use for voice messages.'),
            ('Pick the rest', 'Under Settings → AI → AI features, keep reply suggestions, calendar suggestions and the others you want.'),
            ('Add auto-reply rules', 'Write a prompt, pick who it answers and when, and Sennit replies for you while the chat stays unread.'),
        ],
        'body': f'''
<p>Most of what you have to do arrives in chats: “can you bring the charger tomorrow?”, “send me the photos”, “dinner on Thursday?”. Sennit reads along, on your phone, and keeps track of it for you. Because it already has your chats from WhatsApp, Signal, Telegram, SMS and the rest in one place, it sees all of it, not one app at a time.</p>
<p class="note">The AI features are part of <a href="/#download">Sennit Pro</a> in the builds from the stores and the release page, a one-time purchase. A build from source has them all. Pro doesn’t include a model: you use one on your device, on your own server, or the optional Sennit AI service. Reply reminders without AI are free.</p>

<h2 id="connect">1. Connect an AI</h2>
<p>Open <strong>Settings → AI</strong> and choose where it runs: <strong>On this device</strong>, <strong>My own server</strong> (Ollama, llama.cpp, LM Studio, vLLM or anything with the OpenAI API) or <strong>Sennit AI</strong>. The <a href="../local-ai/">local AI guide</a> has the details. Once an AI is connected, every feature below is on; switch off what you don’t want under <strong>Settings → AI → AI features</strong>.</p>

<h2 id="todo">2. A to-do list that keeps itself</h2>
<p>Open the inbox menu and choose <strong>To-do list</strong>. You can add to-dos by hand, with a due date. Tap the settings at the top and switch on <strong>Keep the list with AI</strong>, and the list updates itself when someone asks you for something, when you promise something, or when a to-do gets done. Each one says which chat it came from and opens it.</p>
<ul class="bullets">
  <li>Only messages that look like a request or a promise go to your AI, with a little context around them. Everything else stays on the device.</li>
  <li>With Home Assistant connected under <strong>Settings → Integrations</strong>, new to-dos go to a Home Assistant to-do list too, and ticking one off ticks it off in both places.</li>
</ul>

<h2 id="voice">3. Voice messages as text</h2>
<p>Under <strong>Settings → AI → Manage models</strong>, download a Whisper speech model and switch on <strong>Use for voice messages</strong>. Voice messages from any network then get a transcript under them, either automatically or with a <strong>Transcribe</strong> action on each one. The audio is transcribed on your phone or computer and never leaves it. If a message was spoken in another language, <strong>Re-transcribe in…</strong> from its menu tries again. You can also point transcription at a Whisper-compatible server of your own instead.</p>

<h2 id="replies">4. Reply suggestions and quick messages</h2>
<ul class="bullets">
  <li><strong>Reply suggestions</strong>: one or two short answers on each message notification and above the message field. Tap one to use it.</li>
  <li><strong>Write with AI</strong>: a button beside Send drafts a reply from the chat, or rewrites what you typed: shorter, friendlier, more formal, spelling fixed.</li>
  <li><strong>Quick messages</strong>: tap + in a chat and pick Happy Birthday, Thank you, Running late or one of your own. The AI writes it for that chat, in its language, for you to check and send.</li>
  <li><strong>Translate</strong> a message from its menu.</li>
</ul>
<p>With <strong>Personal memory</strong> on, Sennit keeps short notes per chat and per person (nicknames, birthdays, plans, how formal you are with them) and learns how you write. Suggestions then sound like you, not like an assistant. The notes stay on your device, and you can edit, pin or delete each one.</p>

<h2 id="auto">5. Auto-replies</h2>
<p>Under <strong>Settings → AI → AI features → Auto-reply</strong> you write rules: a prompt such as “Say I’m away until Monday and will read this then”, the people, chats or networks it answers, and the hours it runs. Sennit sends those replies by itself with your model and the last few messages as context. The chat stays unread, so you still come back to it, and no chat gets more than a few automatic replies an hour.</p>

<h2 id="calendar">6. Calendar and reminders</h2>
<ul class="bullets">
  <li><strong>Calendar suggestions</strong>: when a chat is about meeting up, Sennit offers to add it to your calendar with a fitting title and the right day, also for “Thursday” or “in two weeks”. You confirm before anything is added.</li>
  <li>On the phone, the inbox menu has a <strong>Calendar</strong> with agenda and day view. Group chats can be linked to a calendar.</li>
  <li>Paste a shared calendar’s ICS address under <strong>Settings → Integrations</strong> and reply suggestions and auto-replies know when you’re busy. Only the times go to the AI, never what the events are.</li>
  <li><strong>Reply reminders</strong> (<strong>Settings → Notifications</strong>): read a message and didn’t answer? Sennit reminds you until you reply or tap Stop reminding. With an AI connected, it skips messages like “ok 👍” that need no answer.</li>
  <li><strong>Remind me later</strong> right from a notification, and every scheduled message and reminder in one list.</li>
</ul>

<h2 id="privacy">What leaves your device</h2>
<p>Sennit decrypts your messages on the device. With models on the device, nothing leaves it. With your own server, text goes only there. With Sennit AI, it is processed on servers in the EU and not stored or used for training. <strong>Settings → AI → Privacy</strong> shows which feature uses what. Every prompt can be read and edited under <strong>Advanced: edit prompts</strong>.</p>
<p>Newer versions add more to the assistant, such as leaving single chats out of the to-do list and a list that syncs between your devices. See the <a href="{RELEASES}">release notes on GitHub</a>.</p>
''',
    },
    {
        'slug': 'get-started',
        'title': 'Get started with Sennit on your phone and connect your messengers',
        'short': 'Install Sennit on Android or iPhone, create an account and bring in WhatsApp, Signal, Telegram, SMS and the rest.',
        'description': 'Set up Sennit on Android or iPhone: install it, create a Matrix account, connect WhatsApp, Signal, Telegram, Google Messages and other messengers, and get notifications.',
        'image': None,
        'howto': [
            ('Install Sennit', 'From Google Play or the App Store, or from the GitHub release page.'),
            ('Create an account', 'Use the public Sennit server or your own Matrix server.'),
            ('Connect your messengers', 'Settings → Messengers, then Connect next to each network and follow the steps.'),
            ('Allow notifications', 'Let Sennit send notifications; on Android without Google, use the background connection or UnifiedPush.'),
            ('Turn on what you want', 'Reply reminders, the AI assistant, Sennit Web and sync between devices.'),
        ],
        'body': f'''
<p>This takes about five minutes, plus a minute per messenger. You need your phone with the messenger apps you want to bring in, because most of them are linked by scanning a code, the same way you link WhatsApp to a computer.</p>

<h2 id="install">1. Install Sennit</h2>
<p>Sennit is on <a href="{PLAY}">Google Play</a> and the <a href="{APP_STORE}">App Store</a> for iPhone and iPad. Every <a href="{RELEASES}">GitHub release</a> also has an Android APK and the desktop builds; on the computer, follow <a href="../all-chats-one-app-desktop/">the desktop guide</a>.</p>

<h2 id="account">2. Create an account</h2>
<p>Sennit is a Matrix app, so you need a Matrix account on a server that runs the bridges to the other messengers.</p>
<ul class="bullets">
  <li><strong>The public Sennit server</strong>, <code>matrix.aachen.dev</code>, is filled in already. Tap <strong>New here? Create an account</strong>, pick a username and a password. It is a free community server. Its bridges decrypt the chats they carry, so you are trusting whoever runs it, which is us.</li>
  <li><strong>Your own server</strong>: tap <strong>Change server</strong> and enter its address. To run one with all the bridges, see <a href="../self-host-matrix-bridges/">Run your own Sennit server</a>. A server that gives out accounts by invitation asks for an invite code.</li>
</ul>
<p>Already have a Matrix account? Just sign in. After signing in, Sennit asks you to verify the device or set up a key backup, so your encrypted chats stay readable on new devices. Keep the recovery key somewhere safe.</p>

<h2 id="connect">3. Connect your messengers</h2>
<p>Open <strong>Settings → Messengers</strong>. Every network the server offers has a <strong>Connect</strong> button, and Sennit shows the steps for each one:</p>
<ul class="bullets">
  <li><strong>WhatsApp</strong>: in WhatsApp, open Linked devices, tap Link a device and scan the code. On the same phone, choose <strong>Link with phone number instead</strong> and type in the code Sennit shows.</li>
  <li><strong>Signal</strong>: in Signal, Settings → Linked devices → Link new device, and scan the code.</li>
  <li><strong>Telegram</strong>: Settings → Devices → Link Desktop Device and scan, or sign in with your phone number.</li>
  <li><strong>SMS and RCS on Android</strong>: through Google Messages. In Google Messages, Device pairing → QR code scanner. The phone has to stay online.</li>
  <li><strong>Instagram, Messenger, LinkedIn, Slack, X</strong>: you sign in on their own page inside Sennit.</li>
  <li><strong>Discord, Bluesky, Mattermost and others</strong>: what the bridge asks for, for example an app password for Bluesky.</li>
</ul>
<p>Recent history comes along when you connect, so your chats aren’t empty. Scanning a code from the same phone doesn’t work, so use a second screen (a computer with Sennit Web or the desktop app) or the pairing code where a network offers one.</p>
<p class="note">Bridges use your own accounts on networks whose terms may not allow it. That’s your call. Bans are rare but possible.</p>

<h2 id="merged">4. One chat per person</h2>
<p>When the same person writes to you on several networks, Sennit merges them into one chat. Identical names merge by themselves; other matches are suggestions you accept or ignore. Every message shows a small badge for its network, and replies go out on the network the last message came from, or the one you pick. Filter by network in the inbox, or keep a network out of the combined list.</p>

<h2 id="notifications">5. Notifications</h2>
<p>Allow notifications when Sennit asks. The store builds get push through Apple or Google; the push gateway only sees that something arrived, never the text, and the phone decrypts the message itself. On Android without Google, use Sennit’s own background connection or <a href="https://unifiedpush.org">UnifiedPush</a> under <strong>Settings → Notifications</strong>. Each network and each chat can have its own sound, or be muted.</p>

<h2 id="next">6. What to turn on next</h2>
<ul class="bullets">
  <li><strong>Reply reminders</strong> under <strong>Settings → Notifications</strong>, so no chat is left unanswered.</li>
  <li><strong>The AI assistant</strong>: a to-do list that fills itself from your chats, voice messages as text, reply suggestions and auto-replies. See <a href="../ai-assistant/">the assistant guide</a>.</li>
  <li><strong>Sennit Web</strong>: your phone’s chats in a computer’s browser. See <a href="../sennit-web/">Sennit Web</a>.</li>
  <li><strong>Sync between devices</strong> under Settings, so merged chats and settings follow you to the computer.</li>
  <li><strong>App lock</strong> with a PIN or biometrics.</li>
</ul>
<p>Questions? Ask in the <a href="{MATRIX_ROOM}">Sennit Matrix room</a> or on <a href="{GITHUB}/discussions">GitHub Discussions</a>.</p>
''',
    },
    {
        'slug': 'all-chats-one-app-desktop',
        'title': 'All your chats in one app on Linux, Mac and Windows',
        'short': 'Install Sennit on your computer, sign in to a Matrix server and connect WhatsApp, Signal, Telegram and the rest.',
        'description': 'How to get WhatsApp, Signal, Telegram and other chats into one desktop app on Linux, macOS or Windows with Sennit and Matrix bridges.',
        'image': ('../../assets/desktop-light.webp', '../../assets/desktop-dark.webp', 1400, 900,
                  'Sennit on the desktop: the inbox next to a chat with Anna merged across WhatsApp, Signal and Telegram'),
        'howto': [
            ('Install Sennit', 'Homebrew or the install script on macOS, a PowerShell one-liner on Windows, the install script on Linux.'),
            ('Pick a server', 'Use the public Sennit server or your own Matrix homeserver, and create an account.'),
            ('Connect your networks', 'Open Settings → Messengers and select Connect next to each network. Most sign in with a QR code.'),
            ('Let chats merge', 'The same person on several networks becomes one chat; you decide on the suggestions.'),
        ],
        'body': f'''
<p>Sennit is a Matrix app. The other networks reach it through <em>bridges</em>: small programs on a Matrix server that sign in to your WhatsApp, Signal or Telegram account and pass the messages on. You get one list of chats, on the computer and on the phone, and someone who writes to you on three networks shows up as one chat.</p>

<h2 id="install">1. Install Sennit</h2>
<p>Every <a href="{RELEASES}">GitHub release</a> has builds for macOS, Windows and Linux. The scripts below fetch the latest one and check it against the SHA-256 the release lists. You can <a href="{GITHUB}/tree/main/tooling/install">read them first</a>.</p>

<h3>macOS</h3>
<p>Apple silicon, macOS 14 or later. With Homebrew:</p>
{code('brew install --cask bostrot/tap/sennit')}
<p><code>brew upgrade</code> keeps it current. Without Homebrew:</p>
{code('curl -fsSL https://raw.githubusercontent.com/bostrot/sennit/main/tooling/install/install.sh | sh')}
<p>That puts the app into <code>/Applications</code> (or <code>~/Applications</code>) after checking its signature.</p>

<h3>Windows</h3>
<p>x64. In PowerShell:</p>
{code("irm https://raw.githubusercontent.com/bostrot/sennit/main/tooling/install/install.ps1 | iex")}
<p>It installs for your user into <code>%LOCALAPPDATA%\\Programs</code> and adds a Start menu entry. No admin rights needed. By hand: download <code>*-windows-x64.zip</code> from the release, extract it and run <code>weft.exe</code>.</p>

<h3>Linux</h3>
<p>The release build is x64; on arm64, <a href="{GITHUB}#building">build from source</a>. Install the libraries first:</p>
{code('''sudo apt install libgtk-3-0 libsecret-1-0 libsqlite3-0 libmpv2   # Debian, Ubuntu
sudo dnf install gtk3 libsecret sqlite-libs mpv-libs              # Fedora''')}
<p>Then:</p>
{code('curl -fsSL https://raw.githubusercontent.com/bostrot/sennit/main/tooling/install/install.sh | sh')}
<p>It installs into <code>~/.local/share</code>, links the binary into <code>~/.local/bin</code> and adds a launcher entry.</p>

<h2 id="server">2. Pick a server</h2>
<p>Sennit needs a Matrix account on a server that runs the bridges. Two ways:</p>
<ul class="bullets">
  <li><strong>The public Sennit server</strong>, <code>matrix.aachen.dev</code>. It is the default on the sign-in screen and the quickest start. It is a free community server, with no guarantees. One thing to know: to reach WhatsApp, Telegram and the others, a bridge has to decrypt your chats from those networks, so whoever runs the server could technically read them. On the community server that is us. We don’t read your messages, but you are trusting us with that.</li>
  <li><strong>Your own server.</strong> If you’d rather not trust anyone with your bridged chats, run the homeserver and the bridges yourself. Sennit’s repository has a Docker Compose stack for exactly that: <a href="../self-host-matrix-bridges/">Run your own Sennit server</a>.</li>
</ul>
<p>In Sennit, choose <strong>Create account</strong>, enter the server, a user name and a password. A server that asks for an invite code will tell you. Chats between Matrix users can be end-to-end encrypted, with device verification, cross-signing and key backup.</p>

<h2 id="connect">3. Connect your networks</h2>
<p>Open <strong>Settings → Messengers</strong>. Every bridge the server offers shows up with a <strong>Connect</strong> button, and Sennit walks you through the sign-in:</p>
<ul class="bullets">
  <li>WhatsApp: a QR code or a pairing code, scanned or typed in the WhatsApp app on your phone.</li>
  <li>Signal: a QR code, scanned in Signal on your phone.</li>
  <li>Telegram: a QR code or your phone number.</li>
  <li>Google Messages: a QR code. This is how SMS and RCS from your Android phone come in; the phone has to stay online.</li>
  <li>Instagram, Messenger, LinkedIn and Slack: a sign-in on their web page, or a password for some of them. If Sennit can’t open that page on your computer, do this one step in Sennit on your phone. It is the same account, so the chats show up everywhere.</li>
  <li>Discord, Bluesky, Mattermost and others: what the bridge asks for, for example an app password for Bluesky.</li>
</ul>
<p>Older messages come along too: when you connect, the bridge fetches the recent history of each chat.</p>
<p class="note">Bridges use your own accounts on networks whose terms may not allow it. That’s your call. Use a dedicated number where you can, and know that bans are rare but possible.</p>

<h2 id="merge">4. Let chats merge</h2>
<p>When the same person writes to you on several networks, Sennit puts them into one chat. Identical names merge on their own; everything else is a suggestion you accept or ignore. Each message keeps a small badge for its network, and your reply goes out on the network the last message came from, or on the one you pick.</p>
<p>The rail on the side filters by network. You can also keep a network out of the combined list, for example a work Slack, and reach it only from its rail entry.</p>

<h2 id="phone">On the phone too</h2>
<p>Sign in with the same account on your phone and you have the same chats there. Sennit is on the <a href="{APP_STORE}">App Store</a> for iPhone and iPad and on <a href="{PLAY}">Google Play</a>. On Android, notifications also work without Google: through Sennit’s own background connection or through UnifiedPush.</p>
<p>No phone at hand but your phone runs Sennit? <a href="../sennit-web/">Sennit Web</a> opens your phone’s chats in a browser.</p>
''',
    },
    {
        'slug': 'self-host-matrix-bridges',
        'title': 'Run your own Sennit server: Matrix and bridges with Docker Compose',
        'short': 'One Compose file for the homeserver, TLS, calls, push and the bridges, the same setup the public Sennit server runs.',
        'description': 'Self-host a Matrix homeserver with mautrix bridges for WhatsApp, Signal, Telegram and more in one Docker Compose stack, with TLS, TURN for calls and push.',
        'image': None,
        'howto': [
            ('Get a machine and a domain', 'A Linux machine with a public IPv4 address, Docker with the Compose plugin, and DNS records pointing at it.'),
            ('Open the ports', '80 and 443 for the server, 3478 and a UDP range for calls.'),
            ('Configure and start', 'Clone the repository, fill in .env, run ./setup.sh and docker compose up -d.'),
            ('Create the first account', 'Register in Sennit with the invite code setup.sh printed. The first account is the admin.'),
            ('Connect your networks', 'Open Settings → Messengers in Sennit and select Connect for each bridge.'),
        ],
        'body': f'''
<p>The public Sennit server is a Matrix homeserver with a set of bridges. If you want the same thing on your own machine, so that nobody else holds your bridged chats, the repository has it as one Docker Compose stack in <a href="{GITHUB}/tree/main/tooling/selfhost"><code>tooling/selfhost</code></a>. Same programs, same versions, same bridge settings, without anything specific to our server.</p>
<p>This page is the short version. The <a href="{SELFHOST}">full README</a> has every option.</p>

<h2 id="what">What runs</h2>
<ul class="bullets">
  <li><strong>tuwunel</strong>, the Matrix homeserver: accounts, rooms, encryption keys, media.</li>
  <li><strong>Caddy</strong> for HTTPS with Let’s Encrypt, and the well-known files that tell Sennit where everything is.</li>
  <li><strong>coturn</strong>, so voice and video calls get through NATs and firewalls.</li>
  <li><strong>One mautrix bridge per network</strong>, each optional.</li>
  <li><strong>ntfy</strong>, optional, for UnifiedPush on Android phones without Google.</li>
</ul>
<p>Chat history and notifications happen in the app, and so does end-to-end encryption for chats between Matrix users. Bridges have to read messages to pass them on; here they do that on your own machine.</p>

<h2 id="need">What you need</h2>
<ul class="bullets">
  <li>A Linux machine with a public IPv4 address. 2 GB of memory is enough for the homeserver and a handful of bridges; each bridge adds roughly 50 to 150 MB. Most images are built for amd64 and arm64.</li>
  <li>Docker Engine with the Compose plugin, version 2.20 or newer.</li>
  <li>A domain where you can create DNS records: an A record (and AAAA if you have IPv6) for the Matrix host, for example <code>matrix.example.com</code>. If your DNS provider offers a proxy, keep it off for the host that does TURN.</li>
</ul>
<p>Open these ports in the firewall, and forward them if the machine is behind a router:</p>
<table>
  <thead><tr><th>Port</th><th>Protocol</th><th>For</th></tr></thead>
  <tbody>
    <tr><td>80</td><td>TCP</td><td>certificates, redirect to HTTPS</td></tr>
    <tr><td>443</td><td>TCP and UDP</td><td>the app, other Matrix servers, bridge sign-ins</td></tr>
    <tr><td>3478</td><td>TCP and UDP</td><td>TURN</td></tr>
    <tr><td>49160–49200</td><td>UDP</td><td>call relay, about two ports per call</td></tr>
  </tbody>
</table>

<h2 id="setup">Set it up</h2>
{code('''git clone https://github.com/bostrot/sennit.git
cd sennit/tooling/selfhost
cp .env.example .env
$EDITOR .env           # MATRIX_HOST, BRIDGES, ADMIN_USER, ...
./setup.sh
docker compose up -d''')}
<p><code>setup.sh</code> generates every secret, writes the bridge configs, registrations, well-known files and the Caddyfile into <code>generated/</code>, and starts only the bridges you listed. At the end it prints the registration token. Check that the server answers:</p>
{code('''curl https://matrix.example.com/.well-known/matrix/client
curl https://matrix.example.com/_matrix/client/versions
docker compose ps        # every service "healthy" after a minute''')}

<h2 id="bridges">Pick your bridges</h2>
<p>Set <code>BRIDGES</code> in <code>.env</code> to a comma-separated list, or <code>all</code>:</p>
<table>
  <thead><tr><th><code>BRIDGES</code></th><th>Network</th><th>Sign-in from Sennit</th></tr></thead>
  <tbody>
    <tr><td><code>whatsapp</code></td><td>WhatsApp</td><td>QR code or pairing code</td></tr>
    <tr><td><code>signal</code></td><td>Signal</td><td>QR code</td></tr>
    <tr><td><code>telegram</code></td><td>Telegram</td><td>QR code or phone number; needs an API id and hash from my.telegram.org</td></tr>
    <tr><td><code>gmessages</code></td><td>Google Messages (SMS, RCS)</td><td>QR code; the phone stays online</td></tr>
    <tr><td><code>instagram</code></td><td>Instagram</td><td>password or website sign-in</td></tr>
    <tr><td><code>facebook</code></td><td>Messenger</td><td>password or website sign-in</td></tr>
    <tr><td><code>discord</code></td><td>Discord</td><td>QR code or token, in the bridge bot’s chat</td></tr>
    <tr><td><code>slack</code></td><td>Slack</td><td>website sign-in, e-mail code or Slack app</td></tr>
    <tr><td><code>linkedin</code></td><td>LinkedIn</td><td>website sign-in or password</td></tr>
    <tr><td><code>twitter</code></td><td>X</td><td>website sign-in or password</td></tr>
    <tr><td><code>bluesky</code></td><td>Bluesky</td><td>app password</td></tr>
    <tr><td><code>line</code></td><td>LINE</td><td>QR code or e-mail; amd64 only</td></tr>
    <tr><td><code>mattermost</code></td><td>Mattermost</td><td>your Mattermost sign-in, password or token; amd64 only</td></tr>
  </tbody>
</table>
<p>The generated configs turn on double puppeting (a message you send from WhatsApp on your phone shows up in Sennit as yours), encryption between the bridges and your apps, mute sync, and fetch up to 10 000 messages of history per chat when you connect. To add or drop a bridge later, change <code>BRIDGES</code>, run <code>./setup.sh</code> and <code>docker compose up -d --force-recreate</code>.</p>

<h2 id="account">The first account</h2>
<ol class="numbered">
  <li>In Sennit, choose <strong>Create account</strong> and enter your Matrix host as the server, a user name and a password.</li>
  <li>Sennit asks for an invite code: that is <code>REGISTRATION_TOKEN</code> from <code>.env</code>, the one <code>setup.sh</code> printed.</li>
  <li>The first account on the server becomes its admin. Register yourself first.</li>
</ol>
<p>Give the same invite code to the people you want on your server, or set <code>ALLOW_REGISTRATION=false</code> to close sign-up. Then open <strong>Settings → Messengers</strong> in Sennit: every bridge you started has a <strong>Connect</strong> button. Element and other Matrix apps work with this server too.</p>

<h2 id="push">Notifications</h2>
<p>You don’t have to run anything for push. The App Store and Google Play builds register with Sennit’s push gateway, which wakes the phone through Apple or Google. It only gets the room and event ids and the unread count, never message text or sender; the phone fetches and decrypts the message itself. Your server needs to reach <code>push.bostrot.com</code> on port 443.</p>
<p>For Android without Google, set <code>NTFY_HOST</code> in <code>.env</code> to start ntfy as a UnifiedPush server, point the ntfy app on the phone at it, and turn on <strong>Settings → Notifications → Background push</strong> in Sennit. Or skip push: on Android, Sennit’s own background connection keeps notifications coming.</p>

<h2 id="backup">Backups and updates</h2>
<p>Everything that matters is in <code>.env</code> and the Docker volumes named <code>sennit_*</code>: accounts and messages, each bridge’s logins, certificates. The README has a <a href="{SELFHOST}#backups">backup loop</a> that stops the containers and tars every volume. Keep the backups private, they hold every login.</p>
<p>To update:</p>
{code('''git pull
./setup.sh
docker compose pull
docker compose up -d''')}
<p>Every image is pinned to a version, so nothing changes until the repository does. Read the bridges’ release notes before big jumps and take a backup first.</p>

<h2 id="trouble">When something doesn’t work</h2>
<ul class="bullets">
  <li>Logs: <code>docker compose logs -f tuwunel</code>, or <code>caddy</code>, <code>mautrix-whatsapp</code> and so on.</li>
  <li>No certificate: ports 80 and 443 have to reach the machine from the internet, and DNS has to point there already.</li>
  <li>A bridge’s bot doesn’t answer: the homeserver reads registrations only when it starts. <code>docker compose up -d --force-recreate tuwunel</code>.</li>
  <li>Calls work on Wi-Fi but not on mobile data: UDP 3478 and the relay range aren’t reachable. Check <code>docker compose logs coturn</code>.</li>
</ul>
<p>Stuck? Ask in the <a href="{MATRIX_ROOM}">Sennit Matrix room</a> or <a href="{GITHUB}/issues">open an issue</a>.</p>
''',
    },
    {
        'slug': 'local-ai',
        'title': 'Use your own AI model with Sennit: on your device or your own server',
        'short': 'Reply suggestions, voice transcription and search by meaning, with a model on your phone or computer, or on an OpenAI-compatible server you run.',
        'description': 'Run Sennit’s AI features on your own model: on-device voice transcription, on-device semantic search, and reply suggestions from Ollama, llama.cpp, LM Studio or any OpenAI-compatible server.',
        'image': None,
        'howto': [
            ('Choose where the AI runs', 'Settings → AI: on this device, on your own server, or per feature under Advanced.'),
            ('On the device: download models', 'Under Manage models, download an AI model, a speech model for voice messages and a search model.'),
            ('Or on your server: enter the endpoint', 'Under My own server, enter the base URL of any OpenAI-compatible server, the model and an API key if it needs one.'),
            ('Pick the features', 'Under AI features, keep what you want: suggestions, drafts, translation, reminders and more.'),
        ],
        'body': f'''
<p>Sennit’s AI features don’t need a cloud service. They can run on a model on your phone or computer, or on a server you run yourself, with Ollama, llama.cpp, LM Studio, vLLM or anything else that speaks the OpenAI API. Then the text of your chats stays on your own machines.</p>
<p class="note">The AI features (reply suggestions, drafts, auto-replies, the to-do assistant, search by meaning and voice transcription) are part of <a href="/#download">Sennit Pro</a> in the builds from the stores and the release page, a one-time purchase. A build from source has them all. Messaging, keyword search and everything else is free.</p>

<h2 id="where">Choose where the AI runs</h2>
<p>Open <strong>Settings → AI</strong>. At the top, Sennit asks where its AI should run:</p>
<ul class="bullets">
  <li><strong>On this device</strong>: private and offline, after a model download.</li>
  <li><strong>My own server</strong>: any OpenAI-compatible server.</li>
  <li><strong>Sennit AI</strong>: our optional hosted service in the EU, for people who don’t want to run a model at all.</li>
</ul>
<p>That choice applies to every feature. Under <strong>Advanced</strong> you can send single features elsewhere, for example replies to your server while search and voice stay on the device.</p>

<h2 id="device">On the device</h2>
<p>Tap <strong>Manage models</strong>. Downloads are large; they continue in the background, resume when interrupted, and wait for Wi-Fi unless you allow mobile data. There are three kinds:</p>
<ul class="bullets">
  <li><strong>AI model</strong>, for replies and writing. The larger one (about 1.2 GB) gives the best answers and needs about 2 GB of free memory, so it is best on devices with 8 GB or more. The smaller one (about 550 MB) is about three times as fast with plainer answers. <strong>Test speed</strong> shows how many tokens a second your device manages. Answers take longer than from a server and use battery while they are written.</li>
  <li><strong>Speech model</strong>, for voice messages: Whisper (about 60 or 190 MB), or, from version 1.0.34, Cohere Transcribe (about 340 MB), which is more accurate in the 14 languages it knows; for other languages an installed Whisper model takes over. Switch on <strong>Use for voice messages</strong>, and choose whether voice messages are transcribed automatically or with a Transcribe action on each one.</li>
  <li><strong>Search model</strong> (about 23 MB), for search by meaning: “the restaurant Tom recommended” finds the message even if it said “that Italian place”. Switch on <strong>Use for search</strong>; Sennit indexes your messages once.</li>
</ul>
<p>With models on the device, nothing you write leaves it.</p>

<h2 id="server">On your own server</h2>
<p>Choose <strong>My own server</strong> and <strong>Set up server</strong>, then fill in:</p>
<ul class="bullets">
  <li><strong>Base URL</strong>: the server’s OpenAI-compatible address. It usually ends in <code>/v1</code>, for Ollama for example <code>http://192.168.1.10:11434/v1</code>.</li>
  <li><strong>Model</strong>: the model name the server knows.</li>
  <li><strong>API key</strong>, if the server wants one. It is kept in the system keychain.</li>
</ul>
<p><strong>Test connection</strong> checks it. <strong>Detect</strong> asks the server for the model’s context window and answer length, which decide how much of a chat the model reads at once; if the server doesn’t say, type them in. Two switches help with local models:</p>
<ul class="bullets">
  <li><strong>Thinking model</strong> gives the model room to reason before it answers. It is on by default for self-hosted models.</li>
  <li><strong>Model for reply suggestions</strong> lets a small or non-thinking model on the same server write the reply chips on notifications, so they show up faster.</li>
</ul>
<p>The same server can also do transcription (a Whisper-compatible endpoint) and search embeddings. A model on the device takes over from the endpoint when one is installed and switched on.</p>
<p>Your phone has to reach the server, of course: on your home network, or through a VPN when you’re out.</p>

<h2 id="features">What it does</h2>
<p>Under <strong>Settings → AI → AI features</strong>, everything is on once an AI is connected; switch off what you don’t want:</p>
<ul class="bullets">
  <li>Reply suggestions on notifications and above the message field.</li>
  <li>A button beside Send that drafts a reply from the chat, or rewrites what you typed: shorter, friendlier, more formal, spelling fixed.</li>
  <li>Translating a message from its menu.</li>
  <li>Reply reminders that skip messages like “ok 👍”.</li>
  <li>Calendar suggestions when a chat is about meeting up, and a to-do list from what was asked and promised.</li>
  <li>Auto-reply rules that run only during the hours you set.</li>
</ul>
<p>Every prompt can be edited under <strong>Advanced: edit prompts</strong>, and reset to the built-in one.</p>

<h2 id="privacy">What leaves your device</h2>
<p>Sennit decrypts messages on the device. A model on the device keeps them there. When a feature sends an end-to-end encrypted chat to a server, that text leaves end-to-end encryption for the request, and what the server keeps is up to the server. That’s why your own server is the point: point it at software you run, and the text never leaves your network. <strong>Settings → AI → Privacy</strong> shows what is in use and where it goes.</p>
''',
    },
    {
        'slug': 'sennit-web',
        'title': 'Sennit Web: your phone’s chats in a browser',
        'short': 'Open your chats in any browser on your computer. Your phone serves the app over your network, and the connection between the two is end-to-end encrypted.',
        'description': 'Sennit Web opens your WhatsApp, Signal, Telegram and other chats in a browser, served by your phone over your local network. The connection between phone and browser is end-to-end encrypted, with an optional relay for use away from home.',
        'image': None,
        'howto': [
            ('Download the browser files', 'On the phone, open Settings → Sennit Web and download the browser files once.'),
            ('Turn on serving', 'Switch on Serve on this network. The screen shows the address for the browser.'),
            ('Pair the browser', 'Tap Pair a browser and scan the QR code with the computer, or open the link there.'),
            ('Optional: reach it from anywhere', 'Deploy the relay to your own Cloudflare account and enter its address under Reach from anywhere.'),
        ],
        'body': f'''
<p>Sennit Web is the Sennit app in a browser, served by your phone. The phone runs a small web server on your network, the browser loads the page from it and gets everything else from it too: chats, pictures, sending. Nothing about the browser is stored on a server. Handy on a work computer where you can’t install anything, or on a borrowed laptop.</p>

<h2 id="setup">Set it up</h2>
<ol class="numbered">
  <li>On the phone, open <strong>Settings → Sennit Web</strong>.</li>
  <li>Download the <strong>browser files</strong> once. They aren’t part of the app; Sennit fetches them from the release page and checks their signature before it uses them.</li>
  <li>Switch on <strong>Serve on this network</strong>. The screen shows the address to open, something like <code>http://192.168.1.20:8787</code>.</li>
  <li>Tap <strong>Pair a browser</strong> and scan the QR code with the computer’s camera, or copy or share the link to it. The link pairs one browser, once, within 5 minutes, so keep it to yourself.</li>
</ol>
<p>That browser is now paired and comes back without a new code. From version 1.0.44 there is a second way: open the address in the browser, select <strong>Connect</strong>, and pick the number the browser shows on your phone.</p>
<p>Everything else is set on the phone, and the browser follows it.</p>

<h2 id="running">When it works</h2>
<p>The phone serves only while Sennit runs and Sennit Web is on:</p>
<ul class="bullets">
  <li><strong>Android</strong> keeps serving in the background, with a notification while it does.</li>
  <li><strong>iPhone</strong> stops serving shortly after Sennit leaves the screen.</li>
  <li><strong>The desktop app</strong> can serve too, while its window is open.</li>
</ul>

<h2 id="anywhere">From anywhere: the relay</h2>
<p>On the same network, the browser talks to the phone directly. Away from home it can go through a relay: a small Cloudflare Worker you deploy to your own Cloudflare account. The phone connects out to it, so nothing has to reach in, and it works on mobile data and behind any router. You need a Cloudflare account (the free plan is enough for one person) and Node.js.</p>
{code('''git clone https://github.com/bostrot/sennit.git
cd sennit/tooling/relay
npx wrangler login
npx wrangler deploy''')}
<p>Wrangler prints the address, for example <code>https://sennit-relay.&lt;you&gt;.workers.dev</code>. On the phone, enter it under <strong>Reach from anywhere</strong>, switch on <strong>Serve through the relay</strong>, and pair the browser with <strong>Pair a browser</strong> under the relay address.</p>
<p>The relay passes encrypted traffic along and can’t read your chats. It does see when your phone and browsers connect and how much flows, and it serves the page the browser runs, so use your own and not one you don’t trust. Details are in the <a href="{RELAY}">relay README</a>.</p>

<h2 id="security">How it is protected</h2>
<p>Everything after the page load is end-to-end encrypted between the browser and the phone (X25519 and ChaCha20-Poly1305), so others on the Wi-Fi see only ciphertext. The keys come from pairing; a stranger can’t pair without your phone.</p>
<p>One limit, said plainly: on the local network the page itself comes over plain HTTP, because a phone on a private address can’t get a certificate a browser trusts. Someone who can tamper with traffic on that network could swap the page. On a network that isn’t yours, use the relay over HTTPS, or don’t use Sennit Web there.</p>
<p>To end a browser’s access, open <strong>Settings → Sennit Web → Paired browsers</strong> on the phone and tap <strong>Unpair</strong>.</p>
''',
    },
]


def head(title, description, url, ld, depth):
    p = '../' * depth
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(description)}">
<link rel="canonical" href="{url}">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" content="#f7f6fd" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#110f1a" media="(prefers-color-scheme: dark)">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Sennit">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(description)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{p}favicon.ico" sizes="32x32">
<link rel="icon" href="{p}assets/icon-192.png" type="image/png" sizes="192x192">
<link rel="apple-touch-icon" href="{p}apple-touch-icon.png">
<link rel="stylesheet" href="{p}style.css">
{ANALYTICS}
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<a class="skip" href="#main">{e(STRINGS['en']['skip'])}</a>
<header class="top">
  <nav class="wrap nav">
    <a class="brand" href="/"><img src="{p}assets/icon-192.png" width="32" height="32" alt="">Sennit</a>
    <ul>
      <li><a href="/guides/">Guides</a></li>
      <li><a href="/#download">{e(STRINGS['en']['nav_download'])}</a></li>
    </ul>
  </nav>
</header>
'''


def foot(depth):
    s = STRINGS['en']
    p = '../' * depth
    return f'''<footer class="foot">
  <div class="wrap">
    <p class="brand"><img src="{p}assets/icon-192.png" width="24" height="24" alt="">Sennit</p>
    <ul>
      <li><a href="/">sennit.app</a></li>
      <li><a href="/guides/">Guides</a></li>
      <li><a href="{PRIVACY}">{e(s['privacy'])}</a></li>
      <li><a href="{IMPRINT}">{e(s['imprint'])}</a></li>
      <li><a href="{GITHUB}">GitHub</a></li>
      <li><a href="{MASTODON}" rel="me">Mastodon</a></li>
      <li><a href="{BLUESKY}">Bluesky</a></li>
      <li><a href="/press/">{e(s['press'])}</a></li>
    </ul>
    {OSA_BADGE}
    <p class="small muted">{e(s['license'])} · © {datetime.date.today().year} Eric Trenkel</p>
  </div>
</footer>
</body>
</html>
'''


def breadcrumbs(g=None):
    items = [{'@type': 'ListItem', 'position': 1, 'name': 'Sennit', 'item': SITE + '/'},
             {'@type': 'ListItem', 'position': 2, 'name': 'Guides', 'item': SITE + '/guides/'}]
    if g:
        items.append({'@type': 'ListItem', 'position': 3, 'name': g['title'],
                      'item': f"{SITE}/guides/{g['slug']}/"})
    return {'@type': 'BreadcrumbList', 'itemListElement': items}


def guide_page(g):
    url = f"{SITE}/guides/{g['slug']}/"
    ld = {
        '@context': 'https://schema.org',
        '@graph': [
            {
                '@type': 'HowTo',
                'name': g['title'],
                'description': g['description'],
                'url': url,
                'dateModified': UPDATED,
                'inLanguage': 'en',
                'author': {'@type': 'Person', 'name': 'Eric Trenkel'},
                'step': [{'@type': 'HowToStep', 'position': i + 1, 'name': n, 'text': t}
                         for i, (n, t) in enumerate(g['howto'])],
                'about': {'@type': 'SoftwareApplication', 'name': 'Sennit',
                          'applicationCategory': 'CommunicationApplication',
                          'operatingSystem': 'Android, iOS, macOS, Windows, Linux',
                          'url': SITE + '/'},
            },
            breadcrumbs(g),
        ],
    }
    figure = ''
    if g['image']:
        light, dark, w, h, alt = g['image']
        figure = f'''
    <picture class="guide-shot">
      <source srcset="{dark}" media="(prefers-color-scheme: dark)">
      <img src="{light}" width="{w}" height="{h}" alt="{e(alt)}" loading="lazy">
    </picture>'''
    others = '\n'.join(
        f'''      <li><a href="../{o['slug']}/">{e(o['title'])}</a></li>'''
        for o in GUIDES if o is not g)
    return head(g['title'] + ' – Sennit', g['description'], url, ld, 2) + f'''<main id="main" class="guide">
  <article class="wrap narrow">
    <p class="small crumbs"><a href="/guides/">Guides</a></p>
    <h1>{e(g['title'])}</h1>
    <p class="lead">{e(g['short'])}</p>
    <p class="small">Updated {UPDATED}</p>{figure}
{g['body']}
    <aside class="more">
      <h2>More guides</h2>
      <ul class="bullets">
{others}
      </ul>
    </aside>
  </article>
</main>
''' + foot(2)


def index_page():
    url = SITE + '/guides/'
    title = 'Sennit guides'
    description = 'How-tos for Sennit: getting started on your phone, the AI assistant with its self-keeping to-do list, all your chats in one desktop app, your own Matrix server with bridges, your own AI model, and Sennit Web in the browser.'
    ld = {
        '@context': 'https://schema.org',
        '@graph': [
            {'@type': 'CollectionPage', 'name': title, 'description': description, 'url': url,
             'hasPart': [{'@type': 'HowTo', 'name': g['title'],
                          'url': f"{SITE}/guides/{g['slug']}/"} for g in GUIDES]},
            breadcrumbs(),
        ],
    }
    cards = '\n'.join(
        f'''      <li class="card"><h2><a href="{g['slug']}/">{e(g['title'])}</a></h2><p>{e(g['short'])}</p></li>'''
        for g in GUIDES)
    return head(title, description, url, ld, 1) + f'''<main id="main" class="guide">
  <section class="wrap narrow">
    <h1>Guides</h1>
    <p class="lead">How to set Sennit up the way you want it: on your phone, with the AI assistant, on the desktop, on your own server, with your own AI, in the browser.</p>
    <ul class="guide-list">
{cards}
    </ul>
    <p class="small">Missing something? Ask in the <a href="{MATRIX_ROOM}">Matrix room</a>, or read the <a href="{GITHUB}">README on GitHub</a>.</p>
  </section>
</main>
''' + foot(1)


def write_all(write):
    """Writes /guides/ and every guide; returns their paths for the sitemap."""
    write('guides/index.html', index_page())
    paths = ['/guides/']
    for g in GUIDES:
        write(f"guides/{g['slug']}/index.html", guide_page(g))
        paths.append(f"/guides/{g['slug']}/")
    return paths
