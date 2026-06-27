import React from "react";

export default function Arrows({ nextQuote, prevQuote }) {
  return (
    <div className="arrows-container">
      {/* eslint-disable-next-line jsx-a11y/anchor-is-valid */}
      <a onClick={prevQuote} className="prev" id="prev" role="button">
        &#10094;
      </a>

      {/* eslint-disable-next-line jsx-a11y/anchor-is-valid */}
      <a onClick={nextQuote} className="next" id="next" role="button">
        &#10095;
      </a>
    </div>
  )
}

