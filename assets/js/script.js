document.addEventListener('DOMContentLoaded', () => {
    // Navbar Scroll Effect
    const navbar = document.querySelector('.navbar');
    window.addEventListener('scroll', () => {
        if (window.scrollY > 50) {
            navbar.classList.add('shadow-lg');
            navbar.style.padding = '0.5rem 0';
        } else {
            navbar.classList.remove('shadow-lg');
            navbar.style.padding = '1rem 0';
        }
    });

    // Scroll Progress Bar
    const scrollProgress = document.getElementById('scroll-progress');
    window.addEventListener('scroll', () => {
        const totalScroll = document.documentElement.scrollTop;
        const windowHeight = document.documentElement.scrollHeight - document.documentElement.clientHeight;
        const scroll = `${totalScroll / windowHeight * 100}%`;
        if (scrollProgress) {
            scrollProgress.style.width = scroll;
        }
    });

    // Enhanced Scroll Reveal Animations
    const sr = ScrollReveal({
        origin: 'bottom',
        distance: '60px',
        duration: 1000,
        delay: 100,
        easing: 'cubic-bezier(0.16, 1, 0.3, 1)', // Smooth iOS-like easing
        reset: false
    });

    sr.reveal('.animate-fade-in', { interval: 80, scale: 0.95 });
    sr.reveal('.iiyc-card', { interval: 100, origin: 'bottom', scale: 0.95 });
    sr.reveal('.stat-card', { interval: 100, scale: 0.9 });
    sr.reveal('.section-padding h2', { origin: 'left', distance: '40px' });
    sr.reveal('.header-underline', { origin: 'left', distance: '40px', delay: 300 });
    sr.reveal('.section-padding p.lead', { origin: 'right', distance: '40px', delay: 200 });
    sr.reveal('img.float-anim', { origin: 'right', distance: '60px', delay: 300 });

    // Vanilla JS Vanilla Tilt Effect for Cards
    const cards = document.querySelectorAll('.iiyc-card, .topic-poster-card');
    cards.forEach(card => {
        card.addEventListener('mousemove', function(e) {
            const rect = this.getBoundingClientRect();
            const x = e.clientX - rect.left;
            const y = e.clientY - rect.top;
            const xOffset = -(rect.width / 2 - x) / 50; 
            const yOffset = (rect.height / 2 - y) / 50;
            this.style.transform = `perspective(1000px) rotateX(${yOffset}deg) rotateY(${xOffset}deg) scale3d(1.01, 1.01, 1.01)`;
        });
        card.addEventListener('mouseleave', function() {
            this.style.transform = 'perspective(1000px) rotateX(0deg) rotateY(0deg) scale3d(1, 1, 1)';
        });
    });

    // Smooth Scrolling
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            const targetId = this.getAttribute('href');
            if (targetId === '#') return;
            
            const target = document.querySelector(targetId);
            if (target) {
                const headerOffset = 80;
                const elementPosition = target.getBoundingClientRect().top;
                const offsetPosition = elementPosition + window.pageYOffset - headerOffset;

                window.scrollTo({
                    top: offsetPosition,
                    behavior: 'smooth'
                });
            }
        });
    });

    // Contact form submission without redirect
    const contactForm = document.getElementById('contactForm');
    const contactToast = document.getElementById('contactToast');

    const showContactToast = (message, isError = false) => {
        if (!contactToast) return;
        contactToast.textContent = message;
        contactToast.classList.toggle('error', isError);
        contactToast.classList.add('show');
        setTimeout(() => contactToast.classList.remove('show'), 4000);
    };

    if (contactForm) {
        contactForm.addEventListener('submit', async (event) => {
            event.preventDefault();
            const formData = new FormData(contactForm);

            try {
                const response = await fetch(contactForm.action, {
                    method: 'POST',
                    body: formData,
                    headers: { 'Accept': 'application/json' }
                });

                if (response.ok) {
                    showContactToast('Thank you! Your message has been sent.');
                    contactForm.reset();
                } else {
                    throw new Error('Failed to send message');
                }
            } catch (error) {
                showContactToast('Something went wrong. Please try again.', true);
            }
        });
    }
});
