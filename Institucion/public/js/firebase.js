// src/firebase.js
import { initializeApp } from "firebase/app";
import { getAnalytics } from "firebase/analytics";

const firebaseConfig = {
  apiKey: "AIzaSyC9D1eIIljOGyOFOSNmp7uOZ7C_ZvMlXwI",
  authDomain: "colegio-prototipo.firebaseapp.com",
  projectId: "colegio-prototipo",
  storageBucket: "colegio-prototipo.firebasestorage.app",
  messagingSenderId: "215661866473",
  appId: "1:215661866473:web:da7837419e560c65b16f78",
  measurementId: "G-3JD2QMQ5GG"
};

// Inicializar Firebase
const app = initializeApp(firebaseConfig);
const analytics = getAnalytics(app);

export { app, analytics };
