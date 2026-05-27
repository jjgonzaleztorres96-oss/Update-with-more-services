#!/usr/bin/env python3
"""Inject estimate button into nav + estimate drawer modal into all HTML pages."""
import os, re, glob

ESTIMATE_BTN = '<button class="nav-estimate-btn" id="open-estimate" type="button" aria-label="Get a free estimate">Estimate</button>'

ESTIMATE_HTML = '''
  <!-- Estimate Drawer -->
  <div class="est-overlay" id="est-overlay" role="dialog" aria-modal="true" aria-label="Get a free estimate">
    <div class="est-drawer">
      <span class="est-handle"></span>
      <div class="est-header">
        <div class="est-header-text">
          <span class="est-title">Get Your Free Estimate</span>
          <span class="est-sub">2 min form — we reply within 12 hours</span>
        </div>
        <button class="est-close" id="est-close" aria-label="Close estimate form">&#x2715;</button>
      </div>
      <!-- Step indicators -->
      <div class="est-steps">
        <div class="est-step est-step--active" data-step="1">
          <span class="est-step-dot">1</span>
          <span class="est-step-label">The Job</span>
        </div>
        <div class="est-step-line"></div>
        <div class="est-step" data-step="2">
          <span class="est-step-dot">2</span>
          <span class="est-step-label">Details</span>
        </div>
        <div class="est-step-line"></div>
        <div class="est-step" data-step="3">
          <span class="est-step-dot">3</span>
          <span class="est-step-label">Contact</span>
        </div>
      </div>
      <form id="est-form" novalidate>
        <!-- Step 1: Service + Timeline -->
        <div class="est-panel" data-panel="1">
          <p class="est-q">What would you like painted?</p>
          <div class="est-cards" id="est-service">
            <label class="est-card">
              <input type="radio" name="service" value="Interior Painting" />
              <div class="est-card-face"><span class="est-card-icon">&#x1F3E0;</span><span>Interior</span></div>
            </label>
            <label class="est-card">
              <input type="radio" name="service" value="Exterior Painting" />
              <div class="est-card-face"><span class="est-card-icon">&#x1F3E1;</span><span>Exterior</span></div>
            </label>
            <label class="est-card">
              <input type="radio" name="service" value="Cabinet Painting" />
              <div class="est-card-face"><span class="est-card-icon">&#x1FA9F;</span><span>Cabinets</span></div>
            </label>
            <label class="est-card">
              <input type="radio" name="service" value="Commercial Painting" />
              <div class="est-card-face"><span class="est-card-icon">&#x1F3E2;</span><span>Commercial</span></div>
            </label>
          </div>
          <!-- Rooms (shown only for Interior) -->
          <div class="est-rooms-wrap" id="est-rooms-wrap" style="display:none">
            <p class="est-q">How many rooms?</p>
            <div class="est-pills" id="est-rooms">
              <label class="est-pill"><input type="radio" name="rooms" value="1" /><span>1</span></label>
              <label class="est-pill"><input type="radio" name="rooms" value="2" /><span>2</span></label>
              <label class="est-pill"><input type="radio" name="rooms" value="3" /><span>3</span></label>
              <label class="est-pill"><input type="radio" name="rooms" value="4" /><span>4</span></label>
              <label class="est-pill"><input type="radio" name="rooms" value="5+" /><span>5+</span></label>
              <label class="est-pill"><input type="radio" name="rooms" value="Whole house" /><span>Whole house</span></label>
            </div>
          </div>
          <p class="est-q">When are you looking to start?</p>
          <div class="est-pills" id="est-timeline">
            <label class="est-pill"><input type="radio" name="timeline" value="ASAP" /><span>ASAP</span></label>
            <label class="est-pill"><input type="radio" name="timeline" value="Within 1 month" /><span>Within 1 month</span></label>
            <label class="est-pill"><input type="radio" name="timeline" value="1&#x2013;3 months" /><span>1&#x2013;3 months</span></label>
            <label class="est-pill"><input type="radio" name="timeline" value="Just planning" /><span>Just planning</span></label>
          </div>
          <button type="button" class="btn btn-accent est-next" data-target="2" style="width:100%;justify-content:center">Next &#x2192;</button>
        </div>
        <!-- Step 2: Details -->
        <div class="est-panel" data-panel="2" style="display:none">
          <label class="est-label">Current wall / surface colour</label>
          <input type="text" class="est-input" name="current_color" placeholder="e.g. Builder white, beige, not sure" />
          <label class="est-label">Wall / surface condition</label>
          <div class="est-pills">
            <label class="est-pill"><input type="radio" name="condition" value="Good" /><span>Good</span></label>
            <label class="est-pill"><input type="radio" name="condition" value="Minor repairs needed" /><span>Minor repairs</span></label>
            <label class="est-pill"><input type="radio" name="condition" value="Major repairs needed" /><span>Major repairs</span></label>
          </div>
          <label class="est-label">Your area / neighbourhood</label>
          <input type="text" class="est-input" name="area" placeholder="e.g. North York, Mississauga, Toronto" />
          <label class="est-label">Add photos (optional, up to 3)</label>
          <div class="est-upload" id="est-upload-zone">
            <input type="file" id="est-photos" name="photos" accept="image/*" multiple />
            <div class="est-upload-label">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" width="28" height="28"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="17 8 12 3 7 8"/><line x1="12" y1="3" x2="12" y2="15"/></svg>
              <span>Tap to add photos</span>
              <span class="est-upload-hint">JPG or PNG, max 5 MB each</span>
            </div>
            <div class="est-previews" id="est-previews"></div>
          </div>
          <label class="est-label">Additional notes (optional)</label>
          <textarea class="est-input" name="notes" rows="3" placeholder="Anything else we should know&#x2026;"></textarea>
          <div class="est-nav-row">
            <button type="button" class="est-back" data-target="1">&#x2190; Back</button>
            <button type="button" class="btn btn-accent est-next" data-target="3">Next &#x2192;</button>
          </div>
        </div>
        <!-- Step 3: Contact -->
        <div class="est-panel" data-panel="3" style="display:none">
          <p class="est-q">Almost done &#x2014; where should we send your estimate?</p>
          <div class="est-row-2">
            <div>
              <label class="est-label">First name *</label>
              <input type="text" class="est-input" name="first_name" placeholder="Jay" required />
            </div>
            <div>
              <label class="est-label">Last name</label>
              <input type="text" class="est-input" name="last_name" placeholder="Gonzalez" />
            </div>
          </div>
          <label class="est-label">Phone number *</label>
          <input type="tel" class="est-input" name="phone" placeholder="416-555-1234" />
          <label class="est-label">Email address</label>
          <input type="email" class="est-input" name="email" placeholder="you@email.com" />
          <div class="est-nav-row">
            <button type="button" class="est-back" data-target="2">&#x2190; Back</button>
            <button type="submit" class="btn btn-accent est-submit-btn" id="est-submit">Send Request</button>
          </div>
          <p class="est-fine">Free estimate &#x2014; no obligation. We reply within 12 hours.</p>
          <div id="est-status"></div>
        </div>
      </form>
      <!-- Success state -->
      <div class="est-success" id="est-success" style="display:none">
        <div class="est-success-icon">&#x2713;</div>
        <h3>Request Sent!</h3>
        <p>We&#x2019;ll reach out within 12 hours with your free written estimate.</p>
        <a href="tel:+14372423829" class="btn btn-accent" style="display:inline-flex;margin:0 auto">Call Us: 437-242-3829</a>
      </div>
    </div>
  </div>
  <script src="estimate.js"></script>'''

def has_estimate(content):
    return 'est-overlay' in content or 'open-estimate' in content

def inject_button(content):
    """Insert estimate button as first child of nav-inner (before logo)."""
    # Target: the opening div.nav-inner tag
    pattern = r'(<div class="nav-inner">)'
    replacement = r'\1\n      ' + ESTIMATE_BTN
    new_content, n = re.subn(pattern, replacement, content, count=1)
    return new_content, n > 0

def inject_modal(content):
    """Insert drawer + script before </body>."""
    if '</body>' not in content:
        return content, False
    new_content = content.replace('</body>', ESTIMATE_HTML + '\n\n</body>', 1)
    return new_content, True

def process_file(path):
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()

    if has_estimate(content):
        print(f'  SKIP (already has estimate): {os.path.basename(path)}')
        return False

    content, btn_ok = inject_button(content)
    content, modal_ok = inject_modal(content)

    if btn_ok or modal_ok:
        with open(path, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f'  OK: {os.path.basename(path)} (btn={btn_ok}, modal={modal_ok})')
        return True
    else:
        print(f'  WARN: no changes made to {os.path.basename(path)}')
        return False

root = os.path.dirname(os.path.abspath(__file__))
html_files = sorted(glob.glob(os.path.join(root, '*.html')))
# Exclude preview.html — handled separately
html_files = [f for f in html_files if 'preview' not in os.path.basename(f).lower()]

changed = 0
for path in html_files:
    if process_file(path):
        changed += 1

print(f'\nDone. {changed}/{len(html_files)} files updated.')
