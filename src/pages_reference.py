"""Extras & Reference pages: PS5 Payload Manager, Rest Mode, FAQ, Troubleshooting, Glossary, Site Nav, Credits."""

from __future__ import annotations

from src.layout import NAV_GROUPS, affiliate_link, callout, code_block, faq_item, gear_card, obf_email, ps_btn


def _page_payload_manager() -> dict:
    body = f"""
<p><strong>PS5 Payload Manager</strong> (<a href="https://github.com/itsPLK/ps5-payload-manager" target="_blank" rel="noopener">itsPLK/ps5-payload-manager</a>, <code>pldmgr.elf</code>) is the central web dashboard that replaces manual payload pushing. Once started by your Autoloader, it runs locally on port <code>8084</code> and handles installing, updating, organizing, and auto-starting every payload in your stack.</p>

<h2>Accessing the Dashboard (Via the PS5 Media Tab)</h2>
<ol>
  <li>Confirm your Autoloader finished and launched <code>pldmgr.elf</code>.</li>
  <li>Return to the PS5 home screen, switch to the <strong>Media</strong> tab, and launch <strong>PS5 Payload Manager</strong> directly — no PC, no phone, and no need to type <code>127.0.0.1</code>.</li>
</ol>

{callout("info", "Optional LAN Browser Access", '''
<p>If you ever prefer typing on a phone or computer keyboard, Payload Manager is also reachable on your local network at <code>http://&lt;PS5_IP&gt;:8084</code>.</p>
''')}

<h2>Supported Autoloaders</h2>
<p>PS5 Payload Manager pairs directly with the automated entry-point ecosystem maintained by <code>itsPLK</code> and community contributors:</p>
<div class="table-wrap">
  <table>
    <thead>
      <tr>
        <th>Autoloader</th>
        <th>Repository</th>
        <th>Entry Point</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>WebKit Autoloader</strong> <em>(Go-To)</em></td>
        <td><a href="https://github.com/itsPLK/ps5-webkit-autoloader" target="_blank" rel="noopener">itsPLK/ps5-webkit-autoloader</a></td>
        <td>User's Guide / Offline home screen app (3.00–13.60; UMTX2 &amp; ReLapse)</td>
      </tr>
      <tr>
        <td><strong>ElNino Autoloader</strong> <em>(Go-To 14.xx)</em></td>
        <td><a href="https://github.com/eymenhuda/elnino-autoloader" target="_blank" rel="noopener">eymenhuda/elnino-autoloader</a></td>
        <td>User's Guide / Offline home screen app <code>ELNA00001</code> (14.00–14.42)</td>
      </tr>
      <tr>
        <td><strong>Y2JB Autoloader</strong> <em>(Alt)</em></td>
        <td><a href="https://github.com/itsPLK/ps5-y2jb-autoloader" target="_blank" rel="noopener">itsPLK/ps5-y2jb-autoloader</a></td>
        <td>YouTube TV app (optional alternative, 4.03–13.60)</td>
      </tr>
      <tr>
        <td><strong>Lua Autoloader</strong> <em>(Alt)</em></td>
        <td><a href="https://github.com/itsPLK/ps5-lua-autoloader" target="_blank" rel="noopener">itsPLK/ps5-lua-autoloader</a></td>
        <td>Compatible Lua game save (optional alternative, 2.00–12.70+)</td>
      </tr>
    </tbody>
  </table>
</div>

<h2>Managing Repositories &amp; Updates (On-Console)</h2>
<ul>
  <li><strong>Install &amp; update directly from your PS5:</strong> Pull <strong>nanoDNS</strong>, <strong>kstuff-ng</strong>, <strong>ShadowMount+</strong>, and <strong>BFpilot</strong> directly from the built-in <strong>Repositories</strong> tab in the PS5 browser — no PC needed.</li>
  <li><strong>Custom repositories:</strong> Add extra community GitHub repositories right in the manager settings to install and track specialized homebrew tools from your console.</li>
  <li><strong>Always ready in Media:</strong> <strong>PS5 Payload Manager</strong> automatically creates an entry under your PS5 <strong>Media</strong> tab so you can open it in one tap right from your TV.</li>
</ul>

<h2>Autoloader Directory Priority (4-Tier Search)</h2>
<p>All <code>itsPLK</code> autoloaders look for <code>autoload.txt</code> in this exact priority order (highest first):</p>
<ol>
  <li><code>/mnt/usb[0-7]/ps5_autoloader_&lt;app&gt;/autoload.txt</code> <em>(app-specific USB)</em></li>
  <li><code>/data/ps5_autoloader_&lt;app&gt;/autoload.txt</code> <em>(app-specific internal)</em></li>
  <li><code>/mnt/usb[0-7]/ps5_autoloader/autoload.txt</code> <em>(generic {affiliate_link("usb", "USB drive")})</em></li>
  <li><code>/data/ps5_autoloader/autoload.txt</code> <em>(generic internal — recommended)</em></li>
</ol>
<p>If no <code>autoload.txt</code> file is found, the autoloader automatically falls back to launching the built-in <strong>PS5 Payload Manager</strong> UI.</p>

<h2>Configuring <code>autoload.txt</code>, Order &amp; Delays</h2>
<p><strong>Best practice:</strong> put <strong>only</strong> <code>pldmgr.elf</code> inside <code>/data/ps5_autoloader/autoload.txt</code>. Stacking conflicting payloads directly in the text file is a common cause of kernel panics. Instead, manage everything inside Payload Manager's <strong>Autoload</strong> tab using <strong>Autoload Delay</strong> (initial wait) and <strong>Add Delay</strong> (1–3s pauses between heavy payloads):</p>
<ol>
  <li><strong>nanoDNS</strong> — binds <code>127.0.0.1:53</code> for local overrides &amp; update blocking first.</li>
  <li><em>[Delay: 1–2s]</em></li>
  <li><strong>ShadowMount+</strong> — begins scanning <code>/data/homebrew</code> and <code>/mnt/usb*</code> and auto-mounting backups.</li>
  <li><em>[Delay: 2–3s]</em></li>
  <li><strong>kstuff-ng</strong> — applies FPKG, FSELF, NPDRM, and Rest Mode kernel patches.</li>
  <li><strong>BFpilot</strong> — optional on startup (port <code>5905</code>, tile <code>BFPL00001</code>) or launch on demand from Favorites.</li>
</ol>

{callout("warning", "If You Ever Add elfldr", '''
<p>Always place <code>elfldr</code> at the <strong>very end</strong> of your autoload list (or insert a delay right after it). Launching <code>elfldr</code> replaces the active payload listener on the fly, causing anything immediately behind it to fail.</p>
''')}

{callout("tip", "Favorites for One-Tap Launching", '''
<p>Star your most-used payloads in the <strong>Favorites</strong> tab for quick launching whenever you open <strong>PS5 Payload Manager</strong> from the PS5 <strong>Media</strong> tab.</p>
''')}

<h2>Troubleshooting the Media Tab Entry &amp; Port <code>8084</code></h2>
<p>If <strong>PS5 Payload Manager</strong> does not appear under the PS5 <strong>Media</strong> tab or fails to open, confirm your Autoloader finished and launched <code>pldmgr.elf</code> (and that your <code>autoload.txt</code> contains <code>pldmgr.elf</code> or is omitted for fallback), then return to the home screen or restart once. If using optional LAN access (<code>http://&lt;PS5_IP&gt;:8084</code>), verify both devices share the same subnet and re-check the PS5 IP under <strong>Settings → Network → Connection Status</strong>.</p>
"""
    return {
        "slug": "payload-manager.html",
        "title": "PS5 Payload Manager",
        "seo_title": "PS5 Payload Manager Guide (Port 8084) & autoload.txt Order",
        "description": "Complete guide to itsPLK/ps5-payload-manager (port 8084): supported Autoloaders, 4-tier autoload.txt priority, delays, elfldr ordering, and home screen shortcut.",
        "keywords": ["PS5 Payload Manager", "pldmgr.elf", "port 8084", "autoload.txt", "PS5 autoloader", "PS5 jailbreak", "PS5 homebrew"],
        "schema_type": "TechArticle",
        "priority": 0.8,
        "section_label": "Extras & Reference",
        "is_home": False,
        "body": body,
    }


def _page_rest_mode() -> dict:
    body = f"""
<p>Because the PS5 jailbreak is volatile (RAM-only), good Rest Mode and reboot habits keep your <strong>kstuff-ng</strong>, <strong>nanoDNS</strong>, <strong>ShadowMount+</strong>, and <strong>BFpilot</strong> setup smooth and reliable.</p>

<h2>Keeping Your Stack Alive with Rest Mode</h2>
<ol>
  <li>Close heavy games cleanly before entering Rest Mode (press {ps_btn("PS")} → highlight app → {ps_btn("OPTIONS")} → <strong>Close Game</strong>) if you experience wake-up instability.</li>
  <li>In <strong>Settings</strong> → <strong>System</strong> → <strong>Power Saving</strong> → <strong>Features Available in Rest Mode</strong>, keep <strong>Keep Application Suspended</strong> enabled and <strong>Stay Connected to the Internet</strong> disabled.</li>
  <li>Press {ps_btn("PS")} → <strong>Power</strong> → <strong>Enter Rest Mode</strong>.</li>
  <li>When waking back up, <strong>kstuff-ng</strong> handles the transition so your mounted titles and payload services remain ready.</li>
</ol>

{callout("warning", "Do Not Re-Run the Autoloader After Waking!", '''
<p>If your payloads survived Rest Mode, do <strong>not</strong> launch your WebKit Autoloader, ElNino (<code>ELNA00001</code>), Y2JB, or Lua autoloader a second time. Double-initializing <strong>kstuff-ng</strong> or other kernel patches will freeze or panic the console.</p>
''')}

<h2>Clean Reboot After a Power Loss or Freeze</h2>
<ol>
  <li>If the console shut down unexpectedly, wait 10–15 seconds before pressing the power button.</li>
  <li>Allow the PS5 to complete its <em>Repairing Console Storage</em> check without interrupting power.</li>
  <li>Let the console sit idle on the home screen for 20–30 seconds before triggering your Autoloader again.</li>
</ol>

<h2>USB Storage Hygiene (ShadowMount+ &amp; BFpilot)</h2>
<ul>
  <li>Use <strong>exFAT</strong> with an <strong>MBR</strong> partition scheme for {affiliate_link("usb", "USB flash drives")} and {affiliate_link("ssd", "external SSDs")} holding backups or Lua saves.</li>
  <li>Avoid unplugging external USB drives while <strong>ShadowMount+</strong> has a title mounted or while <strong>BFpilot</strong> is copying/extracting archives.</li>
  <li>Use <strong>BFpilot</strong>'s progress/ETA view to wait until large transfers or ZIP/RAR/7z extractions finish before putting the PS5 into Rest Mode.</li>
</ul>

<h2>Returning to Stock Firmware</h2>
<p>Because no permanent CFW is written to internal flash, returning to normal stock behavior is simple:</p>
<ol>
  <li>Perform a full <strong>Restart</strong> or <strong>Turn Off PS5</strong> (not Rest Mode) to clear all payloads from memory.</li>
  <li>Remove any home screen launcher tiles (such as <strong>BFpilot</strong> <code>BFPL00001</code> or <strong>PS5 Payload Manager</strong>) if desired.</li>
  <li>If you plan to connect to PSN or sell the console, perform a full <strong>Reset PS5</strong> under <strong>Settings</strong> → <strong>System</strong> → <strong>System Software</strong> → <strong>Reset Options</strong> after backing up anything you care about.</li>
</ol>
"""
    return {
        "slug": "rest-mode-maintenance.html",
        "title": "Rest Mode & Maintenance",
        "seo_title": "PS5 Rest Mode & Maintenance — Keep kstuff-ng & Homebrew Active",
        "description": "Keep your PS5 jailbreak, kstuff-ng, nanoDNS, ShadowMount+, and BFpilot active through Rest Mode, handle clean reboots, and safely return to stock firmware.",
        "keywords": ["PS5 rest mode jailbreak", "PS5 kstuff-ng rest mode", "PS5 homebrew maintenance", "PS5 return to stock", "ShadowMount+ USB exFAT"],
        "schema_type": "TechArticle",
        "priority": 0.75,
        "section_label": "Extras & Reference",
        "is_home": False,
        "body": body,
    }


def _page_emulators() -> dict:
    body = f"""
<p>Native PlayStation 5 homebrew emulators run directly on-console using the PS5's AMD GPU and DualSense controller. An active jailbreak stack (including <strong>kstuff-ng</strong>) is required before launching any emulator package or homebrew folder.</p>

{callout("danger", "Anti-Piracy & Legal Warning", '''
<p>This guide is strictly for educational homebrew development, hardware preservation, and personal backups of software you legally own. While emulator software itself is legal, downloading copyrighted game ROMs, ISOs, console BIOS images, or decryption keys you do not own is illegal. We do <strong>not</strong> host, distribute, or link to ROMs, BIOS files, or pirated games — always dump your own legally owned cartridges, discs, and system files.</p>
''')}

<h2>Recommended Emulators (One per System)</h2>
<div class="table-wrap">
  <table>
    <thead>
      <tr>
        <th>System(s)</th>
        <th>Emulator</th>
        <th>Repository</th>
        <th>Notes</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>Multi-System Retro (33 cores)</strong></td>
        <td>RetroArch PS5</td>
        <td><a href="https://github.com/mihawk-99/PS5_RetroArch" target="_blank" rel="noopener">mihawk-99/PS5_RetroArch</a></td>
        <td>Multi-system retro frontend supporting 33 classic cores (NES, SNES, GBA, Genesis, etc.).</td>
      </tr>
      <tr>
        <td><strong>PlayStation 1 (PS1)</strong></td>
        <td>PSSwanStation</td>
        <td><a href="https://github.com/Press5elect/PSSwanStation" target="_blank" rel="noopener">Press5elect/PSSwanStation</a></td>
        <td>Native PS5 port of SwanStation; requires your own legally dumped PS1 BIOS.</td>
      </tr>
      <tr>
        <td><strong>PlayStation 2 (PS2)</strong></td>
        <td>PS5SX2</td>
        <td><a href="https://github.com/Swordpdf/PS5SX2" target="_blank" rel="noopener">Swordpdf/PS5SX2</a></td>
        <td>Native PS5 port of PCSX2; requires your own legally dumped PS2 BIOS.</td>
      </tr>
      <tr>
        <td><strong>PlayStation 3 (PS3)</strong></td>
        <td>KB-RPCS3</td>
        <td><a href="https://github.com/kamb205/KB-RPCS3" target="_blank" rel="noopener">kamb205/KB-RPCS3</a></td>
        <td>Early alpha — source repo only, no public release download yet.</td>
      </tr>
      <tr>
        <td><strong>Original Xbox</strong></td>
        <td>OGBox</td>
        <td><a href="https://github.com/Press5elect/OGBox" target="_blank" rel="noopener">Press5elect/OGBox</a></td>
        <td>Native Original Xbox emulator for PS5.</td>
      </tr>
      <tr>
        <td><strong>Xbox 360</strong></td>
        <td>PS5X360</td>
        <td><a href="https://github.com/BrinooTk/PS5X360" target="_blank" rel="noopener">BrinooTk/PS5X360</a></td>
        <td>Native Xbox 360 emulator for PS5.</td>
      </tr>
      <tr>
        <td><strong>GameCube &amp; Wii</strong></td>
        <td>Porpoise</td>
        <td><a href="https://github.com/elripalda/Porpoise" target="_blank" rel="noopener">elripalda/Porpoise</a></td>
        <td>Dedicated Dolphin-based GameCube and Wii emulator for PS5.</td>
      </tr>
      <tr>
        <td><strong>Wii U, 3DS, DS &amp; Switch</strong></td>
        <td>Nightshade</td>
        <td><a href="https://github.com/Oliv3rmoon/Nightshade" target="_blank" rel="noopener">Oliv3rmoon/Nightshade</a></td>
        <td>Actively updated multi-Nintendo emulator suite.</td>
      </tr>
    </tbody>
  </table>
</div>

<h2>Running &amp; Managing Emulators on PS5</h2>
<ul>
  <li>Ensure your exploit and <strong>kstuff-ng</strong> stack is active before launching homebrew emulators (see <a href="core-payloads.html">nanoDNS &amp; kstuff-ng</a>).</li>
  <li>Transfer your own legally dumped backups and BIOS files using <strong>BFpilot</strong> (port <code>5905</code> / SMB2/3) or an <strong>exFAT</strong> (MBR) {affiliate_link("usb", "USB flash drive")}. Check each repository's README for exact folder paths, firmware support, and release format (<code>.pkg</code> or homebrew folder for <strong>ShadowMount+</strong>).</li>
  <li>Experimental and high-end emulators (such as PS3, Xbox 360, or Switch) are under active development — check each GitHub repository's compatibility notes and release page before expecting full-speed gameplay.</li>
</ul>
"""
    return {
        "slug": "emulators.html",
        "title": "Emulators",
        "seo_title": "PS5 Emulators — RetroArch, PS1, PS2, PS3, Xbox & Nintendo Homebrew",
        "description": "Curated list of native PlayStation 5 homebrew emulators (one per system) with GitHub links: RetroArch PS5, PSSwanStation, PS5SX2, KB-RPCS3, OGBox, PS5X360, Porpoise, and Nightshade.",
        "keywords": ["PS5 emulators", "PS5 RetroArch", "PS5 PS2 emulator", "PS5SX2", "PSSwanStation", "KB-RPCS3", "OGBox", "PS5X360", "Porpoise PS5", "Nightshade PS5", "PS5 homebrew"],
        "schema_type": "TechArticle",
        "priority": 0.8,
        "section_label": "Extras & Reference",
        "is_home": False,
        "show_updated": True,
        "body": body,
    }


def _page_recommended_gear() -> dict:
    body = f"""
<p>All WebKit-based PS5 guides work with zero extra hardware. If you want faster transfers, expanded storage, offline WebKit hosting, or always-on DNS update blocking, these optional accessories fit directly into the workflows on this site.</p>

{callout("info", "Affiliate Disclosure", "<p><strong>As an Amazon Associate I earn from qualifying purchases.</strong> Product links below point to Amazon at no extra cost to you and help support this site without banner ads.</p>")}

<h2>Storage &amp; Backups</h2>
<div class="card-grid">
  {gear_card("nvme", "Internal PS5 M.2 NVMe SSD", "Internal Storage", "blue", "Expands your PS5 internal storage at full PCIe Gen4 speed for installed games, homebrew, and large ShadowMount+ libraries under /data/homebrew.")}
  {gear_card("heatsink", "PS5 M.2 NVMe Heatsink", "Thermal Cooling", "amber", "Low-profile PS5-compatible heatsink for bare M.2 NVMe SSDs to keep temperatures safe inside the PS5 expansion bay.")}
  {gear_card("ssd", "External USB SSD", "ShadowMount+", "green", "Fast external exFAT storage for mounting game backups, .ffpkg / .ffpfs containers, and large ROM libraries via ShadowMount+ without filling internal flash.")}
  {gear_card("usb", "USB Flash Drive", "Y2JB / Lua / Saves", "green", "Handy exFAT/FAT32 (MBR) thumb drive for Y2JB system backups, Lua modified saves, manual autoload.txt files, emulator BIOS dumps, and personal save backups.")}
</div>

<h2>Networking &amp; Offline Hosting</h2>
<div class="card-grid">
  {gear_card("esp", "ESP32 Development Board", "Offline WebKit", "blue", "Optional standalone microcontroller for self-hosting WebKit Autoloader (UMTX2 / ReLapse) completely offline without needing a PC or external DNS.")}
  {gear_card("rpi", "Raspberry Pi", "Pi-hole / AdGuard", "green", "Runs 24/7 network-level DNS update blocking via Pi-hole or AdGuard Home so Sony update servers stay sinkholed even if your ISP hijacks public DNS.")}
  {gear_card("cat6", "Cat6 Ethernet Cable", "Fast LAN / SMB", "blue", "Wired gigabit LAN link for faster, drop-free BFpilot web uploads, SMB2/3 NAS transfers, and reliable PS5 Payload Manager access.")}
</div>

<h2>Quick Setup Notes</h2>
<ul>
  <li>Format external USB SSDs and USB flash drives as <strong>exFAT</strong> with an <strong>MBR</strong> partition table (not NTFS or GPT).</li>
  <li>Confirm internal M.2 NVMe drives include a {affiliate_link("heatsink", "compatible heatsink")} before installing into the PS5 expansion slot.</li>
  <li>Pair a wired Cat6 connection with a static LAN IP and router WAN block for maximum update safety.</li>
</ul>
"""
    return {
        "slug": "recommended-gear.html",
        "title": "Recommended Gear",
        "seo_title": "Recommended PS5 Homebrew Gear — SSDs, USB Drives, ESP32 & Pi-hole",
        "description": "Optional recommended hardware for PlayStation 5 jailbreak and homebrew setups: internal M.2 NVMe SSD, external USB SSD, exFAT USB flash drive, ESP32 board, Raspberry Pi, and Cat6 Ethernet cable.",
        "keywords": ["PS5 homebrew gear", "PS5 external SSD ShadowMount+", "PS5 M.2 NVMe SSD", "PS5 USB exFAT", "PS5 ESP32 WebKit", "PS5 Pi-hole Raspberry Pi", "PS5 Cat6 Ethernet"],
        "schema_type": "TechArticle",
        "priority": 0.8,
        "section_label": "Extras & Reference",
        "is_home": False,
        "show_updated": True,
        "body": body,
    }


def _page_faq() -> dict:
    items = [
        faq_item(
            "Can I downgrade my PS5 firmware?",
            "<p><strong>No.</strong> Sony's PS5 boot chain enforces hardware anti-rollback checks. There is no software or hardware method to downgrade a PS5 to an earlier firmware version. Never update if you want to keep or wait for a jailbreak.</p>",
        ),
        faq_item(
            "What is the highest publicly jailbroken PS5 firmware?",
            "<p>Public browser-based jailbreaks reach up to <strong>14.42</strong> via <strong>ElNino</strong> (<code>14.00 – 14.42</code>), with <strong>ReLapse</strong> covering <code>6.00 – 13.60</code> and <strong>UMTX2</strong> covering <code>1.00 – 5.50</code>. Firmware above <strong>14.42</strong> currently has no public jailbreak.</p>",
        ),
        faq_item(
            "Can you jailbreak PS5 14.42, 14.40, or 14.20?",
            "<p><strong>Yes.</strong> <strong>WebKit + ElNino</strong> supports PS5, PS5 Slim, and PS5 Pro firmware <code>14.00</code>, <code>14.10</code>, <code>14.20</code>, <code>14.22</code>, <code>14.23</code>, <code>14.40</code>, and <code>14.42</code>. Follow the <a href='webkit-elnino.html'>PS5 14.00–14.42 ElNino jailbreak guide</a>, install <code>ELNA00001</code> for offline launches, and pair it with <a href='https://github.com/Fenix46/kstuff-ng-14.xx' target='_blank' rel='noopener'>Fenix46/kstuff-ng-14.xx</a> (not the 1.00–13.60 build).</p>",
        ),
        faq_item(
            "Does PS5 have permanent CFW (Custom Firmware)?",
            "<p><strong>No.</strong> Because Sony's boot chain remains cryptographically verified, there is no permanent PS5 CFW that persists across full reboots. Instead, modern PS5 setups use a volatile, memory-resident <strong>HEN (Homebrew Enabler)</strong> stack — <strong>nanoDNS</strong>, <strong>ShadowMount+</strong>, <strong>kstuff-ng</strong>, and <strong>BFpilot</strong> — kept active between sessions with Rest Mode.</p>",
        ),
        faq_item(
            "What is the best PS5 DNS to block system updates?",
            f"<p>For daily offline use after installing a WebKit or ElNino Autoloader, loopback <strong>Primary DNS <code>127.0.0.1</code> / Secondary <code>0.0.0.0</code></strong> paired with <strong>nanoDNS</strong> is the safest choice because blocking runs locally on-console. For one-time User's Guide redirects, use <strong>Nomadic DNS</strong> (<code>62.210.38.117</code> / <code>45.56.67.85</code>) on 1.00–5.50 or <strong>ElNino DNS</strong> (<code>151.80.59.238</code> / <code>45.56.67.85</code>) on 14.00–14.42. See <a href='blocking-updates.html'>Blocking Updates</a> for full steps. For permanent network-level blocking, you can also run Pi-hole or AdGuard Home on a {affiliate_link('rpi', 'Raspberry Pi')}.</p>",
        ),
        faq_item(
            "How do PS5 FPKGs and ShadowMount+ backups work?",
            f"<p><strong>kstuff-ng</strong> enables fake-signed executables (FSELFs) and FPKGs in memory, while <strong>ShadowMount+</strong> scans <code>/data/homebrew/</code> and <code>/mnt/usb0/homebrew/</code> (or <code>/mnt/usb1/homebrew/</code>) one level deep to auto-mount legitimate game backups from internal storage (including an {affiliate_link('nvme', 'internal M.2 NVMe SSD')}) or an {affiliate_link('ssd', 'external USB SSD')} and container formats (UFS, exFAT, PFS, <code>.ffpkg</code>, <code>.ffpfs</code>). Always load <strong>ShadowMount+</strong> <em>before</em> <strong>kstuff-ng</strong> with a 2–3 second delay in PS5 Payload Manager's Autoload tab.</p>",
        ),
        faq_item(
            "Which exploit should I use — WebKit, ElNino, Y2JB, or Lua?",
            "<p><strong>Start with the WebKit / User's Guide path</strong> matching your firmware: <a href='webkit-umtx.html'>WebKit + UMTX2</a> for <strong>1.00 – 5.50</strong>, <a href='webkit-relapse.html'>WebKit + ReLapse</a> for <strong>6.00 – 13.60</strong>, and <a href='webkit-elnino.html'>WebKit + ElNino</a> for <strong>14.00 – 14.42</strong>. All three support offline home screen autoloader apps launching <strong>PS5 Payload Manager</strong>. Y2JB and Lua are optional alternatives.</p>",
        ),
        faq_item(
            "Why does ElNino sometimes show no-observer-client or fail on the first try?",
            "<p>Because ElNino is a newer 14.xx WebKit + kernel exploit chain, occasional retries or <code>no-observer-client</code> errors are normal (and vary across Fat/Slim/Pro revisions). Reboot the PS5, clear browser cookies and website data, wait 20–30 seconds on the home screen, and try again — then install <code>ELNA00001</code> for more consistent offline launches.</p>",
        ),
        faq_item(
            "Do I need a PC to install or update payloads?",
            "<p><strong>No.</strong> Once your Autoloader launches <strong>PS5 Payload Manager</strong> (<code>pldmgr.elf</code>), open it directly from the PS5 <strong>Media</strong> tab (no URL typing needed) to install, update, and auto-start <strong>nanoDNS</strong>, <strong>kstuff-ng</strong>, <strong>ShadowMount+</strong>, and <strong>BFpilot</strong> right from the built-in <strong>Repositories</strong> tab — no PC or manual <code>.elf</code> transfers required.</p>",
        ),
        faq_item(
            "What do nanoDNS, kstuff-ng, ShadowMount+, and BFpilot each do?",
            "<ul><li><strong>nanoDNS</strong> (<code>drakmor/nanoDNS</code>): Lightweight on-console DNS proxy for local overrides and blocking Sony update servers.</li><li><strong>kstuff-ng</strong>: Kernel &amp; shell patches enabling FPKGs, FSELFs, NPDRM licenses, and Rest Mode handling — use <a href='https://github.com/EchoStretch/kstuff-ng' target='_blank' rel='noopener'>EchoStretch/kstuff-ng</a> on <strong>1.00–13.60</strong> and <a href='https://github.com/Fenix46/kstuff-ng-14.xx' target='_blank' rel='noopener'>Fenix46/kstuff-ng-14.xx</a> on <strong>14.00–14.42</strong>.</li><li><strong>ShadowMount+</strong> (<code>drakmor/ShadowMountPlus</code>): Background auto-mounter &amp; library manager for backups and converted FPKGs/folders (UFS, exFAT, PFS, compressed PFS).</li><li><strong>BFpilot</strong> (<code>ItsBlurf/BFpilot</code>): Browser-based file manager with upload/download ETA, ZIP/RAR/7z extraction, SMB2/3 shares, and home screen tile (<code>BFPL00001</code>).</li></ul>",
        ),
        faq_item(
            "Should I use Nomadic DNS (62.210.38.117) or nanoDNS (127.0.0.1)?",
            "<p>Use <strong>Nomadic DNS</strong> (Primary <code>62.210.38.117</code> / Secondary <code>45.56.67.85</code> or <code>0.0.0.0</code>) when you need the User's Guide redirect for WebKit hosts like <code>es7in1.site</code> / <code>UMTX2</code>. For Autoloader setups (Y2JB, Lua), switch to <strong>Primary DNS <code>127.0.0.1</code> / Secondary <code>0.0.0.0</code></strong> paired with <strong>nanoDNS</strong> so blocking runs 100% locally on-console without relying on public DNS uptime.</p>",
        ),
        faq_item(
            "Why should /data/ps5_autoloader/autoload.txt only contain pldmgr.elf?",
            "<p>Stacking multiple payloads directly in <code>autoload.txt</code> often causes race conditions or conflicting kernel patches. Putting only <code>pldmgr.elf</code> in <code>autoload.txt</code> lets <strong>PS5 Payload Manager</strong> handle order, 1–3s delays, updates, and conflict-free startup from its web UI on port <code>8084</code>.</p>",
        ),
        faq_item(
            "Does restoring a Y2JB system backup erase my PS5 data?",
            f"<p><strong>Yes.</strong> Using <strong>Settings → System → System Software → Backup and Restore → Restore PS5</strong> overwrites current console user data and accounts. Back up any personal saves to a {affiliate_link('usb', 'USB flash drive')} first, or use Path B (<code>download0.dat</code> update only) if you already have the compatible YouTube app installed.</p>",
        ),
        faq_item(
            "Will I get banned from PlayStation Network (PSN)?",
            "<p>Keep your PS5 offline and block Sony's servers with both router/DNS rules and <strong>nanoDNS</strong>. Going online with exploited firmware or signing into PSN while homebrew is installed risks an account or console ban.</p>",
        ),
        faq_item(
            "Can jailbreaking brick my PS5?",
            "<p>PS5 exploits are semi-tethered and live in volatile RAM, so brick risk is much lower than permanent flash CFW on older consoles. Still, avoid abrupt power loss during storage operations or archive extraction.</p>",
        ),
        faq_item(
            "Why does my jailbreak disappear when I turn off the PS5?",
            "<p>No permanent bootloader exploit exists, so payloads live in memory only. A cold boot returns to stock firmware. Use <strong>Rest Mode</strong> (supported by <strong>kstuff-ng</strong>) to keep your stack active between sessions.</p>",
        ),
        faq_item(
            "Does this work on PS5 Digital Edition and PS5 Pro?",
            "<p>Yes, on exploitable firmware (<strong>1.00 – 14.42</strong>). All paths in this guide (<strong>WebKit + UMTX2</strong>, <strong>WebKit + ReLapse</strong>, <strong>WebKit + ElNino</strong>, plus optional <strong>Y2JB Autoloader</strong> and <strong>Lua Autoloader</strong>) work across Launch, Slim, Pro, Disc, and Digital Edition consoles with no disc drive required.</p>",
        ),
        faq_item(
            "Does this guide support piracy or provide copyrighted games?",
            "<p><strong>No.</strong> This guide is strictly for educational homebrew development, hardware preservation, and legitimate backups of software you personally own. We do not host, distribute, or link to pirated games, ROMs, or copyrighted Sony firmware files.</p>",
        ),
        faq_item(
            "How do I uninstall everything and go back to stock?",
            "<p>Fully restart or power off your PS5 to clear RAM, remove any home screen launcher tiles (like BFpilot or Payload Manager), and optionally reset the console in System Settings if you plan to connect to PSN or update.</p>",
        ),
    ]
    body = f"""
<p>Answers to the most common questions about PS5 jailbreaking, Autoloaders, PS5 Payload Manager, nanoDNS, kstuff-ng, ShadowMount+, and BFpilot.</p>
{"".join(items)}
"""
    return {
        "slug": "faq.html",
        "title": "FAQ",
        "seo_title": "PS5 Jailbreak FAQ — Downgrading, HEN, FPKG, PSN Safety & Firmware",
        "description": "Frequently asked questions about PS5 jailbreaking (1.00–14.42), downgrading, HEN, FPKG support, PSN bans, ElNino, ReLapse, nanoDNS, kstuff-ng, and Rest Mode.",
        "keywords": ["PS5 jailbreak FAQ", "can I downgrade PS5", "PS5 HEN", "PS5 FPKG", "PS5 ElNino FAQ", "PS5 PSN ban", "PS5 jailbreak safe"],
        "schema_type": "FAQPage",
        "priority": 0.85,
        "section_label": "Extras & Reference",
        "is_home": False,
        "show_updated": True,
        "body": body,
    }


def _page_troubleshooting() -> dict:
    body = f"""
<p>Use this page to diagnose common issues with Autoloaders, <strong>PS5 Payload Manager</strong>, <strong>nanoDNS</strong>, <strong>kstuff-ng</strong>, <strong>ShadowMount+</strong>, and <strong>BFpilot</strong>.</p>

<h2>Autoloader &amp; PS5 Payload Manager Issues</h2>
<h3><code>autoload.txt</code> finishes without launching <code>pldmgr.elf</code></h3>
<ul>
  <li>Verify the filename is spelled exactly <code>pldmgr.elf</code> and matches the path listed in your <code>autoload.txt</code>.</li>
  <li>Check that the {affiliate_link("usb", "USB flash drive")} (for Lua USB layouts) is formatted <strong>exFAT</strong> or <strong>FAT32</strong> with an <strong>MBR</strong> partition table (not GPT).</li>
  <li>Re-check the exact directory hierarchy required by your specific autoloader repo (<code>ps5-y2jb-autoloader</code> or <code>ps5-lua-autoloader</code>).</li>
</ul>

<h3>PS5 Payload Manager does not appear in the Media tab or fails to load</h3>
<ul>
  <li>Ensure the autoloader succeeded and displayed a launch notification for <code>pldmgr.elf</code>.</li>
  <li>If the entry does not show up in the <strong>Media</strong> tab right away, return to the home screen or wait a few seconds (or reboot and re-run your autoloader).</li>
  <li>If using optional LAN access (<code>http://&lt;PS5_IP&gt;:8084</code>) from a phone or PC, confirm both devices share the same local subnet (no Guest Wi-Fi isolation) and verify the PS5 IP under <strong>Settings → Network → Connection Status</strong>.</li>
</ul>

<h2>ElNino (<code>14.00 – 14.42</code>) Issues</h2>
<h3><code>no-observer-client</code> error or exploit fails to complete</h3>
<ul>
  <li>Reboot your PS5 cleanly, clear browser cookies and website data in Settings, wait <strong>20–30 seconds</strong> on the home screen, and relaunch <strong>User's Guide</strong> (or <code>ELNA00001</code>).</li>
  <li>14.xx stability can differ between original "Fat", Slim, and Pro models — 2 to 3 retries can be normal.</li>
</ul>

<h3>ElNino DNS (<code>151.80.59.238</code> / <code>45.56.67.85</code>) opens Sony's manual</h3>
<ul>
  <li>Your ISP may be hijacking port <code>53</code> DNS, or the public host may be under heavy load. Try the alternate DNS IP (<code>45.56.67.85</code>), verify Secondary DNS is <code>0.0.0.0</code>, or check for an ISP DNS block.</li>
</ul>

<h3><code>ELNA00001</code> shortcut does not work immediately after install</h3>
<ul>
  <li><strong>Reboot your PS5 once</strong> after installing the Offline ElNino Autoloader so the shortcut and cached files register properly.</li>
</ul>

<h3>Kernel panic after loading <code>kstuff-ng</code> on 14.xx</h3>
<ul>
  <li>Use <a href="https://github.com/Fenix46/kstuff-ng-14.xx" target="_blank" rel="noopener">Fenix46/kstuff-ng-14.xx</a> for <strong>14.00 – 14.42</strong> (not the <code>1.00–13.60</code> <code>EchoStretch/kstuff-ng</code> build), and confirm no second <code>kstuff</code> instance is already running.</li>
</ul>

<h2>WebKit Autoloader &amp; ReLapse Issues</h2>
<h3>User's Guide does not load <code>webkit-autoloader-host</code></h3>
<ul>
  <li>Confirm your PS5 Manual <strong>Primary DNS</strong> matches your PC's exact local IP address (and Secondary DNS is <code>0.0.0.0</code>).</li>
  <li>Allow the Python script/executable through your PC firewall on your private LAN for <strong>port 53 (UDP/TCP DNS)</strong> and <strong>port 80 (HTTP)</strong>.</li>
  <li>Make sure your PC and PS5 are on the same local subnet (not isolated by Guest Wi-Fi / AP isolation).</li>
</ul>

<h3>WebKit Autoloader home screen shortcut fails right after install</h3>
<ul>
  <li><strong>Reboot your PS5 once</strong> after the installer completes so the home screen app registers cleanly.</li>
  <li>On cold boots, wait <strong>20–30 seconds</strong> on the home screen before launching the app.</li>
</ul>

<h3>ReLapse randomly freezes or shuts off the PS5</h3>
<ul>
  <li>Kernel exploits using race conditions occasionally panic. Wait 10 seconds, power back on (let storage repair finish if shown), wait 20–30 seconds on the home screen, and retry the <strong>WebKit Autoloader</strong> app.</li>
</ul>

<h2>WebKit / Y2JB / Lua Entry Issues</h2>
<h3>WebKit "There is not enough free system memory" loop</h3>
<ul>
  <li>Press {ps_btn("○")} to dismiss — seeing 1–3 pop-ups before success is normal on PSFree/UMTX2.</li>
  <li>If it loops endlessly, close the User's Guide, clear cache, re-cache the host, wait 30 seconds after reboot, and retry.</li>
</ul>

<h3>YouTube prompts to update or sign in (Y2JB Autoloader)</h3>
<ul>
  <li>Press {ps_btn("○")} to cancel — never accept an app update prompt.</li>
  <li>Double-check your PS5 Proxy Server IP/port and make sure your PC firewall allows inbound LAN traffic on that port.</li>
</ul>

<h2>DNS &amp; Update-Blocking Issues</h2>
<h3>Nomadic DNS (<code>62.210.38.117</code>) still reaches Sony or opens the official User's Guide</h3>
<ul>
  <li>Your ISP may be using <strong>transparent DNS hijacking</strong> (forcing port <code>53</code> traffic through its own servers), or the public DNS server may be temporarily down.</li>
  <li>Disconnect from the internet immediately and switch to <strong><code>127.0.0.1</code> / <code>0.0.0.0</code> with nanoDNS</strong> or block Sony's domains directly in your router firewall (or via Pi-hole on a {affiliate_link("rpi", "Raspberry Pi")}).</li>
</ul>

<h3>PS5 says "No Internet" on cold boot after setting DNS to <code>127.0.0.1</code></h3>
<ul>
  <li><strong>This is normal.</strong> Until your Autoloader launches <strong>nanoDNS</strong>, nothing is listening on <code>127.0.0.1:53</code> — protecting your console completely before the jailbreak activates.</li>
</ul>

<h2>nanoDNS &amp; kstuff-ng Issues</h2>
<h3>Payloads fail midway through Payload Manager's Autoload list</h3>
<ul>
  <li>Add a <strong>1–2 second delay</strong> after <code>nanoDNS</code> and a <strong>2–3 second delay</strong> after <code>ShadowMount+</code> (before <code>kstuff-ng</code>) using <strong>Add Delay</strong> in the Autoload tab.</li>
  <li>If <code>elfldr</code> is in your autoload list, move it to the <strong>very end</strong> (or put a delay immediately after it) because it replaces the active listener socket on the fly.</li>
</ul>

<h3>System hangs or kernel panics right after loading kstuff-ng</h3>
<ul>
  <li>Make sure you are <strong>not</strong> loading two instances of <code>kstuff</code> (or re-running your autoloader after waking from Rest Mode).</li>
  <li>Confirm your <code>kstuff.elf</code> release from <code>EchoStretch/kstuff-ng</code> explicitly supports your exact PS5 firmware version.</li>
</ul>

<h3>Local sites or LAN tools fail to resolve with nanoDNS running</h3>
<ul>
  <li>Open <code>/data/nanodns/nanodns.ini</code> via <strong>BFpilot</strong> (<code>http://&lt;PS5_IP&gt;:5905/</code>) and verify your <code>[overrides]</code> wildcard rules are not blocking local hostnames.</li>
</ul>

<h3>Y2JB <code>download0.dat</code> does not trigger the exploit</h3>
<ul>
  <li>Verify the installed YouTube app matches the required version (for example <code>v01.000.003</code> for firmware 4.03–12.40).</li>
  <li>Confirm <code>download0.dat</code> is placed in the exact Title ID folder for your region (<code>/user/download/PPSA01650/</code>, <code>PPSA01651/</code>, or <code>PPSA01652/</code>).</li>
</ul>

<h2>ShadowMount+ Issues</h2>
<h3>Game backups or FPKGs do not appear / fail to mount</h3>
<ul>
  <li>Verify <strong>ShadowMount+</strong> loaded <em>before</em> <strong>kstuff-ng</strong> (with a 2–3s delay) in Payload Manager's Autoload tab.</li>
  <li>Keep folders <strong>one level deep</strong> (e.g. <code>/data/homebrew/PPSA12345/</code> or <code>/mnt/usb0/homebrew/PPSA12345/</code>) with <code>eboot.bin</code> inside — do not nest an extra parent folder.</li>
  <li>If using custom <code>scanpath=</code> lines in <code>config.ini</code>, confirm your external drive matches the port number (<code>/mnt/usb0</code> vs <code>/mnt/usb1</code>).</li>
  <li>Confirm {affiliate_link("ssd", "external USB drives")} are formatted <strong>exFAT</strong> (not NTFS) with an <strong>MBR</strong> partition scheme.</li>
</ul>

<h2>BFpilot Issues</h2>
<h3>BFpilot web UI (port <code>5905</code>) fails to load or <code>BFPL00001</code> tile is missing</h3>
<ul>
  <li>Confirm <strong>BFpilot</strong> is running inside <strong>PS5 Payload Manager</strong> (or added to your Autoload tab).</li>
  <li>Access <code>http://&lt;PS5_IP&gt;:5905/</code> from a PC/phone on the same LAN, or <code>http://127.0.0.1:5905/</code> directly from the PS5.</li>
  <li>If the <code>BFPL00001</code> home screen tile does not appear immediately, return to the home screen or re-register it using the latest <code>ItsBlurf/BFpilot</code> release.</li>
</ul>

<h3>SMB2/3 network share fails to connect</h3>
<ul>
  <li>Verify the server supports <strong>SMB2 or SMB3</strong> (legacy SMB1 is not supported).</li>
  <li>Double-check share name, username/password, and firewall rules on the host PC or NAS.</li>
  <li>For large multi-GB transfers over SMB2/3 or BFpilot, use a wired {affiliate_link("cat6", "Cat6 Ethernet cable")} rather than Wi-Fi for stable throughput.</li>
</ul>
"""
    return {
        "slug": "troubleshooting.html",
        "title": "Troubleshooting",
        "seo_title": "PS5 Jailbreak Troubleshooting — ElNino, ReLapse, DNS & kstuff-ng Fixes",
        "description": "Fix common PS5 jailbreak errors: ElNino no-observer-client, WebKit memory loops, ISP DNS hijacking, autoload delays, kstuff-ng panics, ShadowMount+ mounts, and BFpilot.",
        "keywords": ["PS5 jailbreak troubleshooting", "ElNino no-observer-client", "PS5 DNS not working", "PS5 kstuff-ng crash", "ShadowMount+ not showing games", "BFpilot port 5905"],
        "schema_type": "TechArticle",
        "priority": 0.8,
        "section_label": "Extras & Reference",
        "is_home": False,
        "show_updated": True,
        "body": body,
    }


def _page_glossary() -> dict:
    terms = [
        ("Autoloader", "Automated PS5 exploit package (go-to: ps5-webkit-autoloader & eymenhuda/elnino-autoloader ELNA00001; optional alternatives: ps5-y2jb-autoloader, ps5-lua-autoloader) that executes a kernel exploit and launches PS5 Payload Manager or autoload.txt without manual .elf transfers."),
        ("autoload.txt", "Configuration file read by Autoloaders and managed by PS5 Payload Manager to launch payloads automatically in a defined order (e.g. nanoDNS → ShadowMount+ → kstuff-ng)."),
        ("BFpilot", "Lightweight, browser-based PS5 file manager (ItsBlurf/BFpilot, port 5905, tile BFPL00001) supporting copy/move/upload/download with speed & ETA, ZIP/AES-ZIP/RAR/7z extraction, and SMB2/3 shares."),
        ("CFW", "Custom Firmware. Permanent, boot-time system software modification (not currently available on PS5, which uses volatile memory-resident payloads instead)."),
        ("download0.dat", "Payload trigger file placed inside the YouTube app directory (/user/download/PPSA0165*/) to run Y2JB Autoloader on PS5."),
        ("ElNino", "WebKit + kernel exploit chain (BreadJS/elnino) supporting PS5 and PS5 Pro firmware 14.00 – 14.42 (14.00, 14.10, 14.20, 14.22, 14.23, 14.40, 14.42). Pairs with Offline ElNino Autoloader (eymenhuda/elnino-autoloader, ELNA00001) and PS5 Payload Manager."),
        ("es7in1", "Multi-exploit PS5/PS4 host platform (es7in1.site) maintained by EchoStretch, commonly reached via Nomadic DNS User's Guide redirects."),
        ("exFAT", f"File system supported by PS5 {affiliate_link('usb', 'USB flash drives')} and {affiliate_link('ssd', 'external USB SSDs')} for files larger than 4 GB. Recommended with an MBR partition table for backups, ShadowMount+, and Lua saves."),
        ("FPKG", "Fake Package. Unsigned or converted package usable when kstuff-ng signature patches are active (or mounted via ShadowMount+)."),
        ("FSELF", "Fake Signed ELF. Executable binary patched to run under kstuff-ng signature bypasses."),
        ("HEN (Homebrew Enabler)", "Volatile, memory-resident modification state that enables unsigned PS5 homebrew, FSELFs, and FPKGs until the console cold-boots (provided here via modular payloads like kstuff-ng rather than a single monolith)."),
        ("Kernel Exploit", "Vulnerability granting elevated ring-0 access to the PS5 operating system kernel (examples: UMTX, Lapse, ReLapse)."),
        ("Kernel Panic", "Fatal OS crash that immediately powers off or reboots the console, typically caused by a race-condition failure or duplicate kernel patches."),
        ("kstuff-ng", "Next-generation PS5 kernel and shell patch payload enabling FPKGs, FSELFs, NPDRM licenses, and Rest Mode handling. Use EchoStretch/kstuff-ng for 1.00–13.60 and Fenix46/kstuff-ng-14.xx for 14.00–14.42."),
        ("Lapse", "Kernel exploit targeting PS5 firmware up to 10.01 when paired with a userland entry point such as Y2JB or Lua."),
        ("Lua Exploit", "Save-data userland exploit leveraging Lua-scripted game engines to execute code from a modified save file (used by ps5-lua-autoloader)."),
        ("nanoDNS", "Lightweight on-console DNS proxy server payload (drakmor/nanoDNS, config /data/nanodns/nanodns.ini) bound to 127.0.0.1:53 to block Sony update/telemetry domains while forwarding normal lookups."),
        ("Nomadic DNS", "Community update-blocking and User's Guide redirect DNS server (Primary 62.210.38.117 / Secondary 45.56.67.85 or 0.0.0.0) used for WebKit setup."),
        ("NPDRM", "PlayStation digital rights management license layer handled/patched by kstuff-ng for running backed-up content."),
        ("PS5 Payload Manager", "PS5 payload dashboard (itsPLK/ps5-payload-manager, pldmgr.elf) that creates a direct entry in the PS5 Media tab (plus optional LAN port 8084) for installing, updating, favoriting, and auto-loading payloads via autoload.txt."),
        ("PSFree", "Modern WebKit userland exploit used on lower PS5 firmware (1.00–5.50) alongside UMTX."),
        ("ReLapse", "WebKit/JSC + aio_multi_wait kernel use-after-free exploit chain enabling jailbreak access on PS5 and PS5 Pro firmware up to 13.60 (integrated into ps5-webkit-autoloader)."),
        ("Semi-Tethered", "Jailbreak state that persists through Rest Mode (with kstuff-ng) but clears completely when the console is powered off or restarted."),
        ("ShadowMount+", "Background auto-mounter payload and library manager (drakmor/ShadowMountPlus) for mounting game backups and converted FPKGs/folders (UFS, exFAT, PFS, compressed PFS)."),
        ("SMB2/3", "Modern Server Message Block network file-sharing protocol supported by BFpilot for browsing NAS/PC shares and remote packages."),
        ("UMTX / UMTX2", "Kernel exploit widely used on PS5 firmware 1.00–5.50 (with UMTX2 by idlesauce integrating PSFree and streamlined payload loading)."),
        ("Userland Entry Point", "Initial sandboxed code execution vector (WebKit, Y2JB, Lua) required before triggering a kernel exploit."),
        ("WebKit Autoloader", "Offline home screen app (itsPLK/ps5-webkit-autoloader) installed via User's Guide or ELF installer that runs UMTX2 (3.00–5.50) or ReLapse (6.00–13.60) and boots PS5 Payload Manager with zero external DNS needed."),
        ("Y2JB", "Optional alternative userland exploit leveraging the PS5 YouTube TV app (V8 JavaScript engine), used by ps5-y2jb-autoloader on 4.03–13.60."),
    ]
    terms.sort(key=lambda pair: pair[0].lower())

    letters = []
    seen = set()
    entries_html = []
    for term, definition in terms:
        first = term[0].upper()
        anchor = ""
        if first not in seen:
            seen.add(first)
            letters.append(first)
            anchor = f' id="letter-{first}"'
        entries_html.append(
            f'<div class="glossary-entry"{anchor}><dt>{term}</dt><dd>{definition}</dd></div>'
        )

    alpha_bar = "".join(f'<a href="#letter-{ch}">{ch}</a>' for ch in letters)
    body = f"""
<p>Alphabetical reference of common PS5 homebrew, exploit, and payload terms used throughout this guide.</p>
<div class="alpha-bar" aria-label="Jump to letter">{alpha_bar}</div>
<dl>{"".join(entries_html)}</dl>
"""
    return {
        "slug": "glossary.html",
        "title": "Glossary",
        "seo_title": "PS5 Jailbreak & Homebrew Glossary — HEN, FPKG, kstuff-ng, ElNino, ReLapse",
        "description": "Alphabetical glossary of PS5 jailbreak and homebrew terms: Autoloader, BFpilot, ElNino, FPKG, FSELF, HEN (Homebrew Enabler), kstuff-ng, nanoDNS, ReLapse, ShadowMount+, UMTX2.",
        "keywords": ["PS5 jailbreak glossary", "PS5 HEN meaning", "PS5 FPKG", "kstuff-ng", "ElNino", "ReLapse", "UMTX2", "ShadowMount+", "BFpilot", "nanoDNS"],
        "schema_type": "DefinedTermSet",
        "priority": 0.75,
        "section_label": "Extras & Reference",
        "is_home": False,
        "body": body,
    }


def _page_site_navigation() -> dict:
    sections = []
    for group in NAV_GROUPS:
        links = "".join(
            f'<li><a href="{item.slug}">{item.title}</a>'
            + (f' <span class="status-badge blue">{item.badge}</span>' if item.badge else "")
            + "</li>"
            for item in group.items
        )
        sections.append(f"<h2>{group.label}</h2><ul>{links}</ul>")

    body = (
        "<p>Complete directory of every page on PS5 Hacks Guide.</p>"
        + "".join(sections)
        + '<h2>Legal &amp; Site Info</h2><ul><li><a href="privacy-policy.html">Privacy Policy</a></li></ul>'
    )
    return {
        "slug": "site-navigation.html",
        "title": "Site Navigation",
        "seo_title": "Site Navigation — Complete PS5 Jailbreak & Homebrew Guide Index",
        "description": "Complete directory of every PlayStation 5 jailbreak, WebKit Autoloader, HEN, homebrew, FPKG, and troubleshooting page on PS5 Hacks Guide.",
        "keywords": ["PS5 Hacks Guide index", "PS5 jailbreak guide sitemap", "PS5 homebrew pages"],
        "schema_type": "TechArticle",
        "priority": 0.6,
        "section_label": "Extras & Reference",
        "is_home": False,
        "body": body,
    }


def _page_credits() -> dict:
    body = f"""
<p>This guide exists thanks to the open documentation standards pioneered by the hacks.guide community and the developers and security researchers advancing the PlayStation 5 homebrew ecosystem.</p>

<h2>Guide Format Inspiration</h2>
<ul>
  <li><a href="https://www.hacks.guide/" target="_blank" rel="noopener">www.hacks.guide</a> — Console modding documentation format and layout inspiration</li>
</ul>

<h2>PS5 Homebrew &amp; Research Ecosystem</h2>
<ul>
  <li><strong>BreadJS, Ascend, GK1899, sidharthify &amp; contributors</strong> — <code>ElNino</code> (<code>14.00 – 14.42</code>)</li>
  <li><strong>eymenhuda</strong> — <a href="https://github.com/eymenhuda/elnino-autoloader" target="_blank" rel="noopener">elnino-autoloader</a> (Offline ElNino Autoloader <code>ELNA00001</code>)</li>
  <li><strong>itsPLK</strong> — <code>ps5-webkit-autoloader</code>, <code>ps5-payload-manager</code>, <code>ps5-y2jb-autoloader</code>, and <code>ps5-lua-autoloader</code></li>
  <li><strong>drakmor</strong> — <code>nanoDNS</code> and <code>ShadowMountPlus</code> (ShadowMount+)</li>
  <li><strong>EchoStretch, sleirsgoevy, Pharaoh2k &amp; contributors</strong> — <code>kstuff-ng</code> (<code>1.00–13.60</code>) and <code>es7in1.site</code></li>
  <li><strong>Fenix46</strong> — <code>kstuff-ng-14.xx</code> (firmware <code>14.00–14.42</code>)</li>
  <li><strong>idlesauce</strong> — <code>UMTX2</code> WebKit + kernel exploit host</li>
  <li><strong>Nomadic</strong> — Update-blocking &amp; User's Guide redirect DNS (<code>62.210.38.117</code>)</li>
  <li><strong>MODDED WARFARE</strong> — Clear, step-by-step PS5 setup tutorials (including <a href="https://www.youtube.com/watch?v=HqF1rmvA2iE" target="_blank" rel="noopener">ReLapse 13.60 or lower</a>), DNS workflows, and community testing</li>
  <li><strong>ItsBlurf</strong> — <code>BFpilot</code> browser-based PS5 file manager (port <code>5905</code>)</li>
  <li><strong>Gezine</strong> — <code>Y2JB</code> YouTube TV V8 exploit framework</li>
  <li><strong>John Törnblom</strong> — Open PS5 payload SDK and ELF loader foundation</li>
  <li><strong>mihawk-99, Press5elect, Swordpdf, kamb205, BrinooTk, elripalda &amp; Oliv3rmoon</strong> — Native PS5 <a href="emulators.html">homebrew emulators</a> (<code>RetroArch PS5</code>, <code>PSSwanStation</code>, <code>PS5SX2</code>, <code>KB-RPCS3</code>, <code>OGBox</code>, <code>PS5X360</code>, <code>Porpoise</code>, <code>Nightshade</code>)</li>
  <li><strong>TheFlow0, SpecterDev, ChendoChap, Znullptr, abc &amp; scene researchers</strong> — Core WebKit, UMTX, Lapse/ReLapse, and Lua research</li>
</ul>

<h2>Contact &amp; Feedback</h2>
<p>Have questions, suggestions, or corrections? Email {obf_email()} <em>(no piracy or game requests)</em>.</p>

{callout("info", "Disclaimer", '''
<p>PS5 Hacks Guide is an independent educational/reference documentation project. It is not affiliated with Sony Interactive Entertainment or PlayStation. Always obtain software legally and never use modding tools to cheat in online multiplayer games.</p>
''')}
"""
    return {
        "slug": "credits.html",
        "title": "Credits",
        "seo_title": "Credits — PS5 Jailbreak & Homebrew Developers",
        "description": "Credits and acknowledgments for PS5 Hacks Guide, www.hacks.guide format inspiration, and PS5 jailbreak and homebrew developers.",
        "keywords": ["PS5 jailbreak credits", "PS5 homebrew developers", "BreadJS", "eymenhuda", "itsPLK", "drakmor", "EchoStretch", "ItsBlurf"],
        "schema_type": "TechArticle",
        "priority": 0.5,
        "section_label": "Extras & Reference",
        "is_home": False,
        "body": body,
    }


def _page_privacy_policy() -> dict:
    body = f"""
<p><em>Last updated: December 26, 2026</em></p>
<p>PS5 Hacks Guide (<code>https://ps5hacks.com</code>) is a static documentation website. This Privacy Policy explains how minimal browser storage and affiliate links (Amazon Associates) interact with your visit.</p>

<h2>Information We Collect</h2>
<p>We do <strong>not</strong> offer user accounts, contact forms, newsletters, or server-side tracking databases, and we do not directly collect or store your personal information.</p>

<h2>Browser Storage (Local Preferences)</h2>
<p>Your browser stores two small, non-personal preference values locally on your device so the site works smoothly:</p>
<ul>
  <li><code>localStorage</code> (<code>ps5hacks-theme</code>) — remembers your Light or Dark mode selection.</li>
  <li><code>sessionStorage</code> (<code>ps5hacks-selected-exploit</code>) — remembers your selected exploit path during the current tab session so bottom <em>Previous / Next</em> links stay aligned.</li>
</ul>

<h2>Amazon Associates Affiliate Disclosure</h2>
<p><strong>As an Amazon Associate I earn from qualifying purchases.</strong></p>
<p>Selected hardware links on this website (such as USB flash drives, external and internal SSDs, M.2 heatsinks, ESP32 boards, Raspberry Pi hardware, and Cat6 Ethernet cables) are Amazon affiliate links (<code>link.amazon</code>). Clicking these links directs you to Amazon, which may use cookies to track qualifying purchases at no additional cost to you.</p>
<ul>
  <li>Affiliate commissions help cover domain and hosting costs without running intrusive banner or pop-up ads.</li>
  <li>Amazon operates under its own privacy practices; see the <a href="https://www.amazon.com/gp/help/customer/display.html?nodeId=GX7NJQ4ZB8MHFRNJ" target="_blank" rel="noopener">Amazon Privacy Notice</a> for details.</li>
</ul>

<h2>External Links</h2>
<p>This guide links to open-source repositories (such as GitHub) and reference videos. Those third-party websites operate under their own privacy policies and terms.</p>

<h2>Anti-Piracy &amp; Non-Affiliation Notice</h2>
<p>PS5 Hacks Guide is an independent educational reference project and is not affiliated with Sony Interactive Entertainment or PlayStation. We strictly oppose piracy and do not host, distribute, or link to pirated games, ROMs, or copyrighted system software files.</p>

<h2>Contact</h2>
<p>For privacy questions, corrections, or general feedback about this website, email {obf_email()}.</p>
"""
    return {
        "slug": "privacy-policy.html",
        "title": "Privacy Policy",
        "seo_title": "Privacy Policy — PS5 Hacks Guide",
        "description": "Privacy Policy for PS5 Hacks Guide (ps5hacks.com), covering local browser preferences, Amazon Associates affiliate disclosure, external links, and anti-piracy notice.",
        "keywords": ["PS5 Hacks Guide privacy policy", "ps5hacks.com privacy", "Amazon Associates affiliate disclosure"],
        "schema_type": "TechArticle",
        "priority": 0.4,
        "section_label": "Extras & Reference",
        "is_home": False,
        "body": body,
    }


def _page_404() -> dict:
    body = """
<p>The page you requested could not be found. It may have been moved, renamed, or the link may have a typo.</p>
<div class="hero-actions" style="margin: 18px 0 24px;">
  <button type="button" class="btn btn-primary" data-open-search>Search the Guide (Ctrl+K)</button>
  <a class="btn btn-secondary" href="index.html">Go to Home</a>
</div>
<h2>Popular PS5 Jailbreak Guides</h2>
<ul>
  <li><a href="get-started.html">Get Started — Firmware Compatibility Finder (1.00–14.42)</a></li>
  <li><a href="webkit-umtx.html">WebKit + UMTX2 Guide (1.00–5.50)</a></li>
  <li><a href="webkit-relapse.html">WebKit + ReLapse Guide (6.00–13.60)</a></li>
  <li><a href="webkit-elnino.html">WebKit + ElNino Guide (14.00–14.42)</a></li>
  <li><a href="faq.html">FAQ — Downgrading, CFW vs HEN, DNS &amp; FPKGs</a></li>
  <li><a href="site-navigation.html">Complete Site Navigation</a></li>
</ul>
"""
    return {
        "slug": "404.html",
        "title": "Page Not Found",
        "seo_title": "404 — Page Not Found | PS5 Hacks Guide",
        "description": "Page not found on PS5 Hacks Guide. Search or jump straight to PS5 jailbreak guides for firmware 1.00–14.42.",
        "keywords": ["PS5 Hacks Guide", "404"],
        "schema_type": "TechArticle",
        "robots_meta": "noindex, follow",
        "section_label": None,
        "is_home": False,
        "body": body,
    }


PAGE_404 = _page_404()

PAGES_REFERENCE = [
    _page_payload_manager(),
    _page_rest_mode(),
    _page_emulators(),
    _page_recommended_gear(),
    _page_faq(),
    _page_troubleshooting(),
    _page_glossary(),
    _page_site_navigation(),
    _page_credits(),
    _page_privacy_policy(),
]
