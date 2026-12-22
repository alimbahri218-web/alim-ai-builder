const assert = require('assert');
const fs = require('fs');
const path = require('path');

const html = fs.readFileSync(path.join(__dirname, '..', 'index.html'), 'utf8');
const script = html.match(/<script>([\s\S]*?)<\/script>/)[1];
const ids = [
  'builder-form', 'site-name', 'site-type', 'site-description', 'accent-color',
  'color-value', 'output-title', 'code-output', 'code-tab', 'preview-tab',
  'code-panel', 'preview-panel', 'preview-frame', 'copy-button',
  'download-button', 'status'
];
const elements = {};
const makeElement = (id) => ({
  id,
  value: '',
  textContent: '',
  disabled: false,
  srcdoc: '',
  listeners: {},
  classList: { toggle() {} },
  setAttribute() {},
  addEventListener(event, callback) { this.listeners[event] = callback; },
  querySelector(selector) {
    if (selector === 'button[type="submit"]') return elements.submitButton;
    return null;
  }
});
ids.forEach((id) => { elements[id] = makeElement(id); });
elements.submitButton = makeElement('submitButton');
global.document = { getElementById: (id) => elements[id] };
global.window = { setTimeout: (callback) => callback() };
elements['site-name'].value = 'Alim <script>alert(1)</script>';
elements['site-type'].value = 'portfolio';
elements['site-description'].value = 'Portofolio <b>keren</b>';
elements['accent-color'].value = '#22d3ee';
eval(script);
elements['builder-form'].listeners.submit({ preventDefault() {} });
const generated = elements['preview-frame'].srcdoc;
assert.ok(generated.startsWith('<!doctype html>'));
assert.ok(generated.includes('Alim &lt;script&gt;alert(1)&lt;/script&gt;'));
assert.ok(!generated.includes('Alim <script>alert(1)</script>'));
assert.ok(generated.includes('Pesan sudah diterima. Terima kasih!'));
assert.strictEqual(elements['code-output'].textContent, generated);
assert.ok(!/(?:src|href)=["']https?:/i.test(generated));
console.log('static app generation ok');
