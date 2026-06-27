import React from "react";
import "./home.css"

export default function Credits() {
	return (
		<div className="credits-container">
			<div className="credit-inner-container">
				<ol>
					<li style={{listStyleType: "none"}}>
						<a href="https://www.flaticon.com/" title="Flaticon - The largest database of free icons">
							<img src="https://media.flaticon.com/dist/min/img/logos/flaticon-color-negative.svg" title="Flaticon - The largest database of free icons" width="194" height="30" alt="Flaticon logo" />
						</a>
					</li>
					<li style={{listStyleType: "none"}}>
						<a href="https://iconscout.com/" title="Discover millions of creative assets of icons" >
							<img src="https://cdna.iconscout.com/img/iconscout-logo.color.e58b57b.svg" title="Discover millions of creative assets of icons" width="196" height="56" alt="IconScout logo" />
						</a>
					</li>
					<li style={{listStyleType: "none"}}>
						<a href="https://icons8.com/" title="The ultimate design kit for creatives and developers" >
							<img src="https://www.worldlogohub.com/wp-content/uploads/2020/06/Icons8_Logo_full.png" title="The ultimate design kit for creatives and developers" width="152" height="45" alt="icons8-logo" />
						</a>
					</li>
					<li style={{listStyleType: "none"}}>
						<a href="https://www.vecteezy.com/" title="Download Free Vectors, Stock Photos, Stock Videos, and More" >
							<img src="https://th.bing.com/th/id/OIP.SFLYGmo7hzMwDGDldM7spwAAAA?rs=1&pid=ImgDetMain" title="Download Free Vectors, Stock Photos, Stock Videos, and More" width="158" height="48" alt="icons8-logo" />
						</a>
					</li>
					<li style={{listStyleType: "none"}}>
						<a href="https://thenounproject.com/" title="The Worlds Most Diverse and Extensive Icon Collection" >
							<img src="https://www.vectorlogo.zone/logos/thenounproject/thenounproject-ar21.png" title="The Worlds Most Diverse and Extensive Icon Collection" width="156" height="51.5" alt="thenounproject-logo" />
						</a>
					</li>
				</ol>
			</div>
		</div>
	);
}
