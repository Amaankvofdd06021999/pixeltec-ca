"""Contact page. The form only prepares a local email draft; see src/static/app.js."""

from components import arrow, art, label, pixel_word
from layout import page
from content import SERVICES


def build():
    contact = f'''
    <section class="contact-page section lavender">
        <div>
            {label('MAKE YOURSELF AT HOME')}
            <h1>Good things<br>start with <br>{pixel_word('hello.', 2, 4)}</h1>
            <p>A new idea, a fresh chapter, or a problem that needs a different perspective. We’d love to hear it.</p>
            <a class="contact-email" href="mailto:hi@pixeltec.ca">hi@pixeltec.ca {arrow()}</a>
            {art('mascot','contact-mascot')}
        </div>
        <div class="form-paper"><span class="aside">tell us a little about it</span>
            <form id="contact-form">
                <div class="form-two">
                    <label>Your name<input name="name" autocomplete="name" placeholder="Your name" required maxlength="120"></label>
                    <label>Email address<input name="email" type="email" autocomplete="email" placeholder="you@company.com" required maxlength="200"></label>
                </div>
                <label>Company or website <span>(optional)</span><input name="company" autocomplete="organization" placeholder="A little context helps" maxlength="200"></label>
                <fieldset>
                    <legend>What are you thinking about?</legend>
                    <div class="service-choices">
                        {''.join(f'<label><input type="checkbox" name="services" value="{s["name"]}" data-service="{s["slug"]}"><span>{s["name"]}</span></label>' for s in SERVICES)}
                        <label><input type="checkbox" name="services" value="Let’s figure it out"><span>Let’s figure it out</span></label>
                    </div>
                </fieldset>
                <label>What would you like to make happen?
                    <textarea name="message" rows="4" placeholder="Your idea, the problem, or what you’re hoping to change…" required maxlength="5000"></textarea>
                </label>
                <div class="form-two">
                    <label>Budget range <span>(optional)</span>
                        <select name="budget">
                            <option value="Not decided">Let’s discuss</option>
                            <option>Under CAD 5,000</option>
                            <option>CAD 5,000–15,000</option>
                            <option>CAD 15,000–30,000</option>
                            <option>CAD 30,000+</option>
                        </select>
                    </label>
                    <label>Timing <span>(optional)</span>
                        <select name="timing">
                            <option>I’m exploring</option>
                            <option>Ready to start</option>
                            <option>Within 1–3 months</option>
                            <option>There’s a specific deadline</option>
                        </select>
                    </label>
                </div>
                <button type="submit" class="button">Prepare my inquiry {arrow()}</button>
                <p class="form-hint">We’ll prepare an email for you to review and send. Nothing is submitted by this form.</p>
                <div id="inquiry-result" hidden aria-live="polite">
                    <h3>Your first hello, ready to go.</h3>
                    <p>Open it in your email app, or copy the inquiry and send it to hi@pixeltec.ca.</p>
                    <a id="email-draft" class="button" target="_blank">Open email draft {arrow()}</a>
                    <button type="button" class="copy-brief">Copy inquiry</button>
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
        <div class="three-columns">
            <article><span>01</span>
                <h3>We get to know the idea</h3>
                <p>We read what you send and start with a conversation about your goals and context.</p>
            </article>
            <article><span>02</span>
                <h3>We find the right shape</h3>
                <p>Together, we clarify priorities, what’s included, and the way we’ll work.</p>
            </article>
            <article><span>03</span>
                <h3>We make a plan</h3>
                <p>You receive a proposal with deliverables, milestones, and pricing before work begins.</p>
            </article>
        </div>
    </section>
    '''
    page(
        'contact',
        'Let’s talk',
        contact,
        desc='Tell Pixeltec about your next branding, website, product, business systems, GoHighLevel, or motion project.',
    )
