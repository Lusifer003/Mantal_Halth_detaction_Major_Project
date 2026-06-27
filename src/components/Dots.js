import React from "react";

export default function Dots({ dotQty, current, dotPicksQuote }) {
  return (
    <div className="dot-container">
      {dotQty.map((dot, index) => (
        <span
          key={index}
          id={index}
          className={current === index ? "dot active" : "dot"}
          onClick={dotPicksQuote}
        ></span>
      ))}
    </div>
  );
}

