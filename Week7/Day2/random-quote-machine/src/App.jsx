
import { useState, useEffect } from "react";
import quotes from "./data/quotes";
import "./App.css";

const colors = [
  "#14495e",
  "#3f3f5e",
  "#8e3b3b",
  "#2e6b4a",
  "#7a4a8e",
  "#b06a1a",
  "#1a6a8e",
  "#6b2e4a",
  "#274156",
  "#4a5a2e"
];

function App() {
  const [currentQuote, setCurrentQuote] = useState(null);
  const [currentColor, setCurrentColor] = useState(colors[0]);

  
  const getRandomIndex = (max, previousIndex) => {
    let randomIndex;

    do {
      randomIndex = Math.floor(Math.random() * max);
    } while (randomIndex === previousIndex);

    return randomIndex;
  };

  // Generate a new quote and color
  const newQuote = () => {
    const previousIndex = quotes.findIndex(
      (item) => item === currentQuote
    );

    const quoteIndex = getRandomIndex(
      quotes.length,
      previousIndex
    );

    const colorIndex = getRandomIndex(
      colors.length,
      colors.indexOf(currentColor)
    );

    setCurrentQuote(quotes[quoteIndex]);
    setCurrentColor(colors[colorIndex]);
  };

  // Display a random quote when the application loads
  useEffect(() => {
    newQuote();
  }, []);

  return (
    <div
      className="app"
      style={{ backgroundColor: currentColor }}
    >
      <div id="quote-box">

        <h1
          id="text"
          style={{ color: currentColor }}
        >
          {currentQuote
            ? `"${currentQuote.quote}"`
            : "Loading quote..."}
        </h1>

        <p
          id="author"
          style={{ color: currentColor }}
        >
          {currentQuote?.author
            ? `- ${currentQuote.author} -`
            : "- Unknown -"}
        </p>

        <div className="btn-container">
          <button
            id="new-quote"
            onClick={newQuote}
            style={{ backgroundColor: currentColor }}
          >
            New quote
          </button>
        </div>

      </div>
    </div>
  );
}

export default App;