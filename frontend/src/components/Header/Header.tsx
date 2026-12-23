import { useLocation } from 'react-router';

import styles from './Header.module.css';
import LogoSvg from '../../../../static/icons/cash-coin.svg?react';
import initialData from '../../api/initialData';
import { NAV_ITEMS } from '../../utils/consts';

function Header() {
    const location = useLocation();
    const activeTitle = NAV_ITEMS.find((item) => item.path === location.pathname)?.title ?? "Homebook";


    return(
        <header className={styles.header}>
                <div className={`icon-container icon-container-primary ${styles.iconContainer}`}>
                    <LogoSvg />
                </div>

                <div>
                    <span className={styles.title}>{activeTitle}</span>
                    <p className={styles.subtitle}>{initialData.household.name}</p>
                </div>
        </header>
    )
}

export default Header;