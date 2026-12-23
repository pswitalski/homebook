import { Route, Routes, Navigate } from "react-router";
import HouseholdPage from "./pages/HouseholdPage";
import ShoppingListPage from "./pages/ShoppingListPage";
import ExpensesPage from "./pages/ExpensesPage";
import SettleUpPage from "./pages/SettleUpPage";
import Layout from "./components/Layout/Layout";

function App() {
  return (
    <>
    	<Routes>
			<Route path="app" element={<Layout />}>
				<Route index element={<Navigate to="list" replace />} />
				<Route path="list" element={<ShoppingListPage />} />
				<Route path="household" element={<HouseholdPage />} />
				<Route path="expenses" element={<ExpensesPage />} />
				<Route path="settle" element={<SettleUpPage />} />
				<Route path="*" element={<Navigate to="/app/list" replace />} />
			</Route>
		</Routes>
    </>
  )
}

export default App
