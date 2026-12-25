(function () {
  "use strict";

  // 1. Theme toggle
  var THEME_KEY = "ps5hacks-theme";
  var themeBtn = document.getElementById("theme-toggle");

  function applyTheme(theme) {
    document.documentElement.setAttribute("data-theme", theme);
    if (themeBtn) {
      themeBtn.setAttribute(
        "aria-label",
        theme === "dark" ? "Switch to light mode" : "Switch to dark mode"
      );
      themeBtn.setAttribute(
        "title",
        theme === "dark" ? "Switch to light mode" : "Switch to dark mode"
      );
    }
  }

  var initialTheme =
    document.documentElement.getAttribute("data-theme") || "light";
  applyTheme(initialTheme);

  if (themeBtn) {
    themeBtn.addEventListener("click", function () {
      var current =
        document.documentElement.getAttribute("data-theme") === "dark"
          ? "dark"
          : "light";
      var next = current === "dark" ? "light" : "dark";
      try {
        localStorage.setItem(THEME_KEY, next);
      } catch (e) {}
      applyTheme(next);
    });
  }

  // 2. Mobile sidebar drawer
  var sidebar = document.getElementById("sidebar");
  var sidebarToggle = document.getElementById("sidebar-toggle");
  var sidebarBackdrop = document.getElementById("sidebar-backdrop");

  function setSidebarOpen(open) {
    if (!sidebar || !sidebarBackdrop) return;
    sidebar.classList.toggle("open", open);
    sidebarBackdrop.classList.toggle("open", open);
    if (sidebarToggle) {
      sidebarToggle.setAttribute("aria-expanded", open ? "true" : "false");
    }
  }

  if (sidebarToggle) {
    sidebarToggle.addEventListener("click", function () {
      setSidebarOpen(!sidebar.classList.contains("open"));
    });
  }
  if (sidebarBackdrop) {
    sidebarBackdrop.addEventListener("click", function () {
      setSidebarOpen(false);
    });
  }

  // 3. Instant Search Modal (uses window.PS5_SEARCH_INDEX for file:// compatibility)
  var searchModal = document.getElementById("search-modal");
  var searchTrigger = document.getElementById("search-trigger");
  var searchInput = document.getElementById("search-input");
  var searchResults = document.getElementById("search-results");
  var searchClose = document.getElementById("search-esc");
  var activeIndex = -1;
  var currentMatches = [];

  function escapeHtml(str) {
    return String(str)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function escapeRegex(str) {
    return str.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
  }

  function highlightText(text, terms) {
    var safe = escapeHtml(text);
    terms.forEach(function (term) {
      if (term.length < 2) return;
      var re = new RegExp("(" + escapeRegex(escapeHtml(term)) + ")", "gi");
      safe = safe.replace(re, "<mark>$1</mark>");
    });
    return safe;
  }

  function renderSearch(query) {
    if (!searchResults) return;
    var index = Array.isArray(window.PS5_SEARCH_INDEX)
      ? window.PS5_SEARCH_INDEX
      : [];
    var q = (query || "").trim().toLowerCase();

    if (!q) {
      currentMatches = [];
      activeIndex = -1;
      searchResults.innerHTML =
        '<div class="search-empty">Type to search ElNino, ReLapse, UMTX2, Autoloaders, Payload Manager, nanoDNS, kstuff-ng, ShadowMount+, BFpilot, FAQ, and troubleshooting…</div>';
      return;
    }

    var terms = q.split(/\s+/).filter(Boolean);
    var scored = [];

    for (var i = 0; i < index.length; i++) {
      var item = index[i];
      var titleL = (item.title || "").toLowerCase();
      var headingL = (item.heading || "").toLowerCase();
      var textL = (item.text || "").toLowerCase();
      var score = 0;
      var matchedAll = true;

      for (var t = 0; t < terms.length; t++) {
        var term = terms[t];
        var inHeading = headingL.indexOf(term) !== -1;
        var inTitle = titleL.indexOf(term) !== -1;
        var inText = textL.indexOf(term) !== -1;
        if (!inHeading && !inTitle && !inText) {
          matchedAll = false;
          break;
        }
        if (inHeading) score += 8;
        if (inTitle) score += 5;
        if (inText) score += 2;
      }

      if (matchedAll) {
        scored.push({ item: item, score: score });
      }
    }

    scored.sort(function (a, b) {
      return b.score - a.score;
    });

    currentMatches = scored.slice(0, 14).map(function (s) {
      return s.item;
    });
    activeIndex = currentMatches.length > 0 ? 0 : -1;

    if (currentMatches.length === 0) {
      searchResults.innerHTML =
        '<div class="search-empty">No results found for <strong>' +
        escapeHtml(query) +
        "</strong>.</div>";
      return;
    }

    var html = currentMatches
      .map(function (item, idx) {
        var snippet = item.text || "";
        var pos = snippet.toLowerCase().indexOf(terms[0]);
        if (pos > 60) {
          snippet = "…" + snippet.slice(pos - 50);
        }
        if (snippet.length > 140) {
          snippet = snippet.slice(0, 140) + "…";
        }
        var cls = idx === activeIndex ? "search-result selected" : "search-result";
        return (
          '<a class="' +
          cls +
          '" href="' +
          escapeHtml(item.url) +
          '" data-idx="' +
          idx +
          '">' +
          '<div class="search-result-top">' +
          '<span class="search-result-title">' +
          highlightText(item.heading || item.title, terms) +
          "</span>" +
          '<span class="search-result-page">' +
          escapeHtml(item.title) +
          "</span>" +
          "</div>" +
          '<div class="search-result-snippet">' +
          highlightText(snippet, terms) +
          "</div>" +
          "</a>"
        );
      })
      .join("");

    searchResults.innerHTML = html;
  }

  function openSearch() {
    if (!searchModal) return;
    searchModal.classList.add("open");
    renderSearch(searchInput ? searchInput.value : "");
    if (searchInput) {
      setTimeout(function () {
        searchInput.focus();
        searchInput.select();
      }, 10);
    }
  }

  function closeSearch() {
    if (!searchModal) return;
    searchModal.classList.remove("open");
  }

  function updateSearchSelection() {
    if (!searchResults) return;
    var items = searchResults.querySelectorAll(".search-result");
    items.forEach(function (el, idx) {
      var selected = idx === activeIndex;
      el.classList.toggle("selected", selected);
      if (selected) {
        el.scrollIntoView({ block: "nearest" });
      }
    });
  }

  if (searchTrigger) searchTrigger.addEventListener("click", openSearch);
  document.querySelectorAll("[data-open-search]").forEach(function (el) {
    el.addEventListener("click", function (ev) {
      ev.preventDefault();
      openSearch();
    });
  });
  if (searchClose) searchClose.addEventListener("click", closeSearch);
  if (searchModal) {
    searchModal.addEventListener("click", function (ev) {
      if (ev.target === searchModal) closeSearch();
    });
  }
  try {
    var urlParams = new URLSearchParams(window.location.search);
    var initialQuery = urlParams.get("q");
    if (initialQuery && initialQuery.trim()) {
      if (searchInput) searchInput.value = initialQuery.trim();
      openSearch();
    }
  } catch (e) {}
  if (searchInput) {
    searchInput.addEventListener("input", function () {
      renderSearch(searchInput.value);
    });
    searchInput.addEventListener("keydown", function (ev) {
      if (ev.key === "ArrowDown") {
        ev.preventDefault();
        if (currentMatches.length > 0) {
          activeIndex = (activeIndex + 1) % currentMatches.length;
          updateSearchSelection();
        }
      } else if (ev.key === "ArrowUp") {
        ev.preventDefault();
        if (currentMatches.length > 0) {
          activeIndex =
            (activeIndex - 1 + currentMatches.length) % currentMatches.length;
          updateSearchSelection();
        }
      } else if (ev.key === "Enter") {
        if (activeIndex >= 0 && currentMatches[activeIndex]) {
          ev.preventDefault();
          window.location.href = currentMatches[activeIndex].url;
          closeSearch();
        }
      }
    });
  }

  document.addEventListener("keydown", function (ev) {
    var isTyping =
      ev.target &&
      (ev.target.tagName === "INPUT" ||
        ev.target.tagName === "TEXTAREA" ||
        ev.target.tagName === "SELECT" ||
        ev.target.isContentEditable);

    if ((ev.ctrlKey || ev.metaKey) && ev.key.toLowerCase() === "k") {
      ev.preventDefault();
      openSearch();
    } else if (!isTyping && ev.key === "/") {
      ev.preventDefault();
      openSearch();
    } else if (ev.key === "Escape") {
      closeSearch();
      setSidebarOpen(false);
    }
  });

  // 5. Code copy buttons
  document.querySelectorAll(".copy-btn").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var wrap = btn.closest(".code-wrap");
      var codeEl = wrap ? wrap.querySelector("pre code") : null;
      if (!codeEl) return;
      var text = codeEl.textContent || "";

      function done() {
        btn.textContent = "Copied!";
        btn.classList.add("copied");
        setTimeout(function () {
          btn.textContent = "Copy";
          btn.classList.remove("copied");
        }, 1600);
      }

      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(text).then(done).catch(function () {
          fallbackCopy(text, done);
        });
      } else {
        fallbackCopy(text, done);
      }
    });
  });

  function fallbackCopy(text, cb) {
    var ta = document.createElement("textarea");
    ta.value = text;
    ta.style.position = "fixed";
    ta.style.opacity = "0";
    document.body.appendChild(ta);
    ta.select();
    try {
      document.execCommand("copy");
      cb();
    } catch (e) {}
    document.body.removeChild(ta);
  }

  // 6. Tabbed panels (with OS preference sync)
  document.querySelectorAll(".tabs").forEach(function (tabGroup) {
    var buttons = tabGroup.querySelectorAll(".tab-btn");
    var panels = tabGroup.querySelectorAll(".tab-panel");

    buttons.forEach(function (btn) {
      btn.addEventListener("click", function () {
        var targetKey = btn.getAttribute("data-tab");
        var syncKey = btn.getAttribute("data-sync");

        if (syncKey) {
          document.querySelectorAll('.tab-btn[data-sync="' + syncKey + '"]').forEach(function (otherBtn) {
            var group = otherBtn.closest(".tabs");
            if (!group) return;
            var key = otherBtn.getAttribute("data-tab");
            group.querySelectorAll(".tab-btn").forEach(function (b) {
              var active = b.getAttribute("data-tab") === key;
              b.classList.toggle("active", active);
              b.setAttribute("aria-selected", active ? "true" : "false");
            });
            group.querySelectorAll(".tab-panel").forEach(function (p) {
              p.classList.toggle("active", p.getAttribute("data-tab") === key);
            });
          });
        } else {
          buttons.forEach(function (b) {
            var active = b === btn;
            b.classList.toggle("active", active);
            b.setAttribute("aria-selected", active ? "true" : "false");
          });
          panels.forEach(function (p) {
            p.classList.toggle("active", p.getAttribute("data-tab") === targetKey);
          });
        }
      });
    });
  });

  // 7. Right TOC scroll-spy
  var tocLinks = Array.prototype.slice.call(
    document.querySelectorAll(".toc-link")
  );
  if (tocLinks.length > 0 && "IntersectionObserver" in window) {
    var headings = tocLinks
      .map(function (link) {
        var id = (link.getAttribute("href") || "").replace(/^#/, "");
        return id ? document.getElementById(id) : null;
      })
      .filter(Boolean);

    var observer = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) {
            var id = entry.target.id;
            tocLinks.forEach(function (link) {
              link.classList.toggle(
                "active",
                link.getAttribute("href") === "#" + id
              );
            });
          }
        });
      },
      { rootMargin: "-70px 0px -70% 0px", threshold: 0.1 }
    );

    headings.forEach(function (h) {
      observer.observe(h);
    });
  }

  // 7. Exploit-aware Prev/Next guide flow (persists chosen exploit in sessionStorage)
  var EXPLOIT_KEY = "ps5hacks-selected-exploit";
  var EXPLOIT_PAGES = {
    "webkit-umtx.html": "WebKit + UMTX",
    "webkit-relapse.html": "WebKit + ReLapse",
    "webkit-elnino.html": "WebKit + ElNino",
    "y2jb.html": "Y2JB Autoloader (Alt)",
    "lua-exploit.html": "Lua Autoloader (Alt)"
  };

  function saveSelectedExploit(slug) {
    if (!EXPLOIT_PAGES[slug]) return;
    try {
      sessionStorage.setItem(
        EXPLOIT_KEY,
        JSON.stringify({ slug: slug, title: EXPLOIT_PAGES[slug] })
      );
    } catch (e) {}
  }

  function clearSelectedExploit() {
    try {
      sessionStorage.removeItem(EXPLOIT_KEY);
    } catch (e) {}
  }

  function getSelectedExploit() {
    try {
      var raw = sessionStorage.getItem(EXPLOIT_KEY);
      if (!raw) return null;
      var parsed = JSON.parse(raw);
      if (parsed && parsed.slug && EXPLOIT_PAGES[parsed.slug]) {
        return { slug: parsed.slug, title: EXPLOIT_PAGES[parsed.slug] };
      }
    } catch (e) {}
    return null;
  }

  // 8. Interactive PS5 Firmware Compatibility Finder (get-started.html)
  var selector = document.getElementById("fw-selector");
  if (selector) {
    var fwSelect = document.getElementById("fw-select");
    var fwCustom = document.getElementById("fw-custom");
    var resultBox = document.getElementById("fw-result");

    // Parses "10.01", "7.61", or Sony build string "24.06-10.01.00.04-00.00.00.0.1"
    function parseFirmware(raw) {
      if (!raw) return null;
      var s = String(raw).trim();
      if (!s) return null;

      var sonyMatch = s.match(/^\d{2}\.\d{2}-(\d{1,2})\.(\d{2})/);
      if (sonyMatch) {
        return parseInt(sonyMatch[1], 10) * 100 + parseInt(sonyMatch[2], 10);
      }

      var simpleMatch = s.match(/^(\d{1,2})(?:\.(\d{1,2}))?/);
      if (simpleMatch) {
        var major = parseInt(simpleMatch[1], 10);
        var minorRaw = simpleMatch[2] || "00";
        if (minorRaw.length === 1) minorRaw = minorRaw + "0";
        return major * 100 + parseInt(minorRaw, 10);
      }
      return null;
    }

    function formatFw(code) {
      var major = Math.floor(code / 100);
      var minor = String(code % 100).padStart(2, "0");
      return major + "." + minor;
    }

    function renderResult() {
      if (!resultBox) return;
      var raw =
        fwCustom && fwCustom.value.trim()
          ? fwCustom.value.trim()
          : fwSelect
          ? fwSelect.value
          : "";
      var fw = parseFirmware(raw);

      if (fw === null || fw < 100 || fw > 2999) {
        resultBox.className = "selector-result status-blue";
        resultBox.innerHTML =
          '<div class="result-head"><h4>Enter a valid firmware version</h4></div>' +
          '<p class="result-desc">Pick your System Software range from the dropdown or paste your full Sony string (for example <code>24.06-10.01.00.04</code> or <code>7.61</code>).</p>';
        return;
      }

      var fwText = formatFw(fw);
      var data;
      if (fw <= 550) {
        data = {
          cls: "status-green",
          badgeCls: "green",
          badge: "Fully Exploitable",
          title: "WebKit + UMTX2 (ps5-webkit-autoloader)",
          desc:
            "PS5 " +
            fwText +
            " works on all PS5 models using the hidden User's Guide / WebKit browser — the fastest go-to method with no special app or game required.",
          notes: [
            "Recommended: WebKit (PSFree) + UMTX2 via Nomadic DNS (62.210.38.117) or itsPLK/ps5-webkit-autoloader offline home screen app (3.00–5.50).",
            "Boots straight into PS5 Payload Manager (port 8084) to manage nanoDNS, kstuff-ng, ShadowMount+, and BFpilot.",
            "Optional alternatives: Y2JB Autoloader (4.03–5.50) or Lua Autoloader (2.00–5.50)."
          ],
          primaryHref: "blocking-updates.html",
          primaryText: "Step 1: Block Updates First",
          secondaryHref: "webkit-umtx.html",
          secondaryText: "Jump to WebKit + UMTX Guide →"
        };
      } else if (fw <= 1360) {
        data = {
          cls: "status-green",
          badgeCls: "green",
          badge: "Fully Exploitable",
          title: "WebKit + ReLapse (ps5-webkit-autoloader)",
          desc:
            "PS5 " +
            fwText +
            " works on all PS5 and PS5 Pro models using itsPLK/ps5-webkit-autoloader and the ReLapse WebKit + kernel exploit chain (6.00 – 13.60) — no YouTube backup restore or special game required.",
          notes: [
            "Recommended: One-time User's Guide setup via webkit-autoloader-host installs a fully offline WebKit Autoloader app on your home screen.",
            "ReLapse covers firmware up to 13.60 (with 6.00/6.02/6.50 offsets integrated) and launches PS5 Payload Manager (port 8084).",
            "Optional alternatives: Y2JB Autoloader (y2jb.html) or Lua Autoloader (lua-exploit.html, up to ~12.70+)."
          ],
          primaryHref: "blocking-updates.html",
          primaryText: "Step 1: Block Updates First",
          secondaryHref: "webkit-relapse.html",
          secondaryText: "Jump to WebKit + ReLapse Guide →"
        };
      } else if (fw <= 1442) {
        data = {
          cls: "status-blue",
          badgeCls: "blue",
          badge: "Exploitable (New)",
          title: "WebKit + ElNino (BreadJS/elnino)",
          desc:
            "PS5 " +
            fwText +
            " is supported by ElNino — the browser-based WebKit + kernel exploit chain covering 14.00, 14.10, 14.20, 14.22, 14.23, 14.40, and 14.42.",
          notes: [
            "Recommended: Trigger ElNino via User's Guide using DNS 151.80.59.238 or 45.56.67.85 (Secondary 0.0.0.0).",
            "Install the Offline ElNino Autoloader (ELNA00001) via PS5 Payload Manager so future boots launch offline from your home screen.",
            "14.xx support is newer: use Fenix46/kstuff-ng-14.xx — not the 1.00–13.60 build."
          ],
          primaryHref: "blocking-updates.html",
          primaryText: "Step 1: Block Updates First",
          secondaryHref: "webkit-elnino.html",
          secondaryText: "Jump to WebKit + ElNino Guide →"
        };
      } else {
        data = {
          cls: "status-red",
          badgeCls: "red",
          badge: "Not Exploitable",
          title: "No Public Jailbreak Available",
          desc:
            "PS5 " +
            fwText +
            " is above the publicly exploitable range (14.42 via ElNino). There is currently no public userland or kernel exploit for this firmware.",
          notes: [
            "PS5 firmware CANNOT be downgraded under any circumstances.",
            "DO NOT update further if you hope to jailbreak in the future.",
            "Disable automatic updates and configure update-blocking DNS settings right now."
          ],
          primaryHref: "blocking-updates.html",
          primaryText: "Block Future Updates →",
          secondaryHref: "faq.html",
          secondaryText: "Read the FAQ"
        };
      }

      var notesHtml = data.notes
        .map(function (n) {
          return "<li>" + escapeHtml(n) + "</li>";
        })
        .join("");

      resultBox.className = "selector-result " + data.cls;
      resultBox.innerHTML =
        '<div class="result-head">' +
        "<h4>" +
        escapeHtml(data.title) +
        "</h4>" +
        '<span class="status-badge ' +
        data.badgeCls +
        '">' +
        escapeHtml(data.badge) +
        "</span>" +
        "</div>" +
        '<p class="result-desc">' +
        escapeHtml(data.desc) +
        "</p>" +
        '<ul class="result-meta">' +
        notesHtml +
        "</ul>" +
        '<div class="result-actions">' +
        '<a class="btn btn-primary" href="' +
        data.primaryHref +
        '">' +
        escapeHtml(data.primaryText) +
        "</a>" +
        '<a class="btn btn-secondary" href="' +
        data.secondaryHref +
        '">' +
        escapeHtml(data.secondaryText) +
        "</a>" +
        "</div>";

      // Remember recommended exploit path for step-by-step Prev/Next links
      if (EXPLOIT_PAGES[data.secondaryHref]) {
        saveSelectedExploit(data.secondaryHref);
      } else {
        clearSelectedExploit();
      }
    }

    selector.addEventListener("change", function () {
      if (document.activeElement === fwSelect && fwCustom) {
        fwCustom.value = "";
      }
      renderResult();
    });

    if (fwCustom) {
      fwCustom.addEventListener("input", renderResult);
    }

    selector.addEventListener("submit", function (ev) {
      ev.preventDefault();
      renderResult();
    });

    renderResult();
  }

  var mainEl = document.getElementById("main-content");
  var currentPage = mainEl ? mainEl.getAttribute("data-page") : "";
  var pageNav = document.getElementById("page-nav");

  if (EXPLOIT_PAGES[currentPage]) {
    saveSelectedExploit(currentPage);
  } else if (pageNav && currentPage === "blocking-updates.html") {
    var chosenNext = getSelectedExploit();
    if (chosenNext && !pageNav.querySelector(".page-nav-link.next")) {
      var nextLink = document.createElement("a");
      nextLink.className = "page-nav-link next";
      nextLink.href = chosenNext.slug;
      nextLink.innerHTML =
        '<span class="page-nav-dir">Next →</span>' +
        '<span class="page-nav-title">' +
        escapeHtml(chosenNext.title) +
        "</span>";
      pageNav.appendChild(nextLink);
    }
  } else if (pageNav && currentPage === "core-payloads.html") {
    var chosenPrev = getSelectedExploit();
    var prevLink = pageNav.querySelector(".page-nav-link.prev");
    if (chosenPrev && prevLink) {
      prevLink.href = chosenPrev.slug;
      var prevTitle = prevLink.querySelector(".page-nav-title");
      if (prevTitle) prevTitle.textContent = chosenPrev.title;
    }
  }

  // 9. Light anti-spam email hydration
  document.querySelectorAll(".obf-mail[data-u][data-d]").forEach(function (el) {
    var addr = el.getAttribute("data-u") + "@" + el.getAttribute("data-d");
    el.setAttribute("href", "mailto:" + addr);
    if (el.getAttribute("data-keep-label") !== "true") {
      el.textContent = addr;
    }
  });
})();
