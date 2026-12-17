import { useParams } from "react-router-dom";
import { getSession } from "../lib/sessions";
export const useSession = () => getSession(useParams().id ?? "");
