import React from "react";
import { useNavigate } from "react-router";
import Quotes from "./Quotes";
import "./home.css";

export default function Home() {
	let navigate = useNavigate();
	function surveypage() {
		navigate("/survey/");
	}
	return (
		<div>
			<Quotes />
			<div className="main">
				<br />
				<h3>
					Factors influencing your work life can have effects on your mental
					health. Find out if current conditions in your organizations can have
					a effect on your mental health by taking this survey.
				</h3>
				<br /> <br />
				<button className="buttons" onClick={surveypage}>Take Quick Survey</button>
				<br /> <br />
				<footer className="footers">
					<p>Made with ❤️ By Siddhartha, Rajdeep, Anik & Amit.</p>
					<a className="credit-link" href="/credits">Credits</a>
				</footer>
			</div>
		</div>
	);
}

