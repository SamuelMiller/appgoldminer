/* Home page — recent searches + form submit logic */

(() => {
	const STORAGE_KEY = "agm_recent_searches";
	const MAX_RECENT = 5;

	function getRecent() {
		try {
			return JSON.parse(localStorage.getItem(STORAGE_KEY)) || [];
		} catch {
			return [];
		}
	}

	function saveRecent(keyword) {
		const list = getRecent().filter((k) => k !== keyword);
		list.unshift(keyword);
		localStorage.setItem(
			STORAGE_KEY,
			JSON.stringify(list.slice(0, MAX_RECENT)),
		);
	}

	function renderRecent() {
		const container = document.getElementById("recent-searches");
		if (!container) return;
		const list = getRecent();
		if (list.length === 0) return;

		container.classList.remove("hidden");
		const label = container.querySelector("span");
		container.innerHTML = "";
		container.appendChild(label);

		list.forEach((kw, i) => {
			if (i > 0) {
				const dot = document.createElement("span");
				dot.className = "text-slate-300";
				dot.textContent = "\u2022";
				container.appendChild(dot);
			}
			const link = document.createElement("a");
			link.href = "/search?q=" + encodeURIComponent(kw);
			link.className =
				"text-sm text-slate-500 hover:text-primary underline decoration-slate-300 hover:decoration-primary underline-offset-4 transition-all";
			link.textContent = kw;
			container.appendChild(link);
		});
	}

	function initSearchForm() {
		const form = document.getElementById("search-form");
		if (!form) return;
		form.addEventListener("submit", (e) => {
			const input = document.getElementById("search-input");
			const kw = input ? input.value.trim() : "";
			if (!kw) {
				e.preventDefault();
				return;
			}
			saveRecent(kw);
		});
	}

	document.addEventListener("DOMContentLoaded", () => {
		renderRecent();
		initSearchForm();
	});
})();
