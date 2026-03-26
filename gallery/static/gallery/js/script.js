// Custom Cursor Logic
const cursor = document.querySelector('.cursor');
const follower = document.querySelector('.cursor-follower');

document.addEventListener('mousemove', (e) => {
    // Smooth movement for cursor
    cursor.style.transform = `translate3d(${e.clientX - 10}px, ${e.clientY - 10}px, 0)`;
    
    // Slight delay for follower for "lag" effect
    setTimeout(() => {
        follower.style.transform = `translate3d(${e.clientX - 4}px, ${e.clientY - 4}px, 0)`;
    }, 50);
});

// Cursor Interaction on Hover
const interactiveElements = document.querySelectorAll('a, .gallery-item');
interactiveElements.forEach(el => {
    el.addEventListener('mouseenter', () => {
        cursor.style.transform += ' scale(2.5)';
        cursor.style.backgroundColor = 'rgba(255,255,255,0.1)';
        follower.style.opacity = '0';
    });
    el.addEventListener('mouseleave', () => {
        cursor.style.transform = cursor.style.transform.replace(' scale(2.5)', '');
        cursor.style.backgroundColor = 'transparent';
        follower.style.opacity = '1';
    });
});

// Intersection Observer for Scroll Reveal
const observerOptions = {
    threshold: 0.1,
    rootMargin: '0px 0px -50px 0px'
};

const revealObserver = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.style.opacity = '1';
            entry.target.style.transform = 'translateY(0)';
            revealObserver.unobserve(entry.target);
        }
    });
}, observerOptions);

document.querySelectorAll('.gallery-item').forEach((item, index) => {
    item.style.opacity = '0';
    item.style.transform = 'translateY(40px)';
    item.style.transition = `all 0.8s cubic-bezier(0.23, 1, 0.32, 1) ${index * 0.1}s`;
    revealObserver.observe(item);
});

// Parallax effect on scroll for hero
window.addEventListener('scroll', () => {
    const scrolled = window.pageYOffset;
    const heroH1 = document.querySelector('.hero h1');
    const heroP = document.querySelector('.hero p');
    
    if (heroH1) {
        heroH1.style.transform = `translateY(${scrolled * 0.3}px)`;
        heroH1.style.opacity = 1 - (scrolled / 500);
    }
});

console.log('Aetheria System Initialized.');
