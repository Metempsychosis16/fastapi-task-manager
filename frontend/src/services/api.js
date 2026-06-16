const API_URL="http://127.0.0.1:8000/api";
export default API_URL;

export async function login(email,password){
	
	console.log(`${API_URL}/login`);	
	const response= await fetch(
	`${API_URL}/login`,
	{

	method: "POST",
	headers:{

		"Content-Type":"application/json"


	},
	body: JSON.stringify({
		email,
		password
	})
	
	}
	
	);

	return response.json();


}
