// ══════════════════════════════════════════════════════
//  Polymarket Dashboard — Live Market Data
// ══════════════════════════════════════════════════════

const API_BASE = window.location.origin;
let allMarkets = [];

async function loadMarkets() {
    const body = document.getElementById("markets-body");
    body.innerHTML = '<tr><td colspan="6" class="loading">Loading...</td></tr>';

    try {
        const resp = await fetch(`${API_BASE}/markets?limit=50`);
        allMarkets = await resp.json();
        renderMarkets(allMarkets);
        loadStats();
    } catch (err) {
        body.innerHTML = `<tr><td colspan="6" class="loading">Error loading markets: ${err.message}</td></tr>`;
    }
}

function renderMarkets(markets) {
    const body = document.getElementById("markets-body");
    const search = document.getElementById("search").value.toLowerCase();
    const catFilter = document.getElementById("category-filter").value;

    let filtered = markets;
    if (search) {
        filtered = filtered.filter(m => m.question.toLowerCase().includes(search));
    }
    if (catFilter) {
        filtered = filtered.filter(m => m.category === catFilter);
    }

    if (filtered.length === 0) {
        body.innerHTML = '<tr><td colspan="6" class="loading">No markets found</td></tr>';
        return;
    }

    body.innerHTML = filtered.map(m => `
        <tr>
            <td class="market-question">${escapeHtml(m.question)}</td>
            <td>
                <span class="price-yes">${(m.price * 100).toFixed(1)}¢</span>
                <div class="price-bar"><div class="price-bar-fill" style="width: ${m.price * 100}%"></div></div>
            </td>
            <td><span class="price-no">${(m.no_price * 100).toFixed(1)}¢</span></td>
            <td class="volume-cell">${formatNumber(m.volume)}</td>
            <td class="liquidity-cell">${formatNumber(m.liquidity)}</td>
            <td><span class="category-tag">${escapeHtml(m.category || "Other")}</span></td>
        </tr>
    `).join("");
}

async function loadStats() {
    try {
        const resp = await fetch(`${API_BASE}/stats`);
        const stats = await resp.json();

        document.getElementById("total-markets").textContent = stats.total_markets;
        document.getElementById("total-volume").textContent = formatNumber(stats.total_volume);
        document.getElementById("total-liquidity").textContent = formatNumber(stats.total_liquidity);

        // Populate category filter
        const select = document.getElementById("category-filter");
        const current = select.value;
        select.innerHTML = '<option value="">All Categories</option>';
        Object.entries(stats.categories)
            .sort((a, b) => b[1] - a[1])
            .forEach(([cat, count]) => {
                const opt = document.createElement("option");
                opt.value = cat;
                opt.textContent = `${cat} (${count})`;
                if (cat === current) opt.selected = true;
                select.appendChild(opt);
            });
    } catch (err) {
        console.error("Stats error:", err);
    }
}

// Helpers
function formatNumber(n) {
    if (n >= 1_000_000) return `$${(n / 1_000_000).toFixed(1)}M`;
    if (n >= 1_000) return `$${(n / 1_000).toFixed(1)}K`;
    return `$${Math.round(n)}`;
}

function escapeHtml(str) {
    const div = document.createElement("div");
    div.textContent = str;
    return div.innerHTML;
}

// Events
document.getElementById("search").addEventListener("input", () => renderMarkets(allMarkets));
document.getElementById("category-filter").addEventListener("change", () => renderMarkets(allMarkets));

// Auto-refresh every 30s
loadMarkets();
setInterval(loadMarkets, 30000);
