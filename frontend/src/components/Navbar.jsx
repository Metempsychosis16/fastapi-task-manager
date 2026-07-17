import { removeToken } from "../utils/token"

export default function Navbar() {

    function logout() {

        removeToken()

        window.location.href = "/"

    }

    return (

        <nav>

            <button>Dashboard</button>

            <button>Tasks</button>

            <button onClick={logout}>
                Logout
            </button>

        </nav>

    )

}
