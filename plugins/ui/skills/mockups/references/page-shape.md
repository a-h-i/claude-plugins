# Mockup page shape

A body file's first line is the page title; the rest is built from these parts, in order:

```html
Email notifications on the settings page
<div class="mock-page">
  <header class="mock-intro">
    <span class="mock-eyebrow">plan name · iteration 2</span>
    <h1>Email notifications on the settings page</h1>
    <p>One sentence on what the user does here.</p>
    <dl class="mock-basis">
      <dt>Today</dt><dd>Profile editing: dialog at <code>src/settings.html:5</code></dd>
      <dt>Change</dt><dd>An email notifications toggle under Time zone.</dd>
      <dt>System</dt><dd>design-system/ (or "none: built from src/styles.css")</dd>
    </dl>
  </header>

  <section class="mock-screen">
    <div class="mock-label"><h2>Settings, profile dialog open</h2><span>today's pattern</span></div>
    <div class="ds-app"> ... the app, with the design system's prefixed classes ... </div>
    <p class="mock-note">What to look at, and any rule the picture can't show.</p>
  </section>
</div>
```

- `mock-options` wraps two or more `mock-screen`s side by side: today's pattern first, then the
  one labelled "changes the pattern".
- `{{icon:<name>}}` inserts a 20px icon, `{{icon:<name>:s}}` a 16px one; the builder lists the
  names it knows when one is unknown.
- `mock-*` classes come from the builder's `frame.css`; everything inside a screen uses the design
  system's classes and token variables only.
