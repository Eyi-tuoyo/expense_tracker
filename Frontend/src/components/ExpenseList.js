import { useEffect, useState } from "react";

function ExpenseList({ expenses }) {
  return (
    <div>
      <h2>Expenses</h2>

      {expenses.map(exp => (
        <div key={exp.id}>
          £{exp.amount} — {exp.note}
        </div>
      ))}
    </div>
  );
}

export default ExpenseList;


