(() => {
  "use strict";

  const AD_CLIENT = "ca-pub-6247409434954317";

  function isProductionHost(hostname) {
    return hostname === "scpdocs.link" || hostname === "www.scpdocs.link";
  }

  function isLocalPreview(hostname, protocol) {
    return (
      protocol === "file:" ||
      hostname === "localhost" ||
      hostname === "127.0.0.1" ||
      hostname === "[::1]"
    );
  }

  function isConfiguredSlot(slotId) {
    return /^\d{6,}$/.test(String(slotId || "").trim());
  }

  function renderLocalPreview(slotEl) {
    slotEl.classList.add("ad-slot-preview");
    const frame = slotEl.querySelector(".ad-slot-frame");
    if (!frame) return;

    const slotName = slotEl.dataset.adName || "Display Unit";
    const slotSize = slotEl.dataset.adSize || "Responsive";
    const slotId = slotEl.dataset.adSlotId || "";
    const statusText = isConfiguredSlot(slotId)
      ? `Slot #${slotId}`
      : "AdSense ユニット作成後に自動表示";

    const box = document.createElement("div");
    box.className = "ad-preview-box";

    const title = document.createElement("strong");
    title.textContent = `Google AdSense · ${slotSize}`;

    const desc = document.createElement("span");
    desc.textContent = `${slotName} (${AD_CLIENT})`;

    const note = document.createElement("small");
    note.textContent = `ローカル確認プレビュー · ${statusText}`;

    box.append(title, desc, note);
    frame.replaceChildren(box);
  }

  function initAds() {
    const slots = [...document.querySelectorAll(".ad-slot")];
    if (slots.length === 0) return;

    const { hostname, protocol } = window.location;
    if (isLocalPreview(hostname, protocol)) {
      slots.forEach(renderLocalPreview);
      return;
    }

    if (!isProductionHost(hostname)) {
      slots.forEach(slotEl => {
        slotEl.hidden = true;
      });
      return;
    }

    function watchAdStatus(slotEl, ins) {
      const sync = () => {
        const status = ins.getAttribute("data-ad-status");
        if (status === "filled") {
          slotEl.classList.remove("ad-slot-pending");
          slotEl.hidden = false;
        } else if (status === "unfilled") {
          slotEl.classList.remove("ad-slot-pending");
          slotEl.hidden = true;
        } else {
          // Keep full container width (so AdSense never hits availableWidth=0)
          // while collapsing height to 0px until an ad actually fills.
          slotEl.classList.add("ad-slot-pending");
        }
      };
      sync();
      if (typeof MutationObserver === "function") {
        const observer = new MutationObserver(sync);
        observer.observe(ins, { attributes: true, attributeFilter: ["data-ad-status"] });
      }
    }

    for (const slotEl of slots) {
      const ins = slotEl.querySelector("ins.adsbygoogle");
      const slotId = ins?.getAttribute("data-ad-slot") || "";
      if (!ins || !isConfiguredSlot(slotId)) {
        slotEl.hidden = true;
        continue;
      }
      watchAdStatus(slotEl, ins);
      try {
        (window.adsbygoogle = window.adsbygoogle || []).push({});
      } catch (_) {
        // AdSense script may be blocked by user privacy extensions; keep layout intact.
      }
    }
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", initAds, { once: true });
  } else {
    initAds();
  }
})();
