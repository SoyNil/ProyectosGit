import { app } from './firebase.js';

document.addEventListener('DOMContentLoaded', () => {
    // Simulación de cambio de idioma
    const languageSelect = document.getElementById('languageSelect');
    languageSelect.addEventListener('change', (e) => {
        alert(`Idioma seleccionado: ${e.target.value}`);
        // Aquí iría la lógica para cambiar el idioma
    });

    // Simulación de envío de formulario de contacto
    const contactForm = document.getElementById('contactForm');
    if (contactForm) {
        contactForm.addEventListener('submit', (e) => {
            e.preventDefault();
            alert('Formulario enviado. ¡Gracias por contactarnos!');
            contactForm.reset();
        });
    }

    // Simulación de login
    const loginForm = document.getElementById('loginForm');
    if (loginForm) {
        loginForm.addEventListener('submit', (e) => {
            e.preventDefault();
            alert('Inicio de sesión exitoso (simulación).');
            loginForm.reset();
        });
    }
});

console.log("Firebase inicializado:", app.name);