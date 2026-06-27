import "./Selfhelp.css";
import { useNavigate } from "react-router";
import dep1 from "./self-help.png";

export default function Selfhelp() {
	let navigate = useNavigate();

	function goback() {
		navigate("/");
	}

	return (
		<div className="container">
			<h1 className="title">SELF-HELP TIPS AND ADVICES TO TACKLE DEPRESSION</h1>
			<img className="self-help-image" src={dep1} alt="dep1" />
			<ul className="tips-list" type="none">
				<li className="litem">Share your problems with family or close friends</li>
				<li className="litem">Start practicing meditation and yoga</li>
				<li className="litem">Eat to your heart's content</li>
				<li className="litem">Explore new hobbies</li>
				<li className="litem">Go for walks regularly as it is relaxing</li>
				<li className="litem">Start loving yourself </li>
				<li className="litem">Do not try to overthink matters and DO NOT DOUBT YOURSELF</li>
				<li className="litem">Buy or Adopt a pet as they can show you the love you may be searching for</li>
				<li className="litem">Look at old photos from trips or happy memories</li>
			</ul>
			<button className="btn" onClick={goback}>
				BACK
			</button>
			<div class="Doc-info">
			<h2 className="title2">mental health videos</h2><br/>
				<img className="img1" src="https://allinforhealth.info/wp-content/uploads/2018/05/mental-health-illustration_634548677.jpg" ></img>
				<button className="btn1" ><a href="#">CLICK</a></button>
				<img className="img2" src="https://i.ytimg.com/vi/AOHT-YiOeQA/maxresdefault.jpg" alt=""></img>
				<button className="btn2" ><a href="https://www.youtube.com/watch?v=AOHT-YiOeQA&ab_channel=TherapyinaNutshell">CLICK</a></button>
				<img className="img3" src="https://domf5oio6qrcr.cloudfront.net/medialibrary/14528/3f85b1b1-9dc7-4a90-855c-dc204646e889.jpg" alt=""></img>
				<button className="btn3" ><a href="#">CLICK</a></button>
				<img className="img4" src="https://images.thequint.com/thequint%2F2023-01%2F3b080752-7789-458b-a101-756f2a8ca860%2Fhero_image__1_.jpg?auto=format%2Ccompress&fmt=webp&width=440&w=1200" alt=""></img>
				<button className="btn4" ><a href="#">CLICK</a></button>

			</div>
		</div>
		
	);
}

