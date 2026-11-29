"""Contact page. The form only prepares a local email draft; see src/static/app.js."""

import json
from html import escape

from components import arrow, art, label, pixel_word, process_steps
from layout import page
from content import OFFERS, PACKAGES, SERVICES

# Package and offer names by id, so a link such as /contact/?package=brand-grow can name it in the brief.
CHOICES = escape(json.dumps({p['id']: p['name'] for p in PACKAGES + OFFERS}), quote=True)


def build():
    contact = f'''
    <section class="contact-page section lavender">
        <div>
            {label('MAKE YOURSELF AT HOME')}
            <h1>Start a<br>{pixel_word('project.', 2, 5)}</h1>
            <p>Tell us the problem, the budget and the timing. We’ll reply with next steps and a time for a discovery call.</p>
            <a class="contact-email" href="mailto:hi@pixeltec.ca">hi@pixeltec.ca {arrow()}</a>
            {art('mascot','contact-mascot')}
        </div>
        <div class="form-paper"><span class="aside">tell us a little about it</span>
            <form id="contact-form" data-choices="{CHOICES}">
                <div class="form-two">
                    <label>Your name<input name="name" autocomplete="name" placeholder="Your name" required maxlength="120"></label>
                    <label>Email address<input name="email" type="email" autocomplete="email" placeholder="you@company.com" required maxlength="200"></label>
                </div>
                <label>Company and website<input name="company" autocomplete="organization" placeholder="Company name, website" required maxlength="200"></label>
                <fieldset>
                    <legend>What do you need?</legend>
                    <div class="service-choices">
                        {''.join(f'<label><input type="checkbox" name="services" value="{s["name"]}" data-service="{s["slug"]}"><span>{s["name"]}</span></label>' for s in SERVICES)}
                        <label><input type="checkbox" name="services" value="Not sure yet"><span>Not sure yet</span></label>
                    </div>
                </fieldset>
                <label>The problem, in a few lines <span>(optional)</span>
                    <textarea name="message" rows="4" placeholder="What needs to change, who it affects, and any deadline…" maxlength="5000"></textarea>
                </label>
                <div class="form-two">
                    <label>Budget
                        <select name="budget" required>
                            <option value="">Choose a range</option>
                            <option>Under CAD 5,000</option>
                            <option>CAD 5,000–10,000</option>
                            <option>CAD 10,000–25,000</option>
                            <option>CAD 25,000–50,000</option>
                            <option>CAD 50,000+</option>
                            <option>Not sure yet</option>
                        </select>
                    </label>
                    <label>Timeline
                        <select name="timing" required>
                            <option value="">Choose one</option>
                            <option>Exploring</option>
                            <option>Within 3 months</option>
                            <option>Fixed deadline</option>
                        </select>
                    </label>
                </div>
                <button type="submit" class="button">Send a project brief {arrow()}</button>
                <p class="form-hint">This opens a ready-written email for you to review and send. Nothing is sent until you press send.</p>
                <div id="inquiry-result" hidden aria-live="polite">
                    <h3>Your project brief, ready to send.</h3>
                    <p>Open it in your email app, or copy the inquiry and send it to hi@pixeltec.ca.</p>
                    <a id="email-draft" class="button" target="_blank">Open email draft {arrow()}</a>
                    <button type="button" class="copy-brief">Copy brief</button>
                    <textarea id="prepared-inquiry" readonly aria-label="Prepared inquiry"></textarea>
                    <span class="copy-status" aria-live="polite"></span>
                </div>
            </form>
        </div>
    </section>
    <section class="section cream">
        <div class="section-heading">
            <h2>What happens next?</h2>
            {art('plane', 'heading-art')}
        </div>
        {process_steps()}
    </section>
    '''
    page(
        'contact',
        'Start a project',
        contact,
        desc='Tell Pixeltec about your next branding, website, product, business systems, GoHighLevel, or motion project.',
    )
