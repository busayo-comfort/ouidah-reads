import { useState,useEffect } from "react";

export default function App() {
  const [books, setBooks] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
      fetch("http://localhost:8000/api/books/")
      .then((res) => {
        if (!res.ok) throw new Error("Server replied " + res.status);
        return res.json();
        }).then((data) => {
      setBooks(data.books);
      setLoading(false);
      })
      .catch(() => {
      setError("Could not load books. Is Django running?");
      setLoading(false);
      });
    }, []);

  if (loading) return <p>Loading books...</p>;
  if (error) return <p>{error}</p>

 return (
    <div>
      <h1>Ouidah Reads</h1>
        {books.map((book) => (
        <div key={book.id}>
        <h2>{book.title}</h2>
        <p>by {book.author}</p>
        <p>{book.available ? "Available" : "Not Available"}</p>
        </div>
        ))}
      </div>
    );
  }

