// Footer "Last updated": GitHub Pages sends a Last-Modified header with each deploy,
// which the browser exposes as document.lastModified.
const updated = document.getElementById('last-updated');
if (updated) {
  const d = new Date(document.lastModified);
  if (!isNaN(d)) {
    updated.dateTime = d.toISOString().slice(0, 10);
    updated.textContent = d.toLocaleDateString('en-US', { year: 'numeric', month: 'long', day: 'numeric' });
  }
}
