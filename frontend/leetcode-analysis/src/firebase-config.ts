// Import the functions you need from the SDKs you need
import { initializeApp } from "firebase/app";
import { getAuth } from "firebase/auth";
// TODO: Add SDKs for Firebase products that you want to use
// https://firebase.google.com/docs/web/setup#available-libraries

// Your web app's Firebase configuration
// For Firebase JS SDK v7.20.0 and later, measurementId is optional
const firebaseConfig = {
  apiKey: "AIzaSyBmyuO_KQmeMaOEYiZ6KShzTX2HRhgj2ls",
  authDomain: "leetcode-analyzer-f2700.firebaseapp.com",
  projectId: "leetcode-analyzer-f2700",
  storageBucket: "leetcode-analyzer-f2700.firebasestorage.app",
  messagingSenderId: "504187736270",
  appId: "1:504187736270:web:f5ea530830839ea304409f",
  measurementId: "G-X6XLJGFKWS"
};

// Initialize Firebase
const app = initializeApp(firebaseConfig);
export const auth = getAuth(app);