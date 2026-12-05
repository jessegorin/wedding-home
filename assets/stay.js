const CARTO_KEY = "cb1_5lae_1_3d080bf4fa1ab7161fa80dae";

const PLACES = [
  {
    id: "humphreys",
    name: "Humphreys Half Moon Inn",
    category: "venue",
    badge: "Wedding Venue & Hotel",
    couplePick: true,
    neighborhood: "Shelter Island • 2303 Shelter Island Dr",
    lat: 32.7138,
    lng: -117.2279,
    description: "Our ceremony, reception, and host resort right on the marina. Mention the Mammen/Gorin Wedding for 15%–25% off View Rooms & Suites.",
    mapUrl: "https://maps.google.com/?q=2303+Shelter+Island+Dr,+San+Diego,+CA+92106",
    siteUrl: "https://tinyurl.com/yncr2z8m",
    siteLabel: "Room Block"
  },
  {
    id: "la-perla-3",
    name: "La Perla #3",
    category: "food",
    badge: "Rach & Jesse Pick • Food & Drinks",
    couplePick: true,
    neighborhood: "Point Loma • 745 Emerald St / Rosecrans Area",
    lat: 32.7351,
    lng: -117.2248,
    description: "California Burritos at La Perla #3 are an absolute must—stuffed with carne asada, crispy fries, cheese, and guac just minutes from the hotel.",
    mapUrl: "https://maps.google.com/?q=La+Perla+3+Point+Loma+San+Diego",
    siteUrl: "https://maps.google.com/?q=La+Perla+3+Point+Loma+San+Diego",
    siteLabel: "Directions"
  },
  {
    id: "tom-hams",
    name: "Tom Ham's Lighthouse",
    category: "food",
    badge: "Rach & Jesse Pick • Food & Drinks",
    couplePick: true,
    neighborhood: "Harbor Island • 2150 Harbor Island Dr",
    lat: 32.7244,
    lng: -117.1932,
    description: "Right across the water from Shelter Island with unbeatable skyline views—and their Sunday seafood & champagne brunch is insane.",
    mapUrl: "https://maps.google.com/?q=2150+Harbor+Island+Dr,+San+Diego,+CA+92101",
    siteUrl: "https://tomhamslighthouse.com/",
    siteLabel: "Website"
  },
  {
    id: "ob-noodle",
    name: "OB Noodle House & Sake Bar",
    category: "food",
    badge: "Rach & Jesse Pick • Food & Drinks",
    couplePick: true,
    neighborhood: "Ocean Beach • 2218 Cable St",
    lat: 32.7495,
    lng: -117.2468,
    description: "Lively Ocean Beach favorite famous for pho, huge beer & sake lists, and spicy garlic wings that are 100% legit.",
    mapUrl: "https://maps.google.com/?q=2218+Cable+St,+San+Diego,+CA+92107",
    siteUrl: "https://obnoodlehouse.com/",
    siteLabel: "Website"
  },
  {
    id: "hodads",
    name: "Hodad's Ocean Beach",
    category: "food",
    badge: "Rach & Jesse Pick • Food & Drinks",
    couplePick: true,
    neighborhood: "Ocean Beach • 5010 Newport Ave",
    lat: 32.7469,
    lng: -117.2515,
    description: "Iconic surf-shack burger joint steps from the Ocean Beach Pier. Come hungry for massive double bacon cheeseburgers, frings, and shakes.",
    mapUrl: "https://maps.google.com/?q=5010+Newport+Ave,+San+Diego,+CA+92107",
    siteUrl: "https://hodadsoceanbeach.com/",
    siteLabel: "Website"
  },
  {
    id: "earlybird",
    name: "Earlybird Breakfast Burritos",
    category: "food",
    badge: "Rach & Jesse Pick • Food & Drinks",
    couplePick: true,
    neighborhood: "Pacific Beach • 4505 Mission Blvd",
    lat: 32.7966,
    lng: -117.2555,
    description: "Start your beach morning right with loaded, tater-tot-packed breakfast burritos right by the boardwalk in Pacific Beach.",
    mapUrl: "https://maps.google.com/?q=4505+Mission+Blvd+Ste+D,+San+Diego,+CA+92109",
    siteUrl: "https://www.earlybirdbreakfastburritos.com/",
    siteLabel: "Website"
  },
  {
    id: "tacos-el-gordo",
    name: "Tacos El Gordo",
    category: "food",
    badge: "Rach & Jesse Pick • Food & Drinks",
    couplePick: true,
    neighborhood: "Gaslamp Quarter • 511 F St",
    lat: 32.7136,
    lng: -117.1599,
    description: "Authentic Tijuana-style street tacos on handmade corn tortillas—don't miss the adobada carved straight off the spit.",
    mapUrl: "https://maps.google.com/?q=511+F+St,+San+Diego,+CA+92102",
    siteUrl: "https://tacoselgordobc.com/",
    siteLabel: "Website"
  },
  {
    id: "prince-street",
    name: "Prince Street Pizza",
    category: "food",
    badge: "Rach & Jesse Pick • Food & Drinks",
    couplePick: true,
    neighborhood: "Gaslamp Quarter • 415 Market St",
    lat: 32.7115,
    lng: -117.1607,
    description: "Grab a thick, crispy-edged Sicilian square slice (especially the Spicy Spring with pepperoni cups) in the heart of the Gaslamp.",
    mapUrl: "https://maps.google.com/?q=415+Market+St,+San+Diego,+CA+92101",
    siteUrl: "https://locations.princestreetpizza.com/san-diego-gaslamp",
    siteLabel: "Website"
  },
  {
    id: "in-n-out",
    name: "In-N-Out Burger",
    category: "food",
    badge: "Rach & Jesse Pick • Food & Drinks",
    couplePick: true,
    neighborhood: "Midway / Point Loma • 3102 Sports Arena Blvd",
    lat: 32.7534,
    lng: -117.2071,
    description: "Yes, In-N-Out really is that good. If you don't live in California, order a Double-Double Animal Style with fries—it's worth it.",
    mapUrl: "https://maps.google.com/?q=3102+Sports+Arena+Blvd,+San+Diego,+CA+92110",
    siteUrl: "https://locations.in-n-out.com/123",
    siteLabel: "Menu"
  },
  {
    id: "mitchs",
    name: "Mitch's Seafood",
    category: "food",
    badge: "Local Favorite • Food & Drinks",
    couplePick: false,
    neighborhood: "Point Loma • 1403 Scott St",
    lat: 32.7219,
    lng: -117.2265,
    description: "Casual dockside counter spot overlooking the sportfishing harbor serving ultra-fresh grilled fish tacos, ceviche, and crab cakes.",
    mapUrl: "https://maps.google.com/?q=1403+Scott+St,+San+Diego,+CA+92106",
    siteUrl: "https://mitchsseafood.com/",
    siteLabel: "Website"
  },
  {
    id: "liberty-market",
    name: "Liberty Public Market",
    category: "food",
    badge: "Local Favorite • Food & Drinks",
    couplePick: false,
    neighborhood: "Point Loma • 2820 Historic Decatur Rd",
    lat: 32.7412,
    lng: -117.2116,
    description: "Lively indoor-outdoor food hall in Liberty Station with dozens of local food stalls, craft cocktails, wine, and artisan shops.",
    mapUrl: "https://maps.google.com/?q=2820+Historic+Decatur+Rd,+San+Diego,+CA+92106",
    siteUrl: "https://libertypublicmarket.com/",
    siteLabel: "Website"
  },
  {
    id: "bali-hai",
    name: "Bali Hai Restaurant",
    category: "drinks",
    badge: "Local Favorite • Drinks",
    couplePick: false,
    neighborhood: "Shelter Island • 2230 Shelter Island Dr",
    lat: 32.7224,
    lng: -117.2217,
    description: "Walkable from Humphreys at the north tip of Shelter Island—famous for panoramic bay views and their strong World Famous Mai Tais.",
    mapUrl: "https://maps.google.com/?q=2230+Shelter+Island+Dr,+San+Diego,+CA+92106",
    siteUrl: "https://www.balihairestaurant.com/",
    siteLabel: "Website"
  },
  {
    id: "eppig",
    name: "Eppig Brewing Waterfront Biergarten",
    category: "drinks",
    badge: "Local Favorite • Drinks",
    couplePick: false,
    neighborhood: "Point Loma • 2817 Dickens St",
    lat: 32.7225,
    lng: -117.2261,
    description: "Sunny harborfront patio right next to the marina—grab a crisp local lager or IPA and watch the boats roll in.",
    mapUrl: "https://maps.google.com/?q=2817+Dickens+St,+San+Diego,+CA+92106",
    siteUrl: "https://www.eppigbrewing.com/",
    siteLabel: "Website"
  },
  {
    id: "portside-coffee",
    name: "Portside Coffee & Gelato",
    category: "drinks",
    badge: "Local Favorite • Coffee",
    couplePick: false,
    neighborhood: "Shelter Island • 2760 Shelter Island Dr",
    lat: 32.7192,
    lng: -117.2259,
    description: "Cozy marina-side espresso and gelato stop just a 5-minute walk from Humphreys for morning lattes or an afternoon sweet treat.",
    mapUrl: "https://maps.google.com/?q=2760+Shelter+Island+Dr,+San+Diego,+CA+92106",
    siteUrl: "https://maps.google.com/?q=2760+Shelter+Island+Dr,+San+Diego,+CA+92106",
    siteLabel: "Directions"
  },
  {
    id: "ocean-beach",
    name: "Ocean Beach & OB Pier",
    category: "activities",
    badge: "Rach & Jesse Pick • Beach",
    couplePick: true,
    neighborhood: "Ocean Beach • Newport Ave & Abbott St",
    lat: 32.7484,
    lng: -117.2533,
    description: "Laid-back surf town with wide sandy beaches, Dog Beach at the north end, vintage shops on Newport Ave, and great sunset views.",
    mapUrl: "https://maps.google.com/?q=Ocean+Beach,+San+Diego,+CA",
    siteUrl: "https://maps.google.com/?q=Ocean+Beach,+San+Diego,+CA",
    siteLabel: "Explore"
  },
  {
    id: "pacific-beach",
    name: "Pacific Beach & Crystal Pier",
    category: "activities",
    badge: "Rach & Jesse Pick • Beach",
    couplePick: true,
    neighborhood: "Pacific Beach • Grand Ave & Ocean Blvd",
    lat: 32.7962,
    lng: -117.2577,
    description: "Classic Southern California beach scene with a lively oceanfront boardwalk, surfers, casual beach bars, and iconic Crystal Pier.",
    mapUrl: "https://maps.google.com/?q=Crystal+Pier,+Pacific+Beach,+San+Diego,+CA",
    siteUrl: "https://maps.google.com/?q=Crystal+Pier,+Pacific+Beach,+San+Diego,+CA",
    siteLabel: "Explore"
  },
  {
    id: "la-jolla",
    name: "La Jolla Beach & Cove",
    category: "activities",
    badge: "Rach & Jesse Pick • Beach",
    couplePick: true,
    neighborhood: "La Jolla • 1100 Coast Blvd",
    lat: 32.8509,
    lng: -117.2713,
    description: "Dramatic sea cliffs, turquoise coves, snorkeling, and resident sea lions lounging along the shoreline.",
    mapUrl: "https://maps.google.com/?q=La+Jolla+Cove,+San+Diego,+CA",
    siteUrl: "https://maps.google.com/?q=La+Jolla+Cove,+San+Diego,+CA",
    siteLabel: "Explore"
  },
  {
    id: "torrey-pines",
    name: "Torrey Pines Natural Reserve & Golf",
    category: "activities",
    badge: "Rach & Jesse Pick • Outdoors & Golf",
    couplePick: true,
    neighborhood: "La Jolla / Del Mar • 12600 N Torrey Pines Rd",
    lat: 32.9198,
    lng: -117.2528,
    description: "Breathtaking sandstone coastal bluffs overlooking the Pacific—right next to the world-famous Torrey Pines Golf Course.",
    mapUrl: "https://maps.google.com/?q=12600+N+Torrey+Pines+Rd,+La+Jolla,+CA+92037",
    siteUrl: "https://www.parks.ca.gov/torreypines",
    siteLabel: "Park Info"
  },
  {
    id: "balboa-park",
    name: "Balboa Park",
    category: "activities",
    badge: "Rach & Jesse Pick • Culture & Gardens",
    couplePick: true,
    neighborhood: "Central San Diego • 1549 El Prado",
    lat: 32.7341,
    lng: -117.1446,
    description: "San Diego's crown-jewel cultural park featuring Spanish-Renaissance architecture, lush botanical gardens, museums, and the San Diego Zoo.",
    mapUrl: "https://maps.google.com/?q=Balboa+Park,+San+Diego,+CA",
    siteUrl: "https://balboapark.org/",
    siteLabel: "Website"
  },
  {
    id: "sunset-cliffs",
    name: "Sunset Cliffs Natural Park",
    category: "activities",
    badge: "Local Favorite • Views",
    couplePick: false,
    neighborhood: "Point Loma • Ladera St & Sunset Cliffs Blvd",
    lat: 32.7195,
    lng: -117.2562,
    description: "Just 10 minutes from Humphreys—carved coastal bluffs and tide pools that deliver the best golden-hour sunset views in town.",
    mapUrl: "https://maps.google.com/?q=Sunset+Cliffs+Natural+Park,+San+Diego,+CA",
    siteUrl: "https://maps.google.com/?q=Sunset+Cliffs+Natural+Park,+San+Diego,+CA",
    siteLabel: "Directions"
  }
];

// Initialize Leaflet Map centered to show Shelter Island, OB, PB, Downtown & La Jolla
const map = L.map("sd-map", {
  center: [32.755, -117.215],
  zoom: window.innerWidth <= 600 ? 10 : 11,
  scrollWheelZoom: false
});

// Frame every pin on load, whatever the screen size
map.fitBounds(PLACES.map((p) => [p.lat, p.lng]), { padding: [24, 24] });

// Keep tiles sized correctly after rotation / resize
window.addEventListener("resize", () => map.invalidateSize());

function createTileLayer(styleName) {
  return L.tileLayer(
    `https://basemaps.cartocdn.com/rastertiles/${styleName}/{z}/{x}/{y}.png?key=${CARTO_KEY}`,
    {
      attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> &copy; <a href="https://carto.com/attributions">CARTO</a>',
      subdomains: "abcd",
      maxZoom: 19
    }
  );
}

let currentTileLayer = createTileLayer("voyager").addTo(map);

// Style Switcher
document.querySelectorAll(".style-chip").forEach((btn) => {
  btn.addEventListener("click", () => {
    document.querySelectorAll(".style-chip").forEach((b) => b.classList.remove("active"));
    btn.classList.add("active");
    const styleName = btn.dataset.style;
    map.removeLayer(currentTileLayer);
    currentTileLayer = createTileLayer(styleName).addTo(map);
  });
});

// Custom Markers
const markers = {};

function getMarkerIcon(place) {
  const isVenue = place.category === "venue";
  const bg = isVenue ? "#f7e29c" : place.couplePick ? "#00b8c4" : "#d4af37";
  const ring = isVenue ? "#071226" : "#071226";
  const size = isVenue ? 22 : 16;

  return L.divIcon({
    className: "custom-pin",
    html: `<div style="
      width:${size}px;
      height:${size}px;
      background:${bg};
      border:3px solid ${ring};
      border-radius:50%;
      box-shadow:0 0 0 2px ${bg}, 0 4px 10px rgba(0,0,0,0.55);
    "></div>`,
    iconSize: [size, size],
    iconAnchor: [size / 2, size / 2]
  });
}

PLACES.forEach((place) => {
  const marker = L.marker([place.lat, place.lng], { icon: getMarkerIcon(place) }).addTo(map);
  marker.bindPopup(`
    <div class="popup-cat">${place.badge}</div>
    <div class="popup-title">${place.name}</div>
    <div class="popup-desc">${place.description}</div>
    <a class="popup-link" href="${place.mapUrl}" target="_blank" rel="noopener">Open in Google Maps →</a>
  `, {
    maxWidth: Math.min(300, window.innerWidth - 80),
    autoPanPadding: [16, 16]
  });
  marker.on("click", () => highlightCard(place.id));
  markers[place.id] = marker;
});

function highlightCard(id) {
  document.querySelectorAll(".place-card").forEach((card) => {
    card.classList.toggle("highlighted", card.dataset.id === id);
  });
}

// Render Place Cards
const gridEl = document.getElementById("places-grid");

function renderPlaces(filter) {
  gridEl.innerHTML = "";
  const visiblePlaces = filter === "all" ? PLACES : PLACES.filter((p) => p.category === filter);

  // Update map markers visibility
  PLACES.forEach((p) => {
    const show = filter === "all" || p.category === filter;
    if (show && !map.hasLayer(markers[p.id])) {
      markers[p.id].addTo(map);
    } else if (!show && map.hasLayer(markers[p.id])) {
      map.removeLayer(markers[p.id]);
    }
  });

  visiblePlaces.forEach((place) => {
    const TABS = [
      { prefix: "Rach & Jesse Pick • ", cardClass: "is-pick", tabClass: "", icon: "♥", label: "Rach &amp; Jesse Pick" },
      { prefix: "Local Favorite • ", cardClass: "is-local", tabClass: "local-tab", icon: "★", label: "Local Favorite" }
    ];
    const tab = TABS.find((t) => place.badge.startsWith(t.prefix));
    const badgeText = tab ? place.badge.slice(tab.prefix.length) : place.badge;
    const badgeClass = place.couplePick && !tab ? "couple-pick" : "";

    const card = document.createElement("article");
    card.className = "place-card" + (tab ? " " + tab.cardClass : "");
    card.dataset.id = place.id;
    card.innerHTML = `
      ${tab ? `<span class="pick-tab ${tab.tabClass}"><span aria-hidden="true">${tab.icon}</span> ${tab.label}</span>` : ""}
      <div>
        <div class="place-top">
          <h3>${place.name}</h3>
          <span class="place-badge ${badgeClass}">${badgeText}</span>
        </div>
        <div class="place-meta">${place.neighborhood}</div>
        <p class="place-desc">${place.description}</p>
      </div>
      <div class="place-actions">
        <a class="place-btn" href="${place.mapUrl}" target="_blank" rel="noopener">Google Maps</a>
        <a class="place-btn secondary" href="${place.siteUrl}" target="_blank" rel="noopener">${place.siteLabel}</a>
      </div>
    `;

    card.addEventListener("click", (e) => {
      if (e.target.tagName === "A") return;
      highlightCard(place.id);
      map.flyTo([place.lat, place.lng], 14, { duration: 0.8 });
      markers[place.id].openPopup();
      const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
      document.getElementById("sd-map").scrollIntoView({
        behavior: reduceMotion ? "auto" : "smooth",
        block: window.innerWidth <= 600 ? "start" : "nearest"
      });
    });

    gridEl.appendChild(card);
  });
}

// Category Filter Listeners
document.querySelectorAll("#category-filters .chip").forEach((btn) => {
  btn.addEventListener("click", () => {
    document.querySelectorAll("#category-filters .chip").forEach((b) => b.classList.remove("active"));
    btn.classList.add("active");
    renderPlaces(btn.dataset.filter);
  });
});

renderPlaces("all");
