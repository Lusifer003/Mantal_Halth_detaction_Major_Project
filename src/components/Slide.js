import React from "react";
import "./Quotes.css"

export default function Slide({ quote }) {
	return (
		<div className="mySlides">
			<q>{quote}</q>
		</div>
	);
}
