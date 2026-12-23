import { useLocation } from 'react-router';

import styles from './Header.module.css';
import LogoSvg from '../../../../static/icons/cash-coin.svg?react';
import initialData from '../../api/initialData';
import UserName from '../UserName/UserName';

const PAGE_TITLES: Record<string, string> = {
  "/app/list": "Shopping List",
  "/app/expenses": "Expenses",
  "/app/settle": "Settle up",
  "/app/household": "Household",
};

function Header() {
    const location = useLocation();
    const activeTitle = PAGE_TITLES[location.pathname] ?? "Homebook";

    return(
        <header className={styles.header}>
                <div className={`icon-container icon-container-primary ${styles.iconContainer}`}>
                    <LogoSvg />
                </div>

                <div>
                    <span className={styles.title}>{activeTitle}</span>
                    <p className={styles.subtitle}>{initialData.household.name}</p>
                </div>

                <UserName />
        </header>
    )
}

export default Header;