import styles from './UserName.module.css';
import initialData from '../../api/initialData';
import LogoutSvg from '../../../../static/icons/box-arrow-right.svg?react';
import { getCookie } from '../../utils/helpers';

function UserName() {
    const cookie = getCookie('csrftoken');

    return (
        <div className={styles.container}>
            <div className={styles.nameContainer}>
                <span className={styles.username}>{initialData.user.first_name}</span>
                <span className={styles.role}>{initialData.user.role}</span>
            </div>

            <form method='POST' action="/logout/">
                <input type='hidden' name="csrfmiddlewaretoken" value={cookie}/>
                <button type="submit" className={styles.logout} title='Log out'>
                    <LogoutSvg />
                </button>
            </form>
        </div>
    )
}

export default UserName;