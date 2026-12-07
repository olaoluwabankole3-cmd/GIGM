'use strict';
const planner = document.getElementById('planner');
if (planner) {
  const { origin, destination, depart, trip, returnDate } = planner.elements;
  const today = new Date();
  const localToday = new Date(today.getTime() - today.getTimezoneOffset() * 60000).toISOString().slice(0, 10);
  depart.min = localToday;
  function updateFields() {
    destination.setCustomValidity(origin.value.trim() && origin.value.trim().toLowerCase() === destination.value.trim().toLowerCase() ? 'Choose a different destination.' : '');
    if (returnDate) {
      const returning = trip.value === 'Return';
      returnDate.parentNode.hidden = !returning;
      returnDate.disabled = !returning;
      returnDate.required = returning;
      returnDate.min = depart.value || localToday;
    }
    planner.querySelector('output').textContent = '';
  }
  planner.addEventListener('input', updateFields);
  updateFields();
  planner.addEventListener('submit', event => {
    event.preventDefault();
    const fields = [...planner.querySelectorAll('input, select')].filter(input => !input.disabled);
    const output = planner.querySelector('output');
    output.textContent = fields.map(input => input.parentNode.firstChild.textContent.trim() + ' · ' + input.value).join('  /  ');
    const handoff = document.querySelector('.steps + .deskButton');
    if (handoff) output.append(document.createElement('br'), handoff.cloneNode(true));
  });
}
const search = document.getElementById('terminalSearch');
if (search) {
  const listings = [...document.querySelectorAll('.station')];
  search.addEventListener('input', () => {
    const words = search.value.trim().toLowerCase().split(/\s+/);
    let count = 0;
    for (const listing of listings) {
      const text = listing.textContent;
      listing.hidden = !words.every(word => text.toLowerCase().includes(word));
      if (!listing.hidden) count++;
    }
    document.getElementById('matches').textContent = count ? count + (count === 1 ? ' listing' : ' listings') : 'No matches. Try a terminal name or a nearby city.';
  });
}

import('./route-menu.js');
