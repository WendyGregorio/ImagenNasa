const canvas = document.getElementById('stars');
const ctx = canvas.getContext('2d');

let width, height, stars = [];

// Redimensionar canvas
function resize() {
    width = window.innerWidth;
    height = window.innerHeight;
    canvas.width = width;
    canvas.height = height;
}

// Clase Estrella
class Star {
    constructor() {
        this.reset();
    }

    reset() {
        this.x = Math.random() * width;
        this.y = Math.random() * height;
        this.size = Math.random() * 2;
        this.speed = Math.random() * 0.05;
        this.opacity = Math.random();
        this.factor = 1;
    }

    update() {
        // Efecto de parpadeo
        this.opacity += 0.01 * this.factor;
        if (this.opacity > 1 || this.opacity < 0) {
            this.factor *= -1;
        }
    }

    draw() {
        ctx.fillStyle = `rgba(255, 255, 255, ${this.opacity})`;
        ctx.beginPath();
        ctx.arc(this.x, this.y, this.size, 0, Math.PI * 2);
        ctx.fill();
    }
}

// Inicializar estrellas
function init() {
    resize();
    for (let i = 0; i < 200; i++) {
        stars.push(new Star());
    }
}

// Animación
function animate() {
    ctx.clearRect(0, 0, width, height);
    stars.forEach(star => {
        star.update();
        star.draw();
    });
    requestAnimationFrame(animate);
}

window.addEventListener('resize', resize);
init();
animate();
