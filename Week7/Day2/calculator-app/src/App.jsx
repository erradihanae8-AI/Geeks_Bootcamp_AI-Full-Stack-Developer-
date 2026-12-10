
import React, { useState } from "react";
import "./App.css";

function App() {
  const [num1, setNum1] = useState("2");
  const [num2, setNum2] = useState("0");
  const [operation, setOperation] = useState("add");
  const [result, setResult] = useState(2);

  const calculate = () => {
    const n1 = parseFloat(num1);
    const n2 = parseFloat(num2);

    // Check empty or invalid inputs
    if (num1.trim() === "" || num2.trim() === "" ||
        isNaN(n1) || isNaN(n2)) {
      setResult("Enter numbers");
      return;
    }

    let res;

    switch (operation) {
      case "add":
        res = n1 + n2;
        break;

      case "subtract":
        res = n1 - n2;
        break;

      case "multiply":
        res = n1 * n2;
        break;

      case "divide":
        if (n2 === 0) {
          setResult("Can't divide by 0");
          return;
        }
        res = n1 / n2;
        break;

      default:
        res = 0;
    }

    setResult(Number(res.toFixed(10)));
  };

  return (
    <div className="container">
      <div className="calculator-box">

        <h2>Simple Calculator</h2>

        <div className="inputs">
          <input
            type="number"
            value={num1}
            onChange={(e) => setNum1(e.target.value)}
            placeholder="Number 1"
          />

          <input
            type="number"
            value={num2}
            onChange={(e) => setNum2(e.target.value)}
            placeholder="Number 2"
          />
        </div>

        <select
          value={operation}
          onChange={(e) => setOperation(e.target.value)}
          className="select-op"
        >
          <option value="add">Addition (+)</option>
          <option value="subtract">Subtraction (-)</option>
          <option value="multiply">Multiplication (×)</option>
          <option value="divide">Division (÷)</option>
        </select>

        <button onClick={calculate}>
          Calculate
        </button>

        <h1 className="result">{result}</h1>

      </div>
    </div>
  );
}

export default App;
