/**
 * app.js — Venue Intelligence App
 * Vanilla JS frontend for the 2026 FIFA World Cup USA interactive map.
 */

// ---------------------------------------------------------------------------
// State
// ---------------------------------------------------------------------------
const state = {
  stadiums: [],          // lightweight summaries from GET /stadiums
  selectedId: null,      // currently selected stadium id
  markers: {},           // { stadium_id: L.marker }
  markerEls: {},         // { stadium_id: DOMElement }
  eventsLoaded: {},      // cache of already-fetched events to avoid re-fetching
  insightLoaded: {},     // same for insights
  activeTab: 'matches',
};

// ---------------------------------------------------------------------------
// Map initialization
// ---------------------------------------------------------------------------
const map = L.map('map', {
  center: [39.5, -98.35],
  zoom: 4,
  zoomControl: true,
  attributionControl: true,
});

L.tileLayer('https://{s}.basemaps.cartocdn.com/light_all/{z}/{x}/{y}{r}.png', {
  attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> &copy; <a href="https://carto.com/">CARTO</a>',
  subdomains: 'abcd',
  maxZoom: 19,
}).addTo(map);

// ---------------------------------------------------------------------------
// Marker creation helpers
// ---------------------------------------------------------------------------

function markerClass(stadium) {
  if (stadium.is_final_venue) return 'final';
  if (stadium.is_semifinal_venue) return 'semi';  // CSS uses .semifinal but marker type is 'semifinal'
  return 'standard';
}

function markerEmoji(stadium) {
  if (stadium.is_final_venue) return '★';
  if (stadium.is_semifinal_venue) return '⚽';
  return '⚽';
}

function markerSemifinalClass(stadium) {
  if (stadium.is_final_venue) return 'final';
  if (stadium.is_semifinal_venue) return 'semifinal';
  return 'standard';
}

function createMarker(stadium) {
  const cls = markerSemifinalClass(stadium);
  const el = document.createElement('div');
  el.className = `venue-marker ${cls}`;
  el.innerHTML = markerEmoji(stadium);
  el.title = stadium.name;

  const icon = L.divIcon({
    html: el.outerHTML,
    className: '',
    iconSize: cls === 'final' ? [50, 50] : cls === 'semifinal' ? [42, 42] : [36, 36],
    iconAnchor: cls === 'final' ? [25, 25] : cls === 'semifinal' ? [21, 21] : [18, 18],
  });

  const marker = L.marker([stadium.lat, stadium.lng], { icon })
    .addTo(map)
    .bindTooltip(`<strong>${stadium.name}</strong><br>${stadium.city}, ${stadium.state}`, {
      direction: 'top',
      offset: [0, -20],
    });

  marker.on('click', () => selectStadium(stadium.id));
  return marker;
}

// ---------------------------------------------------------------------------
// Load all stadiums and render sidebar list + map markers
// ---------------------------------------------------------------------------

async function loadStadiums() {
  try {
    const res = await fetch('/stadiums');
    const data = await res.json();
    state.stadiums = data.stadiums;

    renderStadiumList(state.stadiums);

    state.stadiums.forEach(s => {
      const marker = createMarker(s);
      state.markers[s.id] = marker;

      // Store reference to the DOM element so we can add/remove classes
      // (Leaflet creates a wrapper element — we grab the inner div)
      marker.on('add', () => {
        const wrapper = marker.getElement();
        if (wrapper) {
          const inner = wrapper.querySelector('.venue-marker');
          if (inner) state.markerEls[s.id] = inner;
        }
      });
    });

    // After markers are added, grab their DOM elements
    setTimeout(() => {
      state.stadiums.forEach(s => {
        const marker = state.markers[s.id];
        if (!marker) return;
        const wrapper = marker.getElement();
        if (wrapper) {
          const inner = wrapper.querySelector('.venue-marker');
          if (inner) state.markerEls[s.id] = inner;
        }
      });
    }, 300);

  } catch (err) {
    console.error('Failed to load stadiums:', err);
  }
}

// ---------------------------------------------------------------------------
// Sidebar stadium list
// ---------------------------------------------------------------------------

function renderStadiumList(stadiums) {
  const container = document.getElementById('stadiumList');
  container.innerHTML = '';

  stadiums.forEach(s => {
    const card = document.createElement('div');
    card.className = 'stadium-card';
    card.dataset.id = s.id;

    let specialIcon = '';
    if (s.is_final_venue) specialIcon = '<span class="sc-special" title="Final Venue">★</span>';
    else if (s.is_semifinal_venue) specialIcon = '<span class="sc-special" title="Semifinal Venue">🔴</span>';

    card.innerHTML = `
      <div class="stadium-card-left">
        <div class="sc-name">${s.name}</div>
        <div class="sc-location">${s.city}, ${s.state}</div>
      </div>
      <div class="stadium-card-right">
        <span class="sc-matches">${s.match_count} matches</span>
        ${specialIcon}
      </div>
    `;
    card.addEventListener('click', () => selectStadium(s.id));
    container.appendChild(card);
  });
}

// ---------------------------------------------------------------------------
// Select a stadium — loads sidebar detail view
// ---------------------------------------------------------------------------

async function selectStadium(stadiumId) {
  if (state.selectedId === stadiumId) return;
  state.selectedId = stadiumId;

  // Reset marker highlights
  Object.entries(state.markerEls).forEach(([id, el]) => {
    el.classList.toggle('selected', id === stadiumId);
  });

  // Show detail sidebar
  document.getElementById('sidebarWelcome').style.display = 'none';
  const detail = document.getElementById('sidebarDetail');
  detail.style.display = 'flex';
  detail.style.flexDirection = 'column';

  // Load full stadium data
  try {
    const res = await fetch(`/stadium/${stadiumId}`);
    const stadium = await res.json();

    populateDetailHeader(stadium);
    renderMatchesTab(stadium);
    switchTab('matches'); // reset to first tab
    clearEventsTab();
    clearInfoTab();

    // Pan + zoom map to stadium
    map.flyTo([stadium.lat, stadium.lng], 12, { duration: 1.4 });

  } catch (err) {
    console.error('Failed to load stadium:', err);
  }
}

// ---------------------------------------------------------------------------
// Detail header
// ---------------------------------------------------------------------------

function populateDetailHeader(stadium) {
  document.getElementById('detailName').textContent = stadium.name;
  document.getElementById('detailCity').textContent = `${stadium.city}, ${stadium.state}`;
  document.getElementById('detailCapacity').textContent =
    `Capacity: ${stadium.capacity.toLocaleString()} seats`;

  const badge = document.getElementById('venueBadge');
  if (stadium.is_final_venue) {
    badge.style.display = 'inline-block';
    badge.className = 'venue-badge final';
    badge.textContent = '★ FIFA World Cup Final Venue';
  } else if (stadium.is_semifinal_venue) {
    badge.style.display = 'inline-block';
    badge.className = 'venue-badge semifinal';
    badge.textContent = '⚽ FIFA World Cup Semifinal Venue';
  } else {
    badge.style.display = 'none';
  }
}

// ---------------------------------------------------------------------------
// Matches tab
// ---------------------------------------------------------------------------

const ROUND_BADGE = {
  'Opening Match': 'badge-opening',
  'Group Stage':   'badge-group',
  'Round of 32':   'badge-r32',
  'Quarterfinal':  'badge-quarter',
  'Semifinal':     'badge-semi',
  'Final':         'badge-final',
};

function formatDate(dateStr) {
  if (!dateStr) return '';
  const d = new Date(dateStr + 'T00:00:00');
  return d.toLocaleDateString('en-US', { weekday: 'short', month: 'short', day: 'numeric', year: 'numeric' });
}

function renderMatchesTab(stadium) {
  const container = document.getElementById('matchesList');
  container.innerHTML = '';

  stadium.matches.forEach(m => {
    const badgeClass = ROUND_BADGE[m.round] || 'badge-group';
    const item = document.createElement('div');
    item.className = 'match-item';
    item.innerHTML = `
      <span class="match-badge ${badgeClass}">${m.round}</span>
      <div class="match-info">
        <div class="match-teams">${m.team1} vs ${m.team2}</div>
        <div class="match-datetime">${formatDate(m.date)} &middot; ${m.kickoff_time} local</div>
      </div>
    `;
    container.appendChild(item);
  });

  // Special host banner
  if (stadium.is_final_venue) {
    const banner = document.createElement('div');
    banner.className = 'host-banner final';
    banner.innerHTML = '★ HOST VENUE — FIFA WORLD CUP FINAL 2026';
    container.appendChild(banner);
  } else if (stadium.is_semifinal_venue) {
    const banner = document.createElement('div');
    banner.className = 'host-banner semifinal';
    banner.innerHTML = '⚽ HOST VENUE — FIFA WORLD CUP SEMIFINAL 2026';
    container.appendChild(banner);
  }
}

// ---------------------------------------------------------------------------
// Events tab
// ---------------------------------------------------------------------------

function clearEventsTab() {
  document.getElementById('eventsList').innerHTML = '';
  document.getElementById('eventsLoading').style.display = 'none';
}

async function loadEventsTab(stadiumId) {
  if (state.eventsLoaded[stadiumId]) {
    renderEventsTab(state.eventsLoaded[stadiumId]);
    return;
  }

  const loading = document.getElementById('eventsLoading');
  const list = document.getElementById('eventsList');
  loading.style.display = 'flex';
  list.innerHTML = '';

  try {
    const res = await fetch(`/stadium/${stadiumId}/events`);
    const data = await res.json();
    state.eventsLoaded[stadiumId] = data;
    loading.style.display = 'none';
    renderEventsTab(data);
  } catch (err) {
    loading.style.display = 'none';
    list.innerHTML = '<div class="no-events-msg">Failed to load events. Please try again.</div>';
  }
}

function renderEventsTab(data) {
  const list = document.getElementById('eventsList');
  list.innerHTML = '';

  if (!data.events || data.events.length === 0) {
    list.innerHTML = `
      <div class="no-events-msg">
        <div class="no-events-icon">📅</div>
        No upcoming events found beyond World Cup matches.<br>
        Check back closer to 2026.
      </div>
    `;
    return;
  }

  data.events.forEach(evt => {
    const catClass = {
      Sports: 'cat-sports',
      Music:  'cat-music',
      Other:  'cat-other',
    }[evt.category] || 'cat-other';

    const ticketBtn = evt.ticket_url
      ? `<a href="${evt.ticket_url}" target="_blank" rel="noopener" class="ticket-btn">
           🎟 Get Tickets${evt.ticket_price ? ' · ' + evt.ticket_price : ''}
         </a>`
      : '';

    const aiSummary = evt.ai_summary
      ? `<div class="event-ai-summary">✦ ${evt.ai_summary}</div>`
      : '';

    const card = document.createElement('div');
    card.className = 'event-card';
    card.innerHTML = `
      <div class="event-name">${escapeHtml(evt.name)}</div>
      <div class="event-datetime">${escapeHtml(evt.date || '')} ${escapeHtml(evt.time || '')}</div>
      <div class="event-meta">
        <span class="event-category ${catClass}">${evt.category}</span>
      </div>
      ${aiSummary}
      ${ticketBtn}
    `;
    list.appendChild(card);
  });
}

// ---------------------------------------------------------------------------
// Stadium Info tab
// ---------------------------------------------------------------------------

function clearInfoTab() {
  document.getElementById('infoPanel').innerHTML = '';
}

async function loadInfoTab(stadiumId) {
  if (state.insightLoaded[stadiumId]) {
    renderInfoTab(state.insightLoaded[stadiumId], stadiumId);
    return;
  }

  const panel = document.getElementById('infoPanel');
  panel.innerHTML = '<div class="insight-loading"><div class="spinner"></div> Generating AI insight&hellip;</div>';

  try {
    const [stadiumRes, insightRes] = await Promise.all([
      fetch(`/stadium/${stadiumId}`),
      fetch(`/stadium/${stadiumId}/insight`),
    ]);
    const stadium = await stadiumRes.json();
    const insightData = await insightRes.json();
    state.insightLoaded[stadiumId] = { stadium, insightData };
    renderInfoTab({ stadium, insightData }, stadiumId);
  } catch (err) {
    panel.innerHTML = '<div class="no-events-msg">Failed to load stadium info.</div>';
  }
}

function renderInfoTab({ stadium, insightData }, stadiumId) {
  const panel = document.getElementById('infoPanel');
  const rounds = [...new Set(stadium.matches.map(m => m.round))];

  const roundTags = rounds.map(r => {
    const cls = {
      'Opening Match': 'badge-opening',
      'Group Stage':   'badge-group',
      'Round of 32':   'badge-r32',
      'Quarterfinal':  'badge-quarter',
      'Semifinal':     'badge-semi',
      'Final':         'badge-final',
    }[r] || 'badge-group';
    return `<span class="round-tag match-badge ${cls}">${r}</span>`;
  }).join('');

  const openedYear = stadium.opened || 'N/A';
  const surface = stadium.surface || 'N/A';

  panel.innerHTML = `
    <div class="info-stat-row">
      <span class="info-label">Full Name</span>
      <span class="info-value">${escapeHtml(stadium.name)}</span>
    </div>
    <div class="info-stat-row">
      <span class="info-label">Location</span>
      <span class="info-value">${escapeHtml(stadium.city)}, ${escapeHtml(stadium.state)}</span>
    </div>
    <div class="info-stat-row">
      <span class="info-label">Capacity</span>
      <span class="info-value">${stadium.capacity.toLocaleString()} seats</span>
    </div>
    <div class="info-stat-row">
      <span class="info-label">Opened</span>
      <span class="info-value">${openedYear}</span>
    </div>
    <div class="info-stat-row">
      <span class="info-label">Surface</span>
      <span class="info-value">${escapeHtml(surface)}</span>
    </div>
    <div class="info-stat-row">
      <span class="info-label">WC Matches Hosted</span>
      <span class="info-value">${stadium.matches.length} matches</span>
    </div>

    <div class="insight-block">
      ${escapeHtml(insightData.insight || 'Insight unavailable.')}
    </div>

    <div style="margin-top:12px; margin-bottom:4px; font-size:11px; font-weight:700; text-transform:uppercase; letter-spacing:.06em; color:var(--gray);">Rounds Hosted</div>
    <div class="rounds-list">${roundTags}</div>
  `;
}

// ---------------------------------------------------------------------------
// Tab switching
// ---------------------------------------------------------------------------

function switchTab(tab) {
  state.activeTab = tab;

  document.querySelectorAll('.tab-btn').forEach(btn => {
    btn.classList.toggle('active', btn.dataset.tab === tab);
  });

  document.getElementById('tabMatches').style.display = tab === 'matches' ? 'block' : 'none';
  document.getElementById('tabEvents').style.display  = tab === 'events'  ? 'block' : 'none';
  document.getElementById('tabInfo').style.display    = tab === 'info'    ? 'block' : 'none';

  if (tab === 'events' && state.selectedId) {
    loadEventsTab(state.selectedId);
  }
  if (tab === 'info' && state.selectedId) {
    loadInfoTab(state.selectedId);
  }
}

document.querySelectorAll('.tab-btn').forEach(btn => {
  btn.addEventListener('click', () => switchTab(btn.dataset.tab));
});

// ---------------------------------------------------------------------------
// Back button
// ---------------------------------------------------------------------------

document.getElementById('backBtn').addEventListener('click', () => {
  state.selectedId = null;

  // Remove selected highlight from all markers
  Object.values(state.markerEls).forEach(el => el.classList.remove('selected'));
  Object.values(state.markerEls).forEach(el => el.classList.remove('dimmed'));

  document.getElementById('sidebarDetail').style.display = 'none';
  document.getElementById('sidebarWelcome').style.display = 'flex';

  // Reset map to full USA view
  map.flyTo([39.5, -98.35], 4, { duration: 1.2 });
});

// ---------------------------------------------------------------------------
// City filter dropdown
// ---------------------------------------------------------------------------

document.getElementById('cityFilter').addEventListener('change', function () {
  const selectedId = this.value;

  if (!selectedId) {
    // Show all markers, reset dimming
    Object.values(state.markerEls).forEach(el => el.classList.remove('dimmed'));
    map.flyTo([39.5, -98.35], 4, { duration: 1.0 });
    return;
  }

  // Dim all, un-dim selected
  Object.entries(state.markerEls).forEach(([id, el]) => {
    el.classList.toggle('dimmed', id !== selectedId);
  });

  // Select the stadium
  selectStadium(selectedId);
});

// ---------------------------------------------------------------------------
// Utility
// ---------------------------------------------------------------------------

function escapeHtml(str) {
  if (!str) return '';
  return String(str)
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#039;');
}

// ---------------------------------------------------------------------------
// Boot
// ---------------------------------------------------------------------------

loadStadiums();
