/**
 * Kriptografi Klasik — Main JavaScript
 * Theme toggle, clipboard with feedback, button microinteractions
 */

document.addEventListener('DOMContentLoaded', () => {
    initTheme();
    initAnimations();
    initButtonEffects();
});

/* ========== Theme Toggle ========== */
function initTheme() {
    const toggle = document.getElementById('themeToggle');
    const icon = document.getElementById('themeIcon');
    const html = document.documentElement;

    const savedTheme = localStorage.getItem('theme') || 'dark';
    html.setAttribute('data-bs-theme', savedTheme);
    updateThemeIcon(icon, savedTheme);

    if (toggle) {
        toggle.addEventListener('click', () => {
            const current = html.getAttribute('data-bs-theme');
            const next = current === 'dark' ? 'light' : 'dark';

            html.setAttribute('data-bs-theme', next);
            localStorage.setItem('theme', next);
            updateThemeIcon(icon, next);

            // Feedback
            showToast(next === 'dark' ? 'Mode gelap aktif' : 'Mode terang aktif', 'info');
        });
    }
}

function updateThemeIcon(icon, theme) {
    if (!icon) return;
    icon.className = theme === 'dark' ? 'bi bi-moon-stars-fill' : 'bi bi-sun-fill';
}

/* ========== Clipboard ========== */
function copyToClipboard(elementId) {
    const el = document.getElementById(elementId);
    if (!el) return;

    const text = el.textContent || el.innerText;

    // Find the copy button near the element
    const btn = el.parentElement.querySelector('[onclick*="copyToClipboard"]');

    navigator.clipboard.writeText(text).then(() => {
        showCopyFeedback(btn);
        showToast('Teks berhasil disalin!', 'success');
    }).catch(() => {
        // Fallback
        const range = document.createRange();
        range.selectNodeContents(el);
        const selection = window.getSelection();
        selection.removeAllRanges();
        selection.addRange(range);
        document.execCommand('copy');
        selection.removeAllRanges();
        showCopyFeedback(btn);
        showToast('Teks berhasil disalin!', 'success');
    });
}

function showCopyFeedback(btn) {
    if (!btn) return;
    const originalHTML = btn.innerHTML;
    btn.innerHTML = '<i class="bi bi-check2 me-1"></i>Tersalin';
    btn.classList.add('copied');
    btn.disabled = true;

    setTimeout(() => {
        btn.innerHTML = originalHTML;
        btn.classList.remove('copied');
        btn.disabled = false;
    }, 1500);
}

/* ========== Toast ========== */
function showToast(message, type = 'success') {
    // Remove existing toasts
    document.querySelectorAll('.app-toast-wrapper').forEach(t => t.remove());

    const colorMap = {
        success: 'var(--success-color, #5a8a3c)',
        info: 'var(--accent-primary, #b8942e)',
        error: 'var(--danger-color, #b5453a)',
    };
    const iconMap = {
        success: 'bi-check-circle-fill',
        info: 'bi-info-circle-fill',
        error: 'bi-x-circle-fill',
    };

    const wrapper = document.createElement('div');
    wrapper.className = 'app-toast-wrapper position-fixed bottom-0 end-0 p-3';
    wrapper.style.zIndex = '9999';
    wrapper.innerHTML = `
        <div style="
            background: var(--bg-secondary);
            border: 1px solid var(--border-color);
            border-left: 3px solid ${colorMap[type]};
            border-radius: 10px;
            padding: 0.65rem 1rem;
            box-shadow: var(--shadow-lg);
            display: flex;
            align-items: center;
            gap: 0.5rem;
            font-size: 0.88rem;
            opacity: 0;
            transform: translateY(10px);
            transition: all 0.3s ease;
        ">
            <i class="bi ${iconMap[type]}" style="color:${colorMap[type]};font-size:1.1rem"></i>
            <span>${message}</span>
        </div>
    `;
    document.body.appendChild(wrapper);

    // Animate in
    requestAnimationFrame(() => {
        const inner = wrapper.querySelector('div');
        inner.style.opacity = '1';
        inner.style.transform = 'translateY(0)';
    });

    setTimeout(() => {
        const inner = wrapper.querySelector('div');
        inner.style.opacity = '0';
        inner.style.transform = 'translateY(10px)';
        setTimeout(() => wrapper.remove(), 300);
    }, 2200);
}

/* ========== Button Microinteractions ========== */
function initButtonEffects() {
    // Add ripple effect to all glow-btn
    document.querySelectorAll('.glow-btn').forEach(btn => {
        btn.addEventListener('click', function (e) {
            const ripple = document.createElement('span');
            const rect = this.getBoundingClientRect();
            const size = Math.max(rect.width, rect.height);
            ripple.style.cssText = `
                position: absolute;
                width: ${size}px;
                height: ${size}px;
                left: ${e.clientX - rect.left - size / 2}px;
                top: ${e.clientY - rect.top - size / 2}px;
                background: rgba(255,255,255,0.2);
                border-radius: 50%;
                transform: scale(0);
                pointer-events: none;
                animation: rippleEffect 0.5s ease-out forwards;
            `;
            this.style.position = 'relative';
            this.style.overflow = 'hidden';
            this.appendChild(ripple);
            setTimeout(() => ripple.remove(), 500);
        });
    });

    // Add ripple keyframes if not present
    if (!document.querySelector('#ripple-style')) {
        const style = document.createElement('style');
        style.id = 'ripple-style';
        style.textContent = `
            @keyframes rippleEffect {
                to {
                    transform: scale(2.5);
                    opacity: 0;
                }
            }
        `;
        document.head.appendChild(style);
    }
}

/* ========== Scroll Animations ========== */
function initAnimations() {
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.style.animationPlayState = 'running';
            }
        });
    }, { threshold: 0.1 });

    document.querySelectorAll('.fade-in').forEach(el => {
        observer.observe(el);
    });
}
