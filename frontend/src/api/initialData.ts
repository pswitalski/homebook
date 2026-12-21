import type { InitialData } from "./types";

const dataElement = document.getElementById('initial-data');

const initialData: InitialData = JSON.parse(dataElement?.textContent || "{}");

export default initialData;