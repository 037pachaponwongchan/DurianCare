
    import { initializeApp } from "https://www.gstatic.com/firebasejs/9.17.1/firebase-app.js";
    import { getAnalytics } from "https://www.gstatic.com/firebasejs/9.17.1/firebase-analytics.js";

    const firebaseConfig = {
    apiKey: "AIzaSyBp9OHvCH159pUM-NU2MUmw9_98TrwRoWo",
    authDomain: "mywebapp-ad795.firebaseapp.com",
    projectId: "mywebapp-ad795",
    storageBucket: "mywebapp-ad795.appspot.com",
    messagingSenderId: "140726167508",
    appId: "1:140726167508:web:9958297a27d92171c11841",
    measurementId: "G-KCNM5ZP3YY"
    };
    const app = initializeApp(firebaseConfig);
    const analytics = getAnalytics(app);

    import { getAuth, onAuthStateChanged } from "firebase/auth";

    const auth = getAuth();

    onAuthStateChanged(auth, (user) => {
        if (user) {
            document.getElementById("status").innerText = `Logged in as: ${user.email}`;
        } else {
            document.getElementById("status").innerText = "Not logged in.";
        }
    });
