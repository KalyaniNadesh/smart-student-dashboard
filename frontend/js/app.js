// Smart Campus Dashboard - frontend logic
// All API calls go to /api/... which Nginx forwards to the Flask backend container.
const API = "/api";

const $ = (id) => document.getElementById(id);

async function getJSON(path) {
  const res = await fetch(`${API}${path}`);
  if (!res.ok) throw new Error(`${path} returned ${res.status}`);
  return res.json();
}

function formatDate(iso) {
  const d = new Date(iso + "T00:00:00");
  return {
    day: d.getDate(),
    month: d.toLocaleString("en", { month: "short" }),
    full: d.toLocaleDateString("en-IN", { day: "numeric", month: "short", year: "numeric" }),
  };
}

function barColor(pct) {
  if (pct >= 90) return "#16a34a";
  if (pct >= 85) return "#4f46e5";
  if (pct >= 75) return "#d97706";
  return "#dc2626";
}

function escapeHTML(s) {
  return String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
}

function renderStats(s) {
  const cards = [
    { icon: "👩‍🎓", cls: "c1", value: s.total_students.toLocaleString("en-IN"), label: "Total Students" },
    { icon: "👨‍🏫", cls: "c2", value: s.total_faculty, label: "Faculty Members" },
    { icon: "✅", cls: "c3", value: `${s.attendance_percentage}%`, label: "Attendance Today" },
    { icon: "🏛️", cls: "c4", value: `${s.departments} / ${s.courses}`, label: "Departments / Courses" },
  ];
  $("stats").innerHTML = cards.map((c) => `
    <div class="stat-card">
      <div class="stat-icon ${c.cls}">${c.icon}</div>
      <div><div class="stat-value">${c.value}</div><div class="stat-label">${c.label}</div></div>
    </div>`).join("");
}

function renderAttendance(a) {
  $("overall-badge").textContent = `${a.overall_percentage}% overall`;
  $("ring-value").textContent = `${a.overall_percentage}%`;
  requestAnimationFrame(() => $("ring").style.setProperty("--p", a.overall_percentage));

  $("attendance-figures").innerHTML = `
    <div class="fig"><b>${a.total_students}</b><small>Enrolled</small></div>
    <div class="fig"><b style="color:#16a34a">${a.present_today}</b><small>Present</small></div>
    <div class="fig"><b style="color:#dc2626">${a.absent_today}</b><small>Absent</small></div>`;

  $("dept-bars").innerHTML = a.departments.map((d) => `
    <div class="bar-row" title="${escapeHTML(d.name)}">
      <span>${escapeHTML(d.code)}</span>
      <div class="bar-track"><div class="bar-fill" data-w="${d.percentage}" style="background:${barColor(d.percentage)}"></div></div>
      <span class="bar-pct">${d.percentage}%</span>
    </div>`).join("");

  const min = 70; // scale weekly bars from 70% so differences are visible
  $("weekly").innerHTML = a.weekly_trend.map((w) => `
    <div class="week-col">
      <span>${w.percentage}%</span>
      <div class="week-bar" data-h="${Math.max(5, ((w.percentage - min) / (100 - min)) * 100)}"></div>
      <small>${w.day}</small>
    </div>`).join("");

  // animate bars after render
  setTimeout(() => {
    document.querySelectorAll(".bar-fill").forEach((el) => (el.style.width = el.dataset.w + "%"));
    document.querySelectorAll(".week-bar").forEach((el) => (el.style.height = el.dataset.h + "%"));
  }, 50);
}

function renderAnnouncements(list) {
  $("announcements").innerHTML = list.map((n) => `
    <li class="item ${n.priority}">
      <div>
        <h4>${escapeHTML(n.title)}</h4>
        <p>${escapeHTML(n.message)}</p>
        <div class="meta">
          <span class="pill p-${n.priority}">${n.priority}</span>
          <span>${escapeHTML(n.category)}</span> · <span>${formatDate(n.date).full}</span>
        </div>
      </div>
    </li>`).join("");
}

function renderEvents(list) {
  $("events").innerHTML = list.map((e) => {
    const d = formatDate(e.date);
    const left = e.days_left === 0 ? "Today" : e.days_left === 1 ? "Tomorrow" : `In ${e.days_left} days`;
    return `
    <li class="item">
      <div class="date-box"><b>${d.day}</b><small>${d.month}</small></div>
      <div>
        <h4>${escapeHTML(e.title)}</h4>
        <p>📍 ${escapeHTML(e.venue)} · 🕒 ${escapeHTML(e.time)}</p>
        <div class="meta"><span class="pill p-low">${escapeHTML(e.type)}</span></div>
      </div>
      <span class="countdown">${left}</span>
    </li>`;
  }).join("");
}

function setStatus(ok) {
  const el = $("api-status");
  el.className = `status ${ok ? "status-ok" : "status-down"}`;
  el.innerHTML = `<span class="dot"></span>${ok ? "API Online" : "API Offline"}`;
}

function tickClock() {
  $("clock").textContent = new Date().toLocaleString("en-IN", {
    weekday: "short", day: "numeric", month: "short", hour: "2-digit", minute: "2-digit",
  });
}

async function loadDashboard() {
  try {
    const [health, stats, attendance, announcements, events] = await Promise.all([
      getJSON("/health"), getJSON("/stats"), getJSON("/attendance"),
      getJSON("/announcements"), getJSON("/events"),
    ]);
    setStatus(health.status === "ok");
    renderStats(stats);
    renderAttendance(attendance);
    renderAnnouncements(announcements);
    renderEvents(events);
  } catch (err) {
    console.error(err);
    setStatus(false);
    $("stats").innerHTML = `<div class="error">Could not load data from the API: ${escapeHTML(err.message)}</div>`;
  }
}

tickClock();
setInterval(tickClock, 30000);
loadDashboard();
setInterval(loadDashboard, 60000); // refresh every minute
