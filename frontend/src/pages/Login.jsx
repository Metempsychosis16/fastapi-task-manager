import {useState} from "react";
import {login} from "../services/api";
import {saveToken} from "../utils/token";
import { Link } from "react-router-dom";


export default function Login(){

	const [email,setEmail]=useState("");
	const [password,setPassword]=useState("");

	async function handleLogin(){
	
	
	const data= await login(
	
	email,password
	);
	console.log(data);	
	saveToken(data.access_token);
	console.log("Loggen In");
	console.log(
        localStorage.getItem("token"));
	}

	return (
		<div>
		<h1>Login</h1>
		
		<input 

		placeholder="Email"
		value={email}
		onChange={(e)=> setEmail(e.target.value)}
		
		/>

		<input

		type="password"
		placeholder="Password"
		value={password}
		onChange={(e)=> setPassword(e.target.value)}

		/>

		<button
		onClick={handleLogin}
		
		>

		

		
		Login
		</button>
		
		<br />

		<Link to="/forgot-password">
  	  	Forgot Password?
		</Link>
		</div>

	);

}

