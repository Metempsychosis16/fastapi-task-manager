import {useState} from "react"


export default function Login(){

	const [email,setEmail]=useState("")
	const [password,setPassword]=useState(")

	return (
		<div>
		<h1>Login</h1>
		
		<input 

		placeholder="Email"
		value={email}
		onChange={(e)=> setEmail(e.target.value)}
		
		/>

		<input

		type="passowrd"
		placeholder="Password"
		value={password}
		onChange={(e)=> setPassword(e.target.value)}

		/>

		

		<button>
		Login
		</button>
		</div>
	)
}

