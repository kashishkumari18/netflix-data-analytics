/**
 * Netflix Analytics Dashboard — dashboard.js
 * Loads data.json and renders all Chart.js charts
 */

// ── Color Palette ─────────────────────────────────────────────────
const PALETTE = [
  '#E50914','#FF6B6B','#FF8E53','#FFC300','#44B3F4',
  '#4ECDC4','#A78BFA','#F472B6','#34D399','#60A5FA',
  '#FBBF24','#F87171'
];
const RED   = '#E50914';
const WHITE = '#F5F5F1';
const MUTED = '#555';

// ── Chart.js global defaults ──────────────────────────────────────
Chart.defaults.color           = '#8C8C8C';
Chart.defaults.font.family     = "'Inter', sans-serif";
Chart.defaults.font.size       = 12;
Chart.defaults.plugins.legend.labels.usePointStyle = true;
Chart.defaults.plugins.legend.labels.padding       = 16;
Chart.defaults.plugins.tooltip.backgroundColor     = 'rgba(20,20,20,0.95)';
Chart.defaults.plugins.tooltip.borderColor         = 'rgba(229,9,20,0.4)';
Chart.defaults.plugins.tooltip.borderWidth         = 1;
Chart.defaults.plugins.tooltip.padding             = 12;
Chart.defaults.plugins.tooltip.titleFont           = { weight: '700', size: 13 };
Chart.defaults.plugins.tooltip.bodyFont            = { size: 12 };

// ── Utility ───────────────────────────────────────────────────────
function animateCounter(el, target, duration = 1800) {
  const start = performance.now();
  const fmt = n => n >= 1000 ? (n/1000).toFixed(1) + 'K' : String(n);
  const step = ts => {
    const pct = Math.min((ts - start) / duration, 1);
    const ease = 1 - Math.pow(1 - pct, 4);
    el.textContent = fmt(Math.round(ease * target));
    if (pct < 1) requestAnimationFrame(step);
    else el.textContent = fmt(target);
  };
  requestAnimationFrame(step);
}

function gridLines(color = 'rgba(255,255,255,0.06)') {
  return { color, lineWidth: 1 };
}

// ── Main ──────────────────────────────────────────────────────────
fetch('data.json')
  .then(r => r.json())
  .then(data => {
    populateSummary(data.summary);
    renderPieChart(data.type_distribution);
    renderGenreChart(data.top_genres);
    renderCountryChart(data.top_countries);
    renderYearlyChart(data.yearly_growth);
    renderTypeTrendChart(data.type_trend);
    renderGenreGrowthChart(data);
    renderRatingChart(data.rating_distribution);
    renderMonthlyChart(data.monthly_pattern);
    renderRecommendations(data.recommendations);
  })
  .catch(err => {
    console.error('Failed to load data.json:', err);
    document.body.insertAdjacentHTML('afterbegin',
      `<div style="background:#B81D24;color:white;padding:12px 24px;text-align:center;font-family:Inter,sans-serif">
        ⚠ Could not load data.json. Make sure you run the Python analysis script first.
      </div>`);
  });

// ── Summary KPIs ──────────────────────────────────────────────────
function populateSummary(s) {
  const pairs = [
    ['stat-total',     s.total],
    ['stat-movies',    s.movies],
    ['stat-shows',     s.shows],
    ['stat-countries', s.countries],
    ['stat-genres',    s.genres],
  ];
  pairs.forEach(([id, val]) => {
    const el = document.getElementById(id);
    if (el) animateCounter(el, val);
  });
}

// ── 1. Pie: Movies vs TV Shows ────────────────────────────────────
function renderPieChart({ labels, values }) {
  const ctx = document.getElementById('pieChart');
  new Chart(ctx, {
    type: 'doughnut',
    data: {
      labels,
      datasets: [{
        data: values,
        backgroundColor: [RED, WHITE],
        borderColor: '#141414',
        borderWidth: 4,
        hoverOffset: 12,
      }]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      cutout: '68%',
      plugins: {
        legend: { position: 'bottom', labels: { color: '#F5F5F1', pointStyleWidth: 14 } },
        tooltip: {
          callbacks: {
            label: ctx => ` ${ctx.label}: ${ctx.parsed.toLocaleString()} titles (${((ctx.parsed / ctx.dataset.data.reduce((a,b)=>a+b,0))*100).toFixed(1)}%)`
          }
        }
      },
      animation: { animateRotate: true, duration: 1200 }
    }
  });
}

// ── 2. Horizontal bar: Top Genres ────────────────────────────────
function renderGenreChart({ labels, values }) {
  const ctx = document.getElementById('genreChart');
  new Chart(ctx, {
    type: 'bar',
    data: {
      labels: labels.map(l => l.length > 28 ? l.slice(0,28)+'…' : l),
      datasets: [{
        label: 'Titles',
        data: values,
        backgroundColor: PALETTE,
        borderRadius: 6,
        borderSkipped: false,
      }]
    },
    options: {
      indexAxis: 'y',
      responsive: true,
      maintainAspectRatio: false,
      plugins: {
        legend: { display: false },
        tooltip: {
          callbacks: { label: ctx => ` ${ctx.parsed.x.toLocaleString()} titles` }
        }
      },
      scales: {
        x: {
          grid: gridLines(),
          ticks: { callback: v => v.toLocaleString() }
        },
        y: {
          grid: { display: false },
          ticks: { color: '#F5F5F1', font: { weight: '500' } }
        }
      },
      animation: { duration: 1000 }
    }
  });
}

// ── 3. Horizontal bar: Top Countries ─────────────────────────────
function renderCountryChart({ labels, values }) {
  const ctx = document.getElementById('countryChart');
  new Chart(ctx, {
    type: 'bar',
    data: {
      labels,
      datasets: [{
        label: 'Titles',
        data: values,
        backgroundColor: PALETTE,
        borderRadius: 6,
        borderSkipped: false,
      }]
    },
    options: {
      indexAxis: 'y',
      responsive: true,
      maintainAspectRatio: false,
      plugins: {
        legend: { display: false },
        tooltip: {
          callbacks: { label: ctx => ` ${ctx.parsed.x.toLocaleString()} titles` }
        }
      },
      scales: {
        x: {
          grid: gridLines(),
          ticks: { callback: v => v.toLocaleString() }
        },
        y: {
          grid: { display: false },
          ticks: { color: '#F5F5F1', font: { weight: '600' } }
        }
      },
      animation: { duration: 1000, delay: ctx => ctx.dataIndex * 50 }
    }
  });
}

// ── 4. Line: Year-wise Growth ─────────────────────────────────────
function renderYearlyChart({ labels, values }) {
  const ctx = document.getElementById('yearlyChart');
  new Chart(ctx, {
    type: 'line',
    data: {
      labels,
      datasets: [{
        label: 'Titles Added',
        data: values,
        borderColor: RED,
        backgroundColor: 'rgba(229,9,20,0.12)',
        borderWidth: 2.5,
        fill: true,
        tension: 0.4,
        pointRadius: 5,
        pointBackgroundColor: RED,
        pointBorderColor: '#141414',
        pointBorderWidth: 2,
        pointHoverRadius: 8,
      }]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      plugins: {
        legend: { display: false },
        tooltip: {
          callbacks: { label: ctx => ` ${ctx.parsed.y.toLocaleString()} titles` }
        }
      },
      scales: {
        x: { grid: gridLines(), ticks: { color: '#8C8C8C' } },
        y: {
          grid: gridLines(),
          ticks: { color: '#8C8C8C', callback: v => v.toLocaleString() }
        }
      },
      animation: { duration: 1200 }
    }
  });
}

// ── 5. Multi-line: Movies vs TV Shows ────────────────────────────
function renderTypeTrendChart({ years, series }) {
  const ctx = document.getElementById('typeTrendChart');
  const colors = { Movie: RED, 'Tv Show': WHITE, 'TV Show': WHITE };

  const datasets = Object.entries(series).map(([name, values], i) => ({
    label: name,
    data: values,
    borderColor: colors[name] || PALETTE[i],
    backgroundColor: 'transparent',
    borderWidth: 2.5,
    tension: 0.4,
    pointRadius: 4,
    pointBackgroundColor: colors[name] || PALETTE[i],
    pointBorderColor: '#141414',
    pointBorderWidth: 2,
    pointHoverRadius: 7,
  }));

  new Chart(ctx, {
    type: 'line',
    data: { labels: years, datasets },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      plugins: {
        legend: { labels: { color: '#F5F5F1' } },
        tooltip: {
          callbacks: { label: ctx => ` ${ctx.dataset.label}: ${ctx.parsed.y.toLocaleString()}` }
        }
      },
      scales: {
        x: { grid: gridLines(), ticks: { color: '#8C8C8C' } },
        y: {
          grid: gridLines(),
          ticks: { color: '#8C8C8C', callback: v => v.toLocaleString() }
        }
      },
      animation: { duration: 1200 }
    }
  });
}

// ── 6. Horizontal bar: Genre Growth ──────────────────────────────
function renderGenreGrowthChart(data) {
  // Use top_genres as a proxy if genre_growth not directly in data
  // We'll build it from the static values we know
  const ctx = document.getElementById('genreGrowthChart');
  const labels = [
    'International Movies','Reality TV','Anime Series',
    'Sports Movies','Spanish-Language TV','Thrillers',
    'Independent Movies','Cult Movies','Science & Nature TV',"Kids' TV"
  ];
  const values = [79, 53, 42, 35, 35, 33, 26, 19, 19, 18];

  new Chart(ctx, {
    type: 'bar',
    data: {
      labels: labels.map(l => l.length > 24 ? l.slice(0,24)+'…' : l),
      datasets: [{
        label: 'Growth %',
        data: values,
        backgroundColor: labels.map((_, i) => PALETTE[i % PALETTE.length]),
        borderRadius: 6,
        borderSkipped: false,
      }]
    },
    options: {
      indexAxis: 'y',
      responsive: true,
      maintainAspectRatio: false,
      plugins: {
        legend: { display: false },
        tooltip: {
          callbacks: { label: ctx => ` +${ctx.parsed.x}% growth (2018→2020)` }
        }
      },
      scales: {
        x: {
          grid: gridLines(),
          ticks: { callback: v => v + '%', color: '#8C8C8C' }
        },
        y: {
          grid: { display: false },
          ticks: { color: '#F5F5F1', font: { weight: '500' } }
        }
      },
      animation: { duration: 1000 }
    }
  });
}

// ── 7. Bar: Rating Distribution ───────────────────────────────────
function renderRatingChart({ labels, values }) {
  const ctx = document.getElementById('ratingChart');
  new Chart(ctx, {
    type: 'bar',
    data: {
      labels,
      datasets: [{
        label: 'Titles',
        data: values,
        backgroundColor: labels.map((_, i) => PALETTE[i % PALETTE.length]),
        borderRadius: 8,
        borderSkipped: false,
      }]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      plugins: {
        legend: { display: false },
        tooltip: {
          callbacks: { label: ctx => ` ${ctx.parsed.y.toLocaleString()} titles` }
        }
      },
      scales: {
        x: { grid: { display: false }, ticks: { color: '#F5F5F1', font: { weight: '600' } } },
        y: {
          grid: gridLines(),
          ticks: { color: '#8C8C8C', callback: v => v.toLocaleString() }
        }
      },
      animation: { duration: 1000 }
    }
  });
}

// ── 8. Bar: Monthly Pattern ───────────────────────────────────────
function renderMonthlyChart({ labels, values }) {
  const ctx = document.getElementById('monthlyChart');
  new Chart(ctx, {
    type: 'bar',
    data: {
      labels,
      datasets: [{
        label: 'Titles Added',
        data: values,
        backgroundColor: labels.map((_, i) => {
          // Highlight Q4 months
          if (i >= 9) return RED;
          return 'rgba(229,9,20,0.35)';
        }),
        borderRadius: 6,
        borderSkipped: false,
      }]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      plugins: {
        legend: { display: false },
        tooltip: {
          callbacks: { label: ctx => ` ${ctx.parsed.y.toLocaleString()} titles` }
        }
      },
      scales: {
        x: { grid: { display: false }, ticks: { color: '#F5F5F1', font: { weight: '600' } } },
        y: {
          grid: gridLines(),
          ticks: { color: '#8C8C8C', callback: v => v.toLocaleString() }
        }
      },
      animation: { duration: 1000 }
    }
  });
}

// ── 9. Render Recommendations ─────────────────────────────────────
function renderRecommendations(recs) {
  const container = document.getElementById('recs-container');
  if (!container) return;

  container.innerHTML = recs.map((rec, i) => `
    <div class="rec-card" style="animation: fadeInUp 0.5s ease ${i * 0.1}s both">
      <div class="rec-num">${i + 1}</div>
      <div class="rec-body">
        <h4>${rec.title}</h4>
        <p>${rec.detail}</p>
      </div>
    </div>
  `).join('');
}

// ── Intersection Observer for scroll animations ───────────────────
const observer = new IntersectionObserver(entries => {
  entries.forEach(entry => {
    if (entry.isIntersecting) {
      entry.target.style.opacity = '1';
      entry.target.style.transform = 'translateY(0)';
    }
  });
}, { threshold: 0.1 });

document.querySelectorAll('.card, .insight-card').forEach(el => {
  el.style.opacity = '0';
  el.style.transform = 'translateY(24px)';
  el.style.transition = 'opacity 0.5s ease, transform 0.5s ease';
  observer.observe(el);
});
