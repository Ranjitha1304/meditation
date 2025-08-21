/* ---------- Testimonials Logic ---------- */
const testimonials = document.querySelectorAll(".testimonial");
const testiDots = document.querySelectorAll(".testi-indicators .dot");
const avatars = document.querySelectorAll(".testimonial-avatar img");
let testiIndex = 0;
let testiInterval;

function showTestimonial(index) {
    testimonials.forEach((t, i) => {
        t.classList.toggle("active", i === index);
        testiDots[i].classList.toggle("active", i === index);
    });

    // sync avatar image also
    avatars.forEach((a, i) => {
        a.classList.toggle("active", i === index);
    });

    testiIndex = index;
}

document.querySelector(".testi-prev").addEventListener("click", () => {
    testiIndex = (testiIndex - 1 + testimonials.length) % testimonials.length;
    showTestimonial(testiIndex);
    resetTestiAuto();
});

document.querySelector(".testi-next").addEventListener("click", () => {
    testiIndex = (testiIndex + 1) % testimonials.length;
    showTestimonial(testiIndex);
    resetTestiAuto();
});

testiDots.forEach((dot, i) => {
    dot.addEventListener("click", () => {
        testiIndex = i;
        showTestimonial(testiIndex);
        resetTestiAuto();
    });
});

// Auto slide every 5 seconds
function startTestiAuto() {
    testiInterval = setInterval(() => {
        testiIndex = (testiIndex + 1) % testimonials.length;
        showTestimonial(testiIndex);
    }, 5000);
}

function resetTestiAuto() {
    clearInterval(testiInterval);
    startTestiAuto();
}

// init testimonials
showTestimonial(0);
startTestiAuto();


/* ---------- Team Slider Logic ---------- */
const teamSlider = document.querySelector(".team-slider");
const teamDots = document.querySelectorAll(".team-indicators .dot");
let teamIndex = 0;

function showTeamSlide(index) {
    const cardWidth = teamSlider.querySelector(".team-card").offsetWidth + 20;
    teamSlider.style.transform = `translateX(${-index * cardWidth * 4}px)`;
    teamDots.forEach((d, i) => d.classList.toggle("active", i === index));
}

document.querySelector(".team-prev").addEventListener("click", () => {
    teamIndex = Math.max(0, teamIndex - 1);
    showTeamSlide(teamIndex);
});

document.querySelector(".team-next").addEventListener("click", () => {
    teamIndex = Math.min(teamDots.length - 1, teamIndex + 1);
    showTeamSlide(teamIndex);
});

teamDots.forEach((dot, i) => {
    dot.addEventListener("click", () => {
        teamIndex = i;
        showTeamSlide(teamIndex);
    });
});
