import { useState } from "react";
import {register} from "../services/api";

export default function Register() {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [message, setMessage] = useState("");

  async function handleRegister() {
    try {
      const data = await register(
      email,password);

	   

	    console.log(data);

	    setMessage("Registration successful!");
	    

    
    } catch (error) {
      setMessage("Server error");
      console.error(error);
    }
  }

  return (
    <div>
      <h1>Register</h1>

      <input
        type="email"
        placeholder="Enter Email"
        value={email}
        onChange={(e) => setEmail(e.target.value)}
      />

      <br />
      <br />

      <input
        type="password"
        placeholder="Enter Password"
        value={password}
        onChange={(e) => setPassword(e.target.value)}
      />

      <br />
      <br />

      <button onClick={handleRegister}>
        Register
      </button>

      <p>{message}</p>
    </div>
  );
}
