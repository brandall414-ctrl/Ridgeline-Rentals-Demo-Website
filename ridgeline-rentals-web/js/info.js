/* Trailside Rentals guide: 4-day forecast for the gorge from Open-Meteo (no key needed). */
(function () {
  "use strict";
  const box = document.getElementById("wx");
  if (!box) return;
  const say = (c) => c <= 1 ? "Clear" : c === 2 ? "Partly cloudy" : c === 3 ? "Cloudy" : c <= 48 ? "Fog" : c <= 57 ? "Drizzle" : c <= 67 ? "Rain" : c <= 77 ? "Snow" : c <= 82 ? "Showers" : c <= 86 ? "Snow showers" : "Thunderstorms";
  const fail = () => { box.innerHTML = "<p>The forecast didn’t load. Check the National Weather Service link below.</p>"; };
  const ctrl = new AbortController();
  const t = setTimeout(() => ctrl.abort(), 8000);
  fetch("https://api.open-meteo.com/v1/forecast?latitude=40.569&longitude=-109.615&daily=weather_code,temperature_2m_max,temperature_2m_min,precipitation_probability_max&temperature_unit=fahrenheit&timezone=America%2FDenver&forecast_days=4", { signal: ctrl.signal })
    .then((r) => (r.ok ? r.json() : Promise.reject()))
    .then(({ daily: D }) => {
      clearTimeout(t);
      box.innerHTML = D.time.map((day, i) => {
        const name = i === 0 ? "Today" : new Date(day + "T12:00:00").toLocaleDateString("en-US", { weekday: "long" });
        return `<div><span class="d">${name}</span><b>${Math.round(D.temperature_2m_max[i])}°</b><span>${say(D.weather_code[i])}, low ${Math.round(D.temperature_2m_min[i])}°</span><span class="muted">${D.precipitation_probability_max[i] ?? 0}% chance of rain or snow</span></div>`;
      }).join("");
    })
    .catch(fail);
})();
