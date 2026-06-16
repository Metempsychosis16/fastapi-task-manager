import {useState} from "react";
import axios from "axios";

function ForgotPassword(){

	const[email,setEmail]=useState("");
	const[message,SetMessage]=useState("");

	const handleSubmit=async (e) => {
		e.preventDefault();


	try {
		const repsonse=await axios.post(
			"http://localhost:8000/api/forgot-password",
			{
				email
			}

		);

	setMessage(response.data.message);

	} catch (error){

		setMessage(
			error.response?.data?.detail ||
			"Something went wrong"

		);
	}
	}
	return (

		<div>
		<h2> Forgot Password</h2>

		<form onSubmit={handleSubmit}>

		<input
			
		type="email"
		placeholder="Enter email"
		value={email}
		onChange={(e)=>
			setEmail(e.target.value)
		}
		/>

		<button type="submit">
		Send Reset Link
		</button>

		</form>
		<p>{message}</p>
		</div>
	);
	}

export default ForgotPassword;




