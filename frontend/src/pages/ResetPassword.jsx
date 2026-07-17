import {useState} from"react";

import {useSearchParams}from "react-router-dom";

import axios from "axios";

function ResetPassword(){
	const [searchParams]=useSearchParams();
	const token=
		searchParams.get("token");
	const [newPassword,setNewPassword]=useState("");

	const [message,setMessage]=useState("");

	const handleSubmit=async (e)=> {
		e.preventDefault();

		try{
			const response= await axios.post(
				"http://localhost:8000/api/reset-password",

				{
					token,
					new_password:newPassword
				}
			);

			setMessage(
				response.data.message);
			}

		catch(error){


			setMessage(
				error.response?.data?.detail ||
				"something went wrong"
			);
		}
	};

	return (
		<div>
		<h2>Reset Password </h2>
		<form onSubmit={handleSubmit}>
		<input type="password"
		placeholder="New Password"
		value={newPassword}
		onChange={(e)=>
			setNewPassword(
				e.target.value)
		}
		/>

		<button type="submit">
		Reset Password
		</button>

		</form>
		<p>{message}</p>
		</div>

	);
}

export default ResetPassword;

