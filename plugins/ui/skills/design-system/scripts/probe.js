// In-page style probe: counts the computed styles of visible elements, globally and per component.
// Run it as a function in the page (Claude in Chrome javascript_tool, Playwright browser_evaluate) and save the returned JSON.
// A component is keyed by data-component, then ARIA role, then its first class; variants by data-variant or a size/variant class.
() => {
  const visible = (el) => {
    const r = el.getBoundingClientRect();
    if (r.width < 1 || r.height < 1) return false;
    const s = getComputedStyle(el);
    return s.visibility !== 'hidden' && s.display !== 'none' && s.opacity !== '0';
  };
  const bump = (m, k) => { if (k) m[k] = (m[k] || 0) + 1; };
  const transparent = (c) => !c || c === 'rgba(0, 0, 0, 0)' || c === 'transparent';
  const font = (s) => `${s.fontFamily.split(',')[0].replace(/"/g, '')} ${s.fontSize}/${s.lineHeight} ${s.fontWeight}`;
  const counts = { radius: {}, background: {}, color: {}, border: {}, font: {}, shadow: {}, gap: {}, padding: {} };
  const components = {};
  document.querySelectorAll('nextjs-portal, vite-error-overlay, #webpack-dev-server-client-overlay').forEach((n) => n.remove());
  const componentKey = (el) => {
    const name = el.dataset.component || el.getAttribute('role') || (el.classList[0] && !/^(css|sc)-/.test(el.classList[0]) ? el.classList[0] : null);
    if (!name) return null;
    const variant = el.dataset.variant || [...el.classList].filter((c) => /(primary|secondary|outlined|contained|ghost|small|large|sm|lg)$/i.test(c)).sort().join(' ');
    return `${name}${variant ? ` [${variant}]` : ''}`;
  };
  for (const el of document.querySelectorAll('body *')) {
    if (!visible(el) || (el.closest('svg') && el.tagName !== 'svg')) continue;
    const s = getComputedStyle(el);
    if (s.borderTopLeftRadius !== '0px') bump(counts.radius, s.borderTopLeftRadius);
    if (!transparent(s.backgroundColor)) bump(counts.background, s.backgroundColor);
    if (s.backgroundImage.includes('gradient')) bump(counts.background, s.backgroundImage.slice(0, 120));
    if ([...el.childNodes].some((n) => n.nodeType === 3 && n.textContent.trim())) {
      bump(counts.color, s.color);
      bump(counts.font, `${font(s)}${s.textTransform === 'uppercase' ? ' UPPER' : ''}`);
    }
    if (s.borderTopStyle !== 'none' && s.borderTopWidth !== '0px') bump(counts.border, `${s.borderTopWidth} ${s.borderTopStyle} ${s.borderTopColor}`);
    if (s.boxShadow !== 'none') bump(counts.shadow, s.boxShadow);
    if (s.gap && s.gap !== 'normal' && s.gap !== '0px') bump(counts.gap, s.gap);
    if (s.padding !== '0px') bump(counts.padding, s.padding);
    const key = componentKey(el);
    if (!key) continue;
    const sig = JSON.stringify({
      h: Math.round(el.getBoundingClientRect().height), radius: s.borderTopLeftRadius,
      background: transparent(s.backgroundColor) ? null : s.backgroundColor, color: s.color,
      border: s.borderTopStyle === 'none' ? null : `${s.borderTopWidth} ${s.borderTopColor}`,
      font: font(s), padding: s.padding, shadow: s.boxShadow === 'none' ? null : s.boxShadow,
    });
    components[key] = components[key] || {};
    bump(components[key], sig);
  }
  const top = (m, n) => Object.fromEntries(Object.entries(m).sort((a, b) => b[1] - a[1]).slice(0, n));
  for (const k of Object.keys(counts)) counts[k] = top(counts[k], 25);
  for (const k of Object.keys(components)) components[k] = top(components[k], 6);
  return { url: location.pathname, counts, components };
}
