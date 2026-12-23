import { NavLink } from 'react-router';

import styles from './Nav.module.css';
import { NAV_ITEMS } from '../../utils/consts';

function Nav() {
    return(
        <nav className={styles.nav}>
            {NAV_ITEMS.map(({ path, label, Icon }) => (
            <NavLink
                key={path}
                to={path}
                className={({ isActive }) => `${styles.link} ${isActive ? styles.active : ""}`}
            >
                <Icon />
                <span>{label}</span>
            </NavLink>
            ))}
        </nav>
    )
}

export default Nav;