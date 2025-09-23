// map.js
// This script initializes a Leaflet map and adds sales data by country as circle markers.
// You must provide a 'salesByCountry' object in data_map.js with country names and sales totals.
// countryCoords is now loaded from country_coords.js

document.addEventListener('DOMContentLoaded', function () {
  const map = L.map('salesMap').setView([51.505, -0.09], 3);
  L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
    attribution: '© OpenStreetMap contributors'
  }).addTo(map);

  for (const country in salesByCountry) {
    const coords = countryCoords[country] || [0, 0];
    const sales = salesByCountry[country];
    L.circleMarker(coords, {
      radius: Math.max(5, Math.log(sales)),
      fillColor: '#007bff',
      color: '#0056b3',
      weight: 1,
      fillOpacity: 0.6
    })
    .addTo(map)
    .bindPopup(`<b>${country}</b><br>Total Sales: ${sales.toLocaleString()}`);
  }
});
