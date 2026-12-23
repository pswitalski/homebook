import { Outlet } from "react-router";

import Header from "../Header/Header";
import UserName from "../UserName/UserName";
import Nav from "../Nav/Nav";

function Layout() {

    return (
        <>
            <Header />
            <UserName />
            <Nav />

            <main>
                <Outlet />
            </main>
        </>
    )
}

export default Layout;