/* Detail page — review sort, load more, AI summary fetch, share */

(() => {
	const appId = window.AGM_APP_ID || "";

	function initReviewSort() {
		const select = document.getElementById("review-sort");
		if (!select || !appId) return;

		select.addEventListener("change", () => {
			const sort = select.value;
			fetch(`/api/app/${encodeURIComponent(appId)}/reviews?sort=${sort}&page=1`)
				.then((r) => r.json())
				.then((data) => {
					renderReviews(data.reviews);
				})
				.catch(console.error);
		});
	}

	function initLoadMoreReviews() {
		const btn = document.getElementById("load-more-reviews");
		if (!btn) return;

		btn.addEventListener("click", () => {
			const page = parseInt(btn.dataset.page, 10) + 1;
			btn.dataset.page = page;
			btn.disabled = true;
			btn.textContent = "Loading...";

			const sort = document.getElementById("review-sort")?.value || "newest";
			fetch(
				`/api/app/${encodeURIComponent(appId)}/reviews?sort=${sort}&page=${page}`,
			)
				.then((r) => r.json())
				.then((data) => {
					appendReviews(data.reviews);
					if (!data.has_more) {
						btn.style.display = "none";
					} else {
						btn.disabled = false;
						btn.textContent = "Load More Reviews";
					}
				})
				.catch(() => {
					btn.disabled = false;
					btn.textContent = "Load More Reviews";
				});
		});
	}

	function fetchAISummary() {
		if (!appId) return;
		const container = document.getElementById("ai-summary-content");
		if (!container) return;

		fetch(`/api/app/${encodeURIComponent(appId)}/summary`)
			.then((r) => r.json())
			.then((data) => {
				let html = `<p class="text-xs text-indigo-800 dark:text-indigo-300 leading-relaxed">${escapeHtml(data.summary)}</p>`;
				if (data.pain_points && data.pain_points.length > 0) {
					html += '<ul class="mt-3 space-y-1">';
					for (const point of data.pain_points) {
						html += `<li class="text-xs text-indigo-700 dark:text-indigo-300 flex items-start gap-1.5">
							<span class="material-icons-round text-xs text-indigo-400 mt-0.5">fiber_manual_record</span>
							${escapeHtml(point)}
						</li>`;
					}
					html += "</ul>";
				}
				container.innerHTML = html;
			})
			.catch(() => {
				container.innerHTML =
					'<p class="text-xs text-indigo-600 dark:text-indigo-400">AI summary temporarily unavailable.</p>';
			});
	}

	function initShare() {
		const btn = document.getElementById("share-btn");
		if (!btn) return;

		btn.addEventListener("click", () => {
			if (navigator.clipboard) {
				navigator.clipboard.writeText(window.location.href).then(() => {
					btn.innerHTML =
						'<span class="material-icons-round text-green-500">check</span>';
					setTimeout(() => {
						btn.innerHTML = '<span class="material-icons-round">share</span>';
					}, 2000);
				});
			}
		});
	}

	function renderReviews(reviews) {
		const feed = document.getElementById("reviews-feed");
		if (!feed) return;
		feed.innerHTML = "";
		for (const review of reviews) {
			feed.appendChild(createReviewCard(review));
		}
	}

	function appendReviews(reviews) {
		const feed = document.getElementById("reviews-feed");
		if (!feed) return;
		for (const review of reviews) {
			feed.appendChild(createReviewCard(review));
		}
	}

	function createReviewCard(review) {
		const div = document.createElement("div");
		div.className =
			"bg-surface-light dark:bg-surface-dark rounded-xl p-6 shadow-sm border border-gray-100 dark:border-gray-800 transition-all hover:shadow-md";

		const stars = renderStarsHtml(review.score);
		const avatar = review.avatar
			? `<img alt="${escapeHtml(review.username)}" class="w-10 h-10 rounded-full object-cover border border-gray-100 dark:border-gray-700" src="${escapeHtml(review.avatar)}" loading="lazy"/>`
			: '<div class="w-10 h-10 rounded-full bg-gray-200 dark:bg-gray-700 flex items-center justify-center text-gray-500 font-bold text-sm"><span class="material-icons-round text-lg">person</span></div>';

		div.innerHTML = `
			<div class="flex justify-between items-start mb-4">
				<div class="flex items-center gap-3">
					${avatar}
					<div>
						<div class="text-sm font-bold text-gray-900 dark:text-white">${escapeHtml(review.username)}</div>
						<div class="text-xs text-text-muted">${escapeHtml(review.app_version || "")}</div>
					</div>
				</div>
				<span class="text-xs text-text-muted">${escapeHtml(review.date || "")}</span>
			</div>
			<div class="flex items-center gap-1 mb-3">${stars}</div>
			<p class="text-text-main dark:text-gray-300 text-base leading-relaxed">${escapeHtml(review.content)}</p>
		`;
		return div;
	}

	function renderStarsHtml(score) {
		let html = "";
		for (let i = 0; i < 5; i++) {
			const color =
				i < score ? "text-primary" : "text-gray-200 dark:text-gray-700";
			html += `<span class="material-icons-round text-sm ${color}">star</span>`;
		}
		return html;
	}

	function escapeHtml(str) {
		const div = document.createElement("div");
		div.textContent = str || "";
		return div.innerHTML;
	}

	document.addEventListener("DOMContentLoaded", () => {
		initReviewSort();
		initLoadMoreReviews();
		initShare();
		fetchAISummary();
	});
})();
