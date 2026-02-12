/* Search results page — goldmine filter, sort, load more, export */

(() => {
	const keyword = window.AGM_KEYWORD || "";

	function initGoldmineToggle() {
		const toggle = document.getElementById("goldmine-toggle");
		const status = document.getElementById("goldmine-status");
		if (!toggle) return;

		toggle.addEventListener("change", () => {
			const cards = document.querySelectorAll(".app-card");
			const active = toggle.checked;
			status.textContent = active ? "Active" : "Off";

			cards.forEach((card) => {
				if (active && card.dataset.goldmine !== "true") {
					card.style.display = "none";
				} else {
					card.style.display = "";
				}
			});
		});
	}

	function initSort() {
		const select = document.getElementById("sort-select");
		if (!select || !keyword) return;

		select.addEventListener("change", () => {
			const sort = select.value;
			fetch(`/api/search?q=${encodeURIComponent(keyword)}&sort=${sort}&page=1`)
				.then((r) => r.json())
				.then((data) => {
					renderCards(data.apps);
					updateSummary(data.goldmine_count, data.total);
				})
				.catch(console.error);
		});
	}

	function initLoadMore() {
		const btn = document.getElementById("load-more-btn");
		if (!btn) return;

		btn.addEventListener("click", () => {
			const page = parseInt(btn.dataset.page, 10) + 1;
			btn.dataset.page = page;
			btn.disabled = true;
			btn.innerHTML =
				'<span class="material-icons-round animate-spin">refresh</span> Loading...';

			const sort = document.getElementById("sort-select")?.value || "relevance";
			fetch(
				`/api/search?q=${encodeURIComponent(keyword)}&sort=${sort}&page=${page}`,
			)
				.then((r) => r.json())
				.then((data) => {
					appendCards(data.apps);
					if (!data.has_more) {
						btn.style.display = "none";
					} else {
						btn.disabled = false;
						btn.innerHTML =
							'<span class="material-icons-round">refresh</span> Load More Results';
					}
				})
				.catch(() => {
					btn.disabled = false;
					btn.innerHTML =
						'<span class="material-icons-round">refresh</span> Load More Results';
				});
		});
	}

	function initExport() {
		const btn = document.getElementById("export-btn");
		if (!btn || !keyword) return;

		btn.addEventListener("click", () => {
			window.location.href = `/api/export?q=${encodeURIComponent(keyword)}`;
		});
	}

	function renderCards(apps) {
		const grid = document.getElementById("results-grid");
		if (!grid) return;
		grid.innerHTML = "";
		for (const app of apps) {
			grid.appendChild(createCard(app));
		}
	}

	function appendCards(apps) {
		const grid = document.getElementById("results-grid");
		if (!grid) return;
		for (const app of apps) {
			grid.appendChild(createCard(app));
		}
	}

	function createCard(app) {
		const gm = app.is_goldmine;
		const div = document.createElement("div");
		div.className = `app-card relative group ${
			gm
				? "goldmine-card rounded-xl p-5 border-2 border-primary/30 hover:border-primary shadow-card hover:shadow-glow transform hover:-translate-y-1"
				: "bg-gray-50 dark:bg-muted-dark/30 rounded-xl p-5 border border-transparent hover:border-gray-200 dark:hover:border-gray-700 opacity-80 hover:opacity-100"
		} transition-all duration-300`;
		div.dataset.goldmine = gm ? "true" : "false";

		const ratingColor = app.score < 3.5 ? "text-red-500" : "text-primary";
		const installs = formatInstalls(app.min_installs);
		const reviews = formatReviews(app.reviews);

		div.innerHTML = `
			${gm ? '<div class="absolute -top-3 -right-3 bg-primary text-white text-xs font-bold px-3 py-1 rounded-full shadow-md flex items-center gap-1 z-10"><span class="material-icons-round text-sm">auto_awesome</span>GOLDMINE</div>' : ""}
			<div class="flex items-start justify-between mb-4">
				<img class="w-16 h-16 rounded-2xl shadow-sm object-cover bg-white ${gm ? "" : "grayscale opacity-80"}" src="${escapeHtml(app.icon)}" alt="${escapeHtml(app.title)}" loading="lazy"/>
			</div>
			<h3 class="font-bold text-lg ${gm ? "text-gray-900 dark:text-white group-hover:text-primary" : "text-gray-700 dark:text-gray-300"} leading-tight mb-1 transition-colors">${escapeHtml(app.title)}</h3>
			<p class="text-xs font-medium ${gm ? "text-gray-500" : "text-gray-400"} mb-4">${escapeHtml(app.developer)}</p>
			<div class="${gm ? "bg-primary/5 border border-primary/10" : "bg-white/50 dark:bg-black/20"} rounded-lg p-3 grid grid-cols-2 gap-3 mb-4">
				<div class="flex flex-col">
					<span class="text-[10px] uppercase text-gray-500 font-semibold tracking-wider">Rating</span>
					<div class="flex items-center gap-1 ${ratingColor} font-bold ${gm ? "" : "opacity-70"}">
						<span class="material-icons-round text-sm">star</span>
						<span>${app.score ? app.score.toFixed(1) : "N/A"}</span>
					</div>
				</div>
				<div class="flex flex-col border-l ${gm ? "border-primary/10" : "border-gray-200 dark:border-gray-700"} pl-3">
					<span class="text-[10px] uppercase text-gray-500 font-semibold tracking-wider">Demand</span>
					<div class="flex items-center gap-1 font-bold">
						<span class="material-icons-round text-sm ${gm ? "text-primary" : ""}">download</span>
						<span>${installs}</span>
					</div>
				</div>
			</div>
			<div class="flex items-center justify-between mt-auto">
				<span class="text-xs text-gray-500">${reviews}</span>
				${gm ? `<a href="/app/${encodeURIComponent(app.app_id)}?from_search=${encodeURIComponent(keyword)}" class="text-xs font-bold text-primary hover:text-orange-600 flex items-center gap-1">View Analysis <span class="material-icons-round text-sm">arrow_forward</span></a>` : '<span class="text-xs font-medium text-gray-400">High Satisfaction</span>'}
			</div>
		`;
		return div;
	}

	function updateSummary(goldmineCount, total) {
		const gc = document.getElementById("goldmine-count");
		const tc = document.getElementById("total-count");
		if (gc) gc.textContent = goldmineCount;
		if (tc) tc.textContent = total;
	}

	function formatInstalls(n) {
		if (n >= 1000000) return `${(n / 1000000).toFixed(1).replace(".0", "")}M+`;
		if (n >= 1000) return `${Math.floor(n / 1000)}k+`;
		return String(n);
	}

	function formatReviews(n) {
		if (n >= 1000) return `${(n / 1000).toFixed(1).replace(".0", "")}k reviews`;
		return `${n} reviews`;
	}

	function escapeHtml(str) {
		const div = document.createElement("div");
		div.textContent = str || "";
		return div.innerHTML;
	}

	document.addEventListener("DOMContentLoaded", () => {
		initGoldmineToggle();
		initSort();
		initLoadMore();
		initExport();
	});
})();
