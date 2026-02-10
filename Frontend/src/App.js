import { useEffect, useState } from "react";
import AddExpense from "./components/AddExpense";
import ExpenseList from "./components/ExpenseList";

function App() {
  const [expenses, setExpenses] = useState([]);

  const loadExpenses = () => {
    fetch("http://127.0.0.1:5000/expenses?userID=1")
      .then(res => res.json())
      .then(data => setExpenses(data));
  };

  useEffect(() => {
    loadExpenses();
  }, []);

  return (
    <div>
      <h1>Expense Tracker</h1>
      <AddExpense refreshExpenses={loadExpenses} />
      <ExpenseList expenses={expenses} />
    </div>
  );
}

export default App;
