import { BrowserRouter as Router, Routes, Route } from "react-router-dom";
import "./App.css";
import Home from "./components/home";
import Survey from "./components/survey";
import Help from "./components/Selfhelp";
import Navbar from "./components/Navbar";
import Credits from "./components/Credits";

export default function App() {
	return (
		<div className="App">
			<Navbar />
			<Router>
				<Routes>
					<Route path="/" element={<Home />} />
					<Route path="/survey" element={<Survey />} />
					<Route path="/help" element={<Help />} />
					<Route path="/credits" element={<Credits />} />
				</Routes>
			</Router>
		</div>
	);
}
