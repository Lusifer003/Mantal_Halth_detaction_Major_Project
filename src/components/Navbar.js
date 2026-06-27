import * as React from "react";
import logo from "../mental-health.png";
import "./Navbar.css";

export default function Navbar() {
  return (
    <nav className="navbar-container-box">
      <a href="/">
        <img src={logo} className="logoClass" alt="Mental-Health" />
      </a>
      <h2 className="nav-center">Professional Mental Health Analysis & Prediction Using Machine Learning</h2>
      <div className="navlinks">
        <a className="nav-link" href="/help">
          Self-help Advice
        </a>
        <a className="nav-link" href="/survey">
          Take Survey
        </a>
      </div>
    </nav>
  );
}
