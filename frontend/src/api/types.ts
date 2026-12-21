type Currency = "PLN" | "EUR" | "USD";

type Role = "owner" | "member";

interface UserInfo {
  id: number;
  first_name: string;
  email: string;
  role: Role;
}

interface HouseholdInfo {
  id: number;
  name: string;
  currency: Currency;
  invite_code: string;
}

interface CategoryOption {
  value: string;
  label: string;
}

export interface InitialData {
  user: UserInfo;
  household: HouseholdInfo;
  members: UserInfo[];
  categories: CategoryOption[];
}