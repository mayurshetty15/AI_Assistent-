import dotenv from "dotenv";
dotenv.config();

import { Pinecone } from "@pinecone-database/pinecone";

const pc = new Pinecone({
  apiKey: process.env.PINECONE_API_KEY,
});

const index = pc.index(process.env.INDEX_NAME);

async function send() {
  const msg = document.getElementById("msg").value;

  const res = await fetch("http://localhost:8000/chat", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ message: msg }),
  });

  const data = await res.json();

  const chat = document.getElementById("chat");
  chat.innerHTML += "<p><b>You:</b> " + msg + "</p>";
  chat.innerHTML += "<p><b>Jarvis:</b> " + data.response + "</p>";
}

export default index;
