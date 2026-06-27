import React, { useEffect, useState, useCallback } from "react";
import Slide from "./Slide";
import Arrows from "./Arrow";
import Dots from "./Dots";
import "./Quotes.css";

export default function Quotes() {
  const quotes = [
    "Nothing is impossible. The word itself says I'm possible !",
    "The bad news is time flies. The good news is you're the pilot.",
    "Spread love everywhere you go.",
    "It is during our darkest moments that we must focus to see the light.",
    "Try to be a rainbow in someone's cloud.",
    "Nobody built like you, you design yourself.",
    "Out of the mountain of despair, a stone of hope.",
    "You are never too old to set another goal or to dream a new dream.",
    "Embrace the glorious mess that you are.",
    "Never bend your head. Always hold it high. Look the world straight in the eye."
  ];

  const [quoteData] = useState(quotes);
  const [current, setCurrent] = useState(0);
  const [quote, setQuote] = useState(quoteData[0]);
  const [manualNavigationInProgress, setManualNavigationInProgress] = useState(false);

  const prevQuote = useCallback(() => {
    setCurrent((prevCurrent) =>
      prevCurrent === 0 ? quoteData.length - 1 : prevCurrent - 1
    );
    setManualNavigationInProgress(true);
  }, [quoteData]);

  const nextQuote = useCallback(() => {
    setCurrent((prevCurrent) =>
      prevCurrent === quoteData.length - 1 ? 0 : prevCurrent + 1
    );
    setManualNavigationInProgress(true);
  }, [quoteData]);

  useEffect(() => { // For updating the quotes by the automatically navigates .
    let intervalId;

    if (!(manualNavigationInProgress)) {
      intervalId = setInterval(() => {
        nextQuote();
      }, 4400); // Here is the interval time is 4.4 seconds, which is used between from one quote to another quotes when it sliding .
    }

    return () => {
      clearInterval(intervalId);
    };
  }, [nextQuote, manualNavigationInProgress]);

  useEffect(() => { // For updating the quotes by the manually navigates buttons ("<" , ">") .
    setQuote(quoteData[current]); // Update quote immediately after manual navigation is done.
    setManualNavigationInProgress(false);
  }, [current, quoteData]);

  const dotPicksQuote = (e) => {
    setManualNavigationInProgress(true);
    setCurrent(Number(e.target.id));
  };

  return (
    <div className="Quotes-container">
      <div className="slideshow-container">
        <Slide quote={quote} />
        <Arrows nextQuote={nextQuote} prevQuote={prevQuote} />
      </div>
      <Dots dotQty={quoteData} current={current} dotPicksQuote={dotPicksQuote} />
    </div>
  );
}
