import CardChecklistSvg from "../../../static/icons/card-checklist.svg?react";
import ReciptSvg from "../../../static/icons/receipt.svg?react";
import HouseSvg from "../../../static/icons/house.svg?react";
import CalculatorSvg from "../../../static/icons/calculator.svg?react";

export const NAV_ITEMS = [
  {
    path: "/app/list",
    title: "Shopping List",
    label: "List",
    Icon: CardChecklistSvg,
  },
  {
    path: "/app/expenses",
    title: "Expenses",
    label: "Expenses",
    Icon: ReciptSvg,
  },
  {
    path: "/app/settle",
    title: "Settle up",
    label: "Settle up",
    Icon: CalculatorSvg,
  },
  {
    path: "/app/household",
    title: "Household",
    label: "Household",
    Icon: HouseSvg,
  },
] as const;
