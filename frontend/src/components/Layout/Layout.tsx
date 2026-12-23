import { Outlet } from "react-router";

import Header from "../Header/Header";
import UserName from "../UserName/UserName";

function Layout() {

    return (
        <>
            <Header />
            <UserName />
            <Outlet />
        </>
    )
}

export default Layout;