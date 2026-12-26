"""Core Guide pages: Home, Key Information, Get Started, Blocking Updates."""

from __future__ import annotations

from src.layout import HERO_EMBLEM_SVG, affiliate_link, callout, continue_box, path_card, ps_btn


def _page_index() -> dict:
    body = f"""
<section class="hero">
  <div class="hero-body">
    <span class="hero-eyebrow">Firmware 1.00 – 14.42 Guide</span>
    <h1>PS5 Hacks Guide</h1>
    <p class="hero-tagline">A complete, step-by-step guide to PlayStation 5 jailbreaking with Autoloaders, PS5 Payload Manager, nanoDNS, kstuff-ng, ShadowMount+, and BFpilot.</p>
    <div class="hero-actions">
      <a class="btn btn-primary" href="get-started.html">Get Started →</a>
      <a class="btn btn-secondary" href="key-information.html">Key Information</a>
    </div>
  </div>
  <div class="hero-emblem">{HERO_EMBLEM_SVG}</div>
</section>

<div class="feature-grid">
  <div class="feature-card">
    <div class="feature-title">Offline WebKit Autoloaders</div>
    <p>Dedicated home screen apps for <strong>UMTX2</strong> (1.00–5.50), <strong>ReLapse</strong> (6.00–13.60), and <strong>ElNino</strong> (14.00–14.42) boot <strong>PS5 Payload Manager</strong> offline.</p>
  </div>
  <div class="feature-card">
    <div class="feature-title">Modular Core Stack</div>
    <p>Lightweight, purpose-built payloads: <strong>nanoDNS</strong> for update blocking, <strong>kstuff-ng</strong> for FPKG/FSELF support, and clean Rest Mode handling.</p>
  </div>
  <div class="feature-card">
    <div class="feature-title">Backups &amp; File Management</div>
    <p>Mount game backups automatically with <strong>ShadowMount+</strong> and manage files, archives, and SMB shares from any browser with <strong>BFpilot</strong>.</p>
  </div>
</div>

<h2>Current PS5 Jailbreak Status (December 2026)</h2>
<p>Public browser-based jailbreaks support <strong>PS5</strong>, <strong>PS5 Slim</strong>, and <strong>PS5 Pro</strong> (Disc &amp; Digital Edition) on firmware <strong>1.00 through 14.42</strong> — including popular versions <code>4.03</code>, <code>4.51</code>, <code>5.50</code>, <code>7.61</code>, <code>10.01</code>, <code>12.70</code>, <code>13.60</code>, <code>14.00</code>, <code>14.10</code>, <code>14.20</code>, <code>14.22</code>, <code>14.23</code>, <code>14.40</code>, and <code>14.42</code>. Firmware above <code>14.42</code> has no public jailbreak yet.</p>
<ul>
  <li><strong>1.00 – 5.50</strong> (e.g. <code>4.03</code>, <code>4.51</code>, <code>5.50</code>): <a href="webkit-umtx.html">PS5 1.00–5.50 WebKit + UMTX2 guide</a></li>
  <li><strong>6.00 – 13.60</strong> (e.g. <code>7.61</code>, <code>10.01</code>, <code>12.70</code>, <code>13.60</code>): <a href="webkit-relapse.html">PS5 6.00–13.60 WebKit + ReLapse guide</a></li>
  <li><strong>14.00 – 14.42</strong> (<code>14.00</code>, <code>14.10</code>, <code>14.20</code>, <code>14.22</code>, <code>14.23</code>, <code>14.40</code>, <code>14.42</code>): <a href="webkit-elnino.html">PS5 14.00–14.42 ElNino jailbreak guide</a></li>
</ul>
<p><strong>PS5 CFW vs. HEN:</strong> There is no permanent PS5 Custom Firmware (CFW) that survives a cold boot. Instead, this guide installs a volatile, memory-resident <strong>HEN (Homebrew Enabler)</strong> stack powered by <strong>kstuff-ng</strong>, <strong>nanoDNS</strong>, <strong>ShadowMount+</strong>, and <strong>BFpilot</strong> — kept active across sessions using Rest Mode.</p>

<h2>What is PS5 Homebrew / Jailbreaking?</h2>
<p>Unlike consoles with permanent Custom Firmware (CFW), the PlayStation 5 currently uses a <strong>semi-tethered (volatile) jailbreak</strong>. In the PS5 scene, a <strong>HEN (Homebrew Enabler)</strong> setup unlocks unsigned <strong>PS5 homebrew</strong>, kernel patches, and <strong>FPKG</strong> support in system memory. The go-to entry point across firmware <strong>1.00 – 14.42</strong> is the <strong>WebKit / User's Guide browser</strong> — using <strong>UMTX2</strong> on 1.00–5.50, <strong>ReLapse</strong> on 6.00–13.60 (via <code>itsPLK/ps5-webkit-autoloader</code>), and <strong>ElNino</strong> on 14.00–14.42 (via <code>BreadJS/elnino</code> + <code>eymenhuda/elnino-autoloader</code> <code>ELNA00001</code>). Y2JB and Lua remain available as optional alternatives.</p>
<p>Once set up, your offline home screen Autoloader app automatically boots <strong>PS5 Payload Manager</strong> (<code>pldmgr.elf</code>) to run your modular stack — <strong>nanoDNS</strong>, <strong>kstuff-ng</strong>, <strong>ShadowMount+</strong>, and <strong>BFpilot</strong>.</p>

<h2>What can I do with a jailbroken PS5?</h2>
<ul>
  <li>Launch unsigned homebrew applications, utilities, and <a href="emulators.html">emulators</a></li>
  <li>Run fake-signed executables (FSELFs) and FPKGs via <strong>kstuff-ng</strong></li>
  <li>Auto-mount game backups and folder/container formats (<code>.ffpkg</code>, <code>.ffpfs</code>, UFS, exFAT, PFS) with <strong>ShadowMount+</strong></li>
  <li>Browse, copy, upload, download, extract ZIP/RAR/7z archives, and connect to SMB2/3 shares via <strong>BFpilot</strong></li>
  <li>Block Sony update domains and apply local DNS overrides directly on-console using <strong>nanoDNS</strong></li>
  <li>Manage and auto-start your entire payload lineup from a browser via <strong>PS5 Payload Manager</strong> (port <code>8084</code>)</li>
</ul>

{callout("info", "About Homebrew Apps & Games", '''
<p><strong>Homebrew</strong> includes free, community-made applications, open-source games, engine ports, and retro emulators built by independent developers. Most are published on GitHub or community homebrew repositories and can be run directly without a commercial license.</p>
''')}

<h2>What does this guide install?</h2>
<p>This guide walks you through blocking official firmware updates, setting up the right <strong>Autoloader</strong> for your firmware and console model, configuring <strong>PS5 Payload Manager</strong> with an <code>autoload.txt</code> startup list, enabling <strong>nanoDNS</strong> and <strong>kstuff-ng</strong>, and deploying <strong>ShadowMount+</strong> and <strong>BFpilot</strong>.</p>

<h2>Optional Hardware &amp; Recommended Gear</h2>
<p>All WebKit guides run with zero extra hardware, but dedicated storage and networking gear makes daily use faster and safer (see <a href="recommended-gear.html">Recommended Gear</a> for full notes):</p>
<ul>
  <li><strong>Storage:</strong> {affiliate_link("nvme", "Internal PS5 M.2 NVMe SSD")} (pair bare drives with a {affiliate_link("heatsink", "PS5 M.2 heatsink")}) for expanding console storage, {affiliate_link("ssd", "external USB SSD")} for ShadowMount+ backups, and an exFAT {affiliate_link("usb", "USB flash drive")} for saves/Lua/Y2JB.</li>
  <li><strong>Networking &amp; Hosting:</strong> {affiliate_link("esp", "ESP32 board")} for offline WebKit hosting, {affiliate_link("rpi", "Raspberry Pi")} for 24/7 Pi-hole DNS blocking, and a {affiliate_link("cat6", "Cat6 Ethernet cable")} for fast BFpilot/SMB transfers.</li>
</ul>

<h2>What do I need to know before starting?</h2>
{callout("danger", "Critical Warnings", '''
<ul>
  <li><strong>PS5 firmware CANNOT be downgraded.</strong> Whatever system software version your console is currently on is the lowest version it can run. Never update if you intend to jailbreak.</li>
  <li><strong>Stay offline from PSN.</strong> Do not sign into PlayStation Network or launch online multiplayer while using exploits or homebrew. Account or console bans are possible.</li>
  <li><strong>Avoid sudden power loss.</strong> Keep your PS5 plugged into stable power during setup and storage operations to prevent database corruption.</li>
</ul>
''')}

{callout("warning", "Volatile (Non-Persistent) Exploit", '''
<p>Every time you fully shut down or restart your PS5, the jailbreak clears from memory and the console boots back into stock firmware. Using <strong>Rest Mode</strong> with <strong>kstuff-ng</strong> keeps your loaded payloads active between gaming sessions.</p>
''')}

{callout("info", "No Piracy Policy", '''
<p>This guide is strictly for educational homebrew development, hardware preservation, and personal backups of software you legally own. We do <strong>not</strong> host, distribute, or link to pirated games, ROMs, copyrighted firmware files, or license bypasses.</p>
''')}

{continue_box("key-information.html", "Key Information")}
"""
    return {
        "slug": "index.html",
        "title": "Home",
        "seo_title": "PS5 Hacks Guide (2026) — PlayStation 5 Jailbreak, HEN, CFW, Homebrew & FPKG Guide",
        "description": "Complete PlayStation 5 jailbreak, HEN (Homebrew Enabler), homebrew, and FPKG guide for PS5, PS5 Slim & PS5 Pro (1.00–14.42) using WebKit Autoloaders, kstuff-ng, nanoDNS, ShadowMount+, and BFpilot.",
        "keywords": ["PS5 jailbreak", "PS5 hacks guide", "PlayStation 5 jailbreak", "PS5 HEN", "PS5 CFW", "PS5 Slim jailbreak", "PS5 Pro jailbreak", "PS5 homebrew", "PS5 homebrew enabler", "PS5 FPKG", "kstuff-ng", "nanoDNS", "ShadowMount+", "BFpilot", "PS5 Payload Manager", "UMTX2", "ReLapse", "ElNino"],
        "schema_type": "TechArticle",
        "priority": 1.0,
        "section_label": None,
        "is_home": True,
        "body": body,
    }


def _page_key_information() -> dict:
    body = f"""
<p>Before running any exploit on your PlayStation 5, it is important to understand how the modern modular PS5 homebrew pipeline works, how hardware revisions differ, and how to keep your console safe.</p>

<h2>How the PS5 Exploit &amp; Autoloader Pipeline Works</h2>
<p>Every PS5 setup in this guide follows a streamlined four-stage pipeline in volatile memory (RAM):</p>
<ol>
  <li><strong>Userland Entry Point:</strong> Gains initial code execution inside the built-in <strong>WebKit / User's Guide browser</strong> via <strong>PSFree / UMTX2</strong> (1.00–5.50), <strong>ReLapse</strong> (6.00–13.60), or <strong>ElNino</strong> (14.00–14.42). (Optional alternatives: Y2JB YouTube app or Lua game saves.)</li>
  <li><strong>Kernel Exploit:</strong> Escalates privileges from userland to ring-0 kernel access using <strong>UMTX2</strong> (1.00–5.50), <strong>ReLapse</strong> (6.00–13.60), <strong>ElNino</strong> (14.00–14.42), or <strong>Lapse</strong> (on Y2JB/Lua alternatives).</li>
  <li><strong>Autoloader &amp; PS5 Payload Manager:</strong> The autoloader reads <code>/data/ps5_autoloader/autoload.txt</code> (or falls back automatically if missing) and boots <strong>PS5 Payload Manager</strong> (<code>pldmgr.elf</code>, port <code>8084</code>), eliminating manual <code>.elf</code> transfers from a PC.</li>
  <li><strong>Modular Homebrew Stack:</strong> Payload Manager launches your configured payloads in order with short delays to avoid race conditions: <strong>nanoDNS</strong> (binding <code>127.0.0.1:53</code>), <strong>ShadowMount+</strong> (background game/backup auto-mounter), <strong>kstuff-ng</strong> (FPKG/FSELF/NPDRM patches + Rest Mode support), and <strong>BFpilot</strong> (browser-based file &amp; SMB manager on port <code>5905</code>).</li>
</ol>

<h2>Semi-Tethered Memory vs. Rest Mode</h2>
<p>Because the PS5's boot chain remains cryptographically verified, no permanent CFW is written to internal flash. When you:</p>
<ul>
  <li><strong>Power Off / Restart:</strong> RAM is wiped. You return to 100% stock firmware and simply re-run your Autoloader on the next boot.</li>
  <li><strong>Enter Rest Mode (recommended):</strong> System RAM stays powered, and <strong>kstuff-ng</strong> handles Rest Mode transitions so your loaded stack stays active when you wake the console back up.</li>
</ul>

<h2>Console Hardware Compatibility</h2>
<p>Every exploit path in this guide — led by <strong>WebKit + UMTX2</strong> (1.00–5.50), <strong>WebKit + ReLapse</strong> (6.00–13.60), and <strong>WebKit + ElNino</strong> (14.00–14.42), plus optional <strong>Y2JB</strong> and <strong>Lua</strong> alternatives — works on <strong>all PS5 hardware revisions</strong> (Launch, Slim, Pro, Disc Edition, and Digital Edition). No Blu-ray disc drive or disc burner is required, so your firmware version is the only factor that determines which guide to follow.</p>

{callout("warning", "Pairing a Disc Drive on PS5 Slim / Pro", '''
<p>Attaching a detachable Ultra HD disc drive to a PS5 Slim or PS5 Pro requires an online activation handshake with Sony's servers, which normally prompts a firmware update to the latest version. Do <strong>not</strong> update just to pair a drive if your console is already on an exploitable firmware.</p>
''')}

<h2>Essential Safety Rules</h2>
<ul>
  <li><strong>Never update casually:</strong> Check scene news before accepting any system software or game-disc update prompt.</li>
  <li><strong>Block Sony's servers first:</strong> Use Nomadic DNS (<code>62.210.38.117</code>) for initial WebKit/setup, or switch to loopback <code>127.0.0.1</code> paired with <strong>nanoDNS</strong> inside Payload Manager once jailbroken.</li>
  <li><strong>Keep <code>autoload.txt</code> minimal &amp; respect payload order:</strong> Keep only <code>pldmgr.elf</code> in <code>/data/ps5_autoloader/autoload.txt</code>, and let Payload Manager run <strong>nanoDNS</strong> → <strong>ShadowMount+</strong> → <strong>kstuff-ng</strong> with 1–3 second delays.</li>
  <li><strong>Back up important saves:</strong> Keep copies of critical game saves on a {affiliate_link("usb", "USB flash drive")} before restoring any system backup or experimenting with homebrew.</li>
</ul>

{callout("tip", "No Piracy Support", '''
<p>This guide documents console modification, homebrew tools, and legitimate backups of software you own. Always follow local laws regarding software and backups.</p>
''')}

{continue_box("get-started.html", "Get Started")}
"""
    return {
        "slug": "key-information.html",
        "title": "Key Information",
        "seo_title": "Key Information — How PS5 Jailbreaks, HEN & Homebrew Enablers Work",
        "description": "Learn how the PS5 jailbreak chain, HEN (Homebrew Enabler), WebKit Autoloaders, PS5 Payload Manager, nanoDNS, kstuff-ng, ShadowMount+, and BFpilot work together.",
        "keywords": ["PS5 jailbreak architecture", "PS5 HEN", "PS5 homebrew enabler", "PS5 semi-tethered jailbreak", "kstuff-ng", "PS5 Payload Manager", "PS5 FPKG"],
        "schema_type": "TechArticle",
        "priority": 0.8,
        "section_label": "Guide",
        "is_home": False,
        "body": body,
    }


def _page_get_started() -> dict:
    body = f"""
<p>This page helps you identify your exact PS5 system software version and directs you to the right exploit guide. All methods work on <strong>PS5</strong>, <strong>PS5 Slim</strong>, and <strong>PS5 Pro</strong> (both Disc and Digital Edition consoles).</p>

{callout("warning", "Keep Your Console Offline During Checks", '''
<p>You do <strong>not</strong> need an internet connection to check your firmware version. Disconnect Wi-Fi or unplug Ethernet first if you have not blocked updates yet.</p>
''')}

<h2>Section I - Checking Your System Software Version</h2>
<ol>
  <li>Turn on your PS5 and go to <strong>Settings</strong> (gear icon in the top-right corner of the home screen).</li>
  <li>Navigate to <strong>System</strong> → <strong>System Software</strong> → <strong>Console Information</strong>.</li>
  <li>Note the full <strong>System Software</strong> string shown on screen.</li>
</ol>

<p>Sony formats PS5 system software strings like this: <code>24.06-10.01.00.04-00.00.00.0.1</code></p>
<ul>
  <li><code>24.06</code> is the year/month build prefix — <strong>ignore this part</strong> for jailbreak compatibility.</li>
  <li><code>10.01</code> (the two numbers immediately after the hyphen) is your actual <strong>PS5 firmware version</strong>.</li>
</ul>

<h2>Section II - Select a Method</h2>
<p>Choose your firmware range below (or paste your full Sony string) to get the recommended path.</p>

<form id="fw-selector" class="selector-card" autocomplete="off">
  <div class="selector-title">PS5 Firmware Compatibility Finder</div>

  <div class="fw-input-row">
    <div class="field">
      <label for="fw-select">System Software Version</label>
      <select id="fw-select">
        <option value="5.50">1.00 – 5.50 (WebKit + UMTX2)</option>
        <option value="13.60">6.00 – 13.60 (WebKit + ReLapse)</option>
        <option value="14.42" selected>14.00 – 14.42 (WebKit + ElNino)</option>
        <option value="14.50">Above 14.42 (No Public Jailbreak)</option>
      </select>
    </div>
    <div class="field">
      <label for="fw-custom">Or Type Exact Version / Sony String</label>
      <input type="text" id="fw-custom" placeholder="e.g. 7.61 or 24.06-10.01.00.04">
      <div class="field-hint">Overrides the dropdown when filled in.</div>
    </div>
  </div>

  <div id="fw-result" class="selector-result status-green" aria-live="polite"></div>
</form>

<h2>Section III - Firmware Compatibility Table</h2>
<div class="table-wrap">
  <table>
    <thead>
      <tr>
        <th>Firmware Range</th>
        <th>Status</th>
        <th>Go-To Entry Point</th>
        <th>Kernel Exploit</th>
        <th>Recommended Guide</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>1.00 – 5.50</strong><br><small>e.g. 4.03, 4.51, 5.50</small></td>
        <td><span class="status-badge green">Fully Exploitable</span></td>
        <td>WebKit / User's Guide (<code>ps5-webkit-autoloader</code>)</td>
        <td>UMTX2</td>
        <td><a href="webkit-umtx.html">WebKit + UMTX</a></td>
      </tr>
      <tr>
        <td><strong>6.00 – 13.60</strong><br><small>e.g. 7.61, 10.01, 12.70, 13.60</small></td>
        <td><span class="status-badge green">Fully Exploitable</span></td>
        <td>WebKit / User's Guide (<code>ps5-webkit-autoloader</code>)</td>
        <td>ReLapse</td>
        <td><a href="webkit-relapse.html">WebKit + ReLapse</a><br><small>Alt: <a href="y2jb.html">Y2JB</a> · <a href="lua-exploit.html">Lua</a></small></td>
      </tr>
      <tr>
        <td><strong>14.00 – 14.42</strong><br><small>14.00, 14.10, 14.20, 14.22, 14.23, 14.40, 14.42</small></td>
        <td><span class="status-badge blue">Exploitable (New)</span></td>
        <td>WebKit / User's Guide (<code>BreadJS/elnino</code> + <code>eymenhuda/elnino-autoloader</code>)</td>
        <td>ElNino</td>
        <td><a href="webkit-elnino.html">WebKit + ElNino</a></td>
      </tr>
      <tr>
        <td><strong>Above 14.42</strong><br><small>e.g. 14.50+</small></td>
        <td><span class="status-badge red">Not Exploitable</span></td>
        <td>None (patched)</td>
        <td>None</td>
        <td><a href="blocking-updates.html">Block Updates</a></td>
      </tr>
    </tbody>
  </table>
</div>

{callout("info", "PS5 CFW vs. HEN (Homebrew Enabler)", '''
<p>Looking for permanent <strong>PS5 CFW</strong>? None exists today — all PS5, PS5 Slim, and PS5 Pro exploits are volatile <strong>HEN (Homebrew Enabler)</strong> setups running in RAM via <strong>kstuff-ng</strong>. Use Rest Mode to keep your stack active without re-running the exploit after every session.</p>
''')}

{callout("info", "Unified Autoloader + Payload Manager Workflow", '''
<p>Every supported exploit path in this guide launches <strong>PS5 Payload Manager</strong> (<code>pldmgr.elf</code>) automatically via <code>autoload.txt</code>. Once installed, you manage <strong>nanoDNS</strong>, <strong>kstuff-ng</strong>, <strong>ShadowMount+</strong>, and <strong>BFpilot</strong> from a single browser dashboard on port <code>8084</code>.</p>
''')}

{callout("info", "Optional Hardware Checklist", f'''
<p>No special hardware is required for WebKit exploits. If you want extra storage or offline networking gear, see <a href="recommended-gear.html">Recommended Gear</a> — including an {affiliate_link("nvme", "internal M.2 NVMe SSD")}, {affiliate_link("ssd", "external USB SSD")}, {affiliate_link("usb", "USB flash drive")}, {affiliate_link("esp", "ESP32 board")}, {affiliate_link("rpi", "Raspberry Pi")}, and {affiliate_link("cat6", "Cat6 Ethernet cable")}.</p>
''')}

{continue_box("blocking-updates.html", "Blocking Updates", "Do this before connecting your PS5 to any network or exploit host.")}
"""
    return {
        "slug": "get-started.html",
        "title": "Get Started",
        "seo_title": "Get Started — PS5 Jailbreak Firmware Compatibility Finder (1.00–14.42)",
        "description": "Check your PlayStation 5 system software version and use the interactive PS5 jailbreak compatibility finder to pick UMTX2, ReLapse, or ElNino (1.00–14.42).",
        "keywords": ["PS5 jailbreak compatibility", "PS5 firmware check", "PS5 jailbreak guide", "PS5 1.00-14.42", "UMTX2", "ReLapse", "ElNino", "PS5 homebrew"],
        "schema_type": "HowTo",
        "priority": 0.95,
        "section_label": "Guide",
        "is_home": False,
        "show_updated": True,
        "body": body,
    }


def _page_blocking_updates() -> dict:
    body = f"""
<p>Before connecting your PS5 to your home network, you must prevent Sony from automatically downloading or installing firmware updates. A single accidental update can permanently lock you out of jailbreaking.</p>

{callout("danger", "Clear Any Pending Updates Immediately", f'''
<p>If you see a queued <em>System Software Update</em> in your PS5 <strong>Downloads / Uploads</strong> menu, press {ps_btn("OPTIONS")} on it and delete it right away. Never select <em>Update and Restart</em>.</p>
''')}

<h2>Section I - Disable Automatic Updates</h2>
<ol>
  <li>Open <strong>Settings</strong> → <strong>System</strong> → <strong>System Software</strong> → <strong>System Software Update and Settings</strong>.</li>
  <li>Turn <strong>OFF</strong> <em>Download Update Files Automatically</em>.</li>
  <li>Turn <strong>OFF</strong> <em>Install Update Files Automatically</em>.</li>
  <li>Go back to <strong>Settings</strong> → <strong>System</strong> → <strong>Power Saving</strong> → <strong>Features Available in Rest Mode</strong>.</li>
  <li>Turn <strong>OFF</strong> <em>Stay Connected to the Internet</em> while you are still setting up.</li>
  <li>Go to <strong>Settings</strong> → <strong>Saved Data and Game/App Settings</strong> → <strong>Automatic Updates</strong> and turn <strong>OFF</strong> <em>Auto-Download</em> and <em>Auto-Install in Rest Mode</em>.</li>
</ol>

<h2>Section II - Configure Update-Blocking DNS</h2>
<p>System settings alone are not enough — games and system apps can still prompt updates. Choose the DNS setup that matches your workflow:</p>

<div class="table-wrap">
  <table>
    <thead>
      <tr>
        <th>DNS Setup</th>
        <th>Primary DNS</th>
        <th>Secondary DNS</th>
        <th>Best For</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>Option A: Local PC Host (<code>webkit-autoloader-host</code>)</strong></td>
        <td><em>Your PC's LAN IP</em></td>
        <td><code>0.0.0.0</code></td>
        <td>One-time setup for <strong>WebKit Autoloader</strong> (intercepts <code>manuals.playstation.net</code> in User's Guide to install the offline home screen app on 3.00–13.60).</td>
      </tr>
      <tr>
        <td><strong>Option B: Nomadic Community DNS</strong></td>
        <td><code>62.210.38.117</code></td>
        <td><code>45.56.67.85</code> <em>(or <code>0.0.0.0</code> for strict no-fallback)</em></td>
        <td>Online WebKit hosts (blocks Sony updates AND redirects <strong>User's Guide</strong> to hosts like <code>es7in1.site</code> / <code>UMTX2</code>).</td>
      </tr>
      <tr>
        <td><strong>Option C: ElNino Community DNS (14.xx)</strong></td>
        <td><code>151.80.59.238</code> <em>(or <code>45.56.67.85</code>)</em></td>
        <td><code>0.0.0.0</code></td>
        <td>One-time setup for <strong>ElNino</strong> on <strong>14.00 – 14.42</strong> (redirects <strong>User's Guide</strong> to <code>breadjs.github.io/elnino/</code> to install <code>ELNA00001</code>).</td>
      </tr>
      <tr>
        <td><strong>Option D: On-Console <code>nanoDNS</code> Loopback</strong></td>
        <td><code>127.0.0.1</code></td>
        <td><code>0.0.0.0</code></td>
        <td>Daily offline use after installing <strong>WebKit Autoloader</strong> or <strong>ElNino Autoloader</strong> (blocks Sony on cold boot until <strong>nanoDNS</strong> binds locally).</td>
      </tr>
      <tr>
        <td><strong>Option E: Self-Hosted / Router Block</strong></td>
        <td><em>Your Pi-hole / AdGuard IP</em></td>
        <td><code>0.0.0.0</code></td>
        <td>Permanent network-level blocking immune to public DNS downtime.</td>
      </tr>
    </tbody>
  </table>
</div>

<h3>How to Enter Manual DNS on PS5</h3>
<ol>
  <li>Open <strong>Settings</strong> → <strong>Network</strong> → <strong>Settings</strong> → <strong>Set Up Internet Connection</strong>.</li>
  <li>Highlight your Wi-Fi network or Wired LAN connection, press {ps_btn("OPTIONS")}, and select <strong>Advanced Settings</strong>.</li>
  <li>Set <strong>DNS Settings</strong> to <strong>Manual</strong>.</li>
  <li>Enter your chosen <strong>Primary DNS</strong> and <strong>Secondary DNS</strong> from the table above (for example <code>62.210.38.117</code> and <code>45.56.67.85</code>, or <code>127.0.0.1</code> and <code>0.0.0.0</code> once <strong>nanoDNS</strong> is set up).</li>
  <li>Leave <strong>Proxy Server</strong> set to <em>Do Not Use</em> (unless your setup requires one) and select <strong>OK</strong>.</li>
</ol>

{callout("warning", "Watch Out for ISP Transparent DNS Hijacking", '''
<p>Some ISPs silently intercept port <code>53</code> DNS queries and force them through their own resolvers even when you enter <code>62.210.38.117</code> or <code>151.80.59.238</code> manually. If your PS5 still reaches Sony update servers or loads the official User's Guide, disconnect from the internet right away and switch to <strong>Option D (<code>127.0.0.1</code> + nanoDNS)</strong> or block Sony's domains directly on your router firewall.</p>
''')}

{callout("tip", "Switching to Loopback After Installing WebKit Autoloader", '''
<p>Once <strong>WebKit Autoloader</strong> is installed on your PS5 home screen, you no longer need your PC host or Nomadic DNS. Switching to <code>127.0.0.1</code> / <code>0.0.0.0</code> with <strong>nanoDNS</strong> guarantees zero reliance on external DNS uptime. See <a href="core-payloads.html">nanoDNS &amp; kstuff-ng</a> for the exact <code>/data/nanodns/nanodns.ini</code> configuration.</p>
''')}

<h3>Domains to Block (Self-Hosted DNS / Router Rules)</h3>
<p>If you maintain your own router firewall, Pi-hole (for example on a {affiliate_link("rpi", "Raspberry Pi")}), or AdGuard Home blocklist, block or sinkhole the following Sony update domains (use wildcard blocking where supported):</p>

<div class="code-wrap">
  <div class="code-header"><span>blocklist</span><button type="button" class="copy-btn">Copy</button></div>
  <pre><code>*.update.playstation.net
*.dl.playstation.net
*.playstation.net  (optional — blocks all PSN traffic)
ena.net.playstation.net
feu01.ps5.update.playstation.net
fus01.ps5.update.playstation.net</code></pre>
</div>

<h2>Section III - Verify Updates Are Blocked</h2>
<ol>
  <li>If you ran a self-hosted DNS or router blocklist, check the query log after connecting the PS5 and confirm update requests return <code>0.0.0.0</code>, <code>NXDOMAIN</code>, or your sinkhole IP.</li>
  <li>Check <strong>Notifications</strong> → <strong>Downloads / Uploads</strong> to ensure no update file starts downloading.</li>
  <li>If your console displays <em>Cannot connect to the server</em> when checking for system software updates, your block is working properly.</li>
</ol>

{callout("warning", "Router Firewall Best Practice", f'''
<p>Even with DNS blocking and <strong>nanoDNS</strong>, the safest setup for an exploited PS5 is a router rule blocking all outbound WAN traffic for the PS5's static IP address while keeping wired {affiliate_link("cat6", "Cat6 Ethernet")} LAN traffic open for <strong>PS5 Payload Manager</strong> (port <code>8084</code>), <strong>BFpilot</strong>, and SMB shares.</p>
''')}

<h2>Continue to Your Exploit Path</h2>
<p>Once updates are blocked, start with the <strong>go-to WebKit / User's Guide</strong> path matching your firmware in <a href="get-started.html">Get Started</a>:</p>

<h3>Recommended Go-To (WebKit / User's Guide)</h3>
<div class="card-grid cols-3">
  {path_card("webkit-umtx.html", "WebKit + UMTX", "1.00 – 5.50", "green", "PSFree + UMTX2 with itsPLK/ps5-webkit-autoloader offline home screen app.")}
  {path_card("webkit-relapse.html", "WebKit + ReLapse", "6.00 – 13.60", "green", "itsPLK/ps5-webkit-autoloader with ReLapse — offline home screen app, no game or YouTube restore needed.")}
  {path_card("webkit-elnino.html", "WebKit + ElNino", "14.00 – 14.42", "blue", "BreadJS/elnino WebKit chain with Offline ElNino Autoloader (ELNA00001) for 14.xx.")}
</div>

<h3>Optional Alternatives</h3>
<div class="card-grid">
  {path_card("y2jb.html", "Y2JB Autoloader (Alt)", "4.03 – 13.60", "blue", "Optional YouTube TV V8 app autoloader if you prefer not to use WebKit.")}
  {path_card("lua-exploit.html", "Lua Autoloader (Alt)", "2.00 – 12.70+", "blue", "Optional game-save autoloader if you already own a compatible Lua title.")}
</div>
"""
    return {
        "slug": "blocking-updates.html",
        "title": "Blocking Updates",
        "seo_title": "Blocking PS5 Updates — Nomadic, ElNino & nanoDNS Settings Guide",
        "description": "Block automatic PS5 firmware updates with manual DNS settings (Nomadic 62.210.38.117, ElNino 151.80.59.238, loopback 127.0.0.1 + nanoDNS) and router rules.",
        "keywords": ["block PS5 updates", "PS5 DNS settings", "Nomadic DNS 62.210.38.117", "ElNino DNS 151.80.59.238", "PS5 nanoDNS", "PS5 jailbreak DNS"],
        "schema_type": "HowTo",
        "priority": 0.85,
        "section_label": "Guide",
        "is_home": False,
        "body": body,
    }


PAGES_GUIDE = [
    _page_index(),
    _page_key_information(),
    _page_get_started(),
    _page_blocking_updates(),
]
