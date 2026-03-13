/* =============================================================
   TechPulse Blog — JavaScript
   ============================================================= */

document.addEventListener('DOMContentLoaded', function() {
    initHeader();
    initMobileMenu();
    initNewsletter();
    initReadingProgress();
    initCurrentDate();
    initAnimations();
});

/* ----- Sticky Header with Shadow ----- */
function initHeader() {
    const header = document.getElementById('site-header');
    if (!header) return;

    let lastScroll = 0;
    window.addEventListener('scroll', function() {
        const currentScroll = window.pageYOffset;
        if (currentScroll > 50) {
            header.classList.add('scrolled');
        } else {
            header.classList.remove('scrolled');
        }
        lastScroll = currentScroll;
    }, { passive: true });
}

/* ----- Mobile Menu Toggle ----- */
function initMobileMenu() {
    const menuBtn = document.getElementById('mobile-menu-btn');
    const mainNav = document.getElementById('main-nav');
    if (!menuBtn || !mainNav) return;

    menuBtn.addEventListener('click', function() {
        this.classList.toggle('active');
        mainNav.classList.toggle('active');
    });

    // Close menu on link click
    mainNav.querySelectorAll('.nav-link').forEach(function(link) {
        link.addEventListener('click', function() {
            menuBtn.classList.remove('active');
            mainNav.classList.remove('active');
        });
    });

    // Close on outside click
    document.addEventListener('click', function(e) {
        if (!menuBtn.contains(e.target) && !mainNav.contains(e.target)) {
            menuBtn.classList.remove('active');
            mainNav.classList.remove('active');
        }
    });
}

/* ----- Newsletter AJAX Submission ----- */
function initNewsletter() {
    // Main newsletter form
    setupNewsletterForm('newsletter-form', 'newsletter-message');
    // Sidebar newsletter form
    setupNewsletterForm('sidebar-newsletter-form', 'sidebar-nl-message');
}

function setupNewsletterForm(formId, messageId) {
    const form = document.getElementById(formId);
    const message = document.getElementById(messageId);
    if (!form || !message) return;

    form.addEventListener('submit', function(e) {
        e.preventDefault();

        const formData = new FormData(form);
        const btn = form.querySelector('button[type="submit"]');
        const originalText = btn.textContent;

        btn.textContent = 'Subscribing...';
        btn.disabled = true;

        fetch('/newsletter/signup/', {
            method: 'POST',
            body: formData,
            headers: {
                'X-Requested-With': 'XMLHttpRequest',
            }
        })
        .then(function(response) { return response.json(); })
        .then(function(data) {
            message.textContent = data.message;
            message.style.color = data.success ? '#00b894' : '#e17055';

            if (data.success) {
                form.reset();
                message.style.color = '#00b894';
            }

            btn.textContent = originalText;
            btn.disabled = false;

            // Clear message after 5 seconds
            setTimeout(function() {
                message.textContent = '';
            }, 5000);
        })
        .catch(function() {
            message.textContent = 'Network error. Please try again.';
            message.style.color = '#e17055';
            btn.textContent = originalText;
            btn.disabled = false;
        });
    });
}

/* ----- Reading Progress Bar ----- */
function initReadingProgress() {
    const progressBar = document.getElementById('reading-progress');
    if (!progressBar) return;

    window.addEventListener('scroll', function() {
        const docHeight = document.documentElement.scrollHeight - window.innerHeight;
        const scrolled = window.pageYOffset;
        const progress = (scrolled / docHeight) * 100;
        progressBar.style.width = Math.min(progress, 100) + '%';
    }, { passive: true });
}

/* ----- Current Date Display ----- */
function initCurrentDate() {
    const dateEl = document.getElementById('current-date');
    if (!dateEl) return;

    const options = {
        weekday: 'long',
        year: 'numeric',
        month: 'long',
        day: 'numeric'
    };
    dateEl.textContent = new Date().toLocaleDateString('en-US', options);
}

/* ----- Fade-in Animations on Scroll ----- */
function initAnimations() {
    if (!('IntersectionObserver' in window)) return;

    const observer = new IntersectionObserver(function(entries) {
        entries.forEach(function(entry) {
            if (entry.isIntersecting) {
                entry.target.style.animationPlayState = 'running';
                observer.unobserve(entry.target);
            }
        });
    }, { threshold: 0.1 });

    document.querySelectorAll('.article-card, .category-card').forEach(function(card) {
        card.style.animationPlayState = 'paused';
        observer.observe(card);
    });
}

/* ----- Social Share (Web Share API with fallback) ----- */
function shareArticle(title, url) {
    if (navigator.share) {
        navigator.share({
            title: title,
            url: url
        }).catch(function() {});
    }
}
