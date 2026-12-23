import { useEffect, useState } from "react";

const MEMBER_ID = 1;
const API_URL = "http://localhost:8000";

export default function App() {
  const [books, setBooks] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [message, setMessage] = useState("");
  const [borrowingId, setBorrowingId] = useState(null);

  const loadBooks = async () => {
    try {
      const response = await fetch(`${API_URL}/api/books/`);
      if (!response.ok) throw new Error("Server replied " + response.status);

      const data = await response.json();
      setBooks(data.books);
      setError(null);
    } catch {
      setError("Could not load books. Is Django running?");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadBooks();
  }, []);

  const borrowBook = async (bookId) => {
    setBorrowingId(bookId);
    setMessage("");

    try {
      const response = await fetch(`${API_URL}/api/loans/`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          member_id: MEMBER_ID,
          book_id: bookId,
        }),
      });
      const data = await response.json();

      setMessage(data.message || data.error);
      await loadBooks();
    } catch {
      setMessage("Could not borrow the book.");
    } finally {
      setBorrowingId(null);
    }
  };

  if (loading) return <p>Loading books...</p>;
  if (error) return <p>{error}</p>;

  return (
    <div>
      <h1>Ouidah Reads</h1>
      {message && <p role="status">{message}</p>}
      {books.map((book) => (
        <div key={book.id}>
          <h2>{book.title}</h2>
          <p>by {book.author}</p>
          <p>{book.available ? "Available" : "Not Available"}</p>
          {book.available && (
            <button
              type="button"
              onClick={() => borrowBook(book.id)}
              disabled={borrowingId !== null}
            >
              {borrowingId === book.id ? "Borrowing..." : "Borrow"}
            </button>
          )}
        </div>
      ))}
    </div>
  );
}

