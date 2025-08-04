import React, { useEffect, useState } from 'react';
import axios from 'axios';
import { useNavigate } from 'react-router-dom';

function Dashboard() {
  const [notes, setNotes] = useState([]);
  const [newNote, setNewNote] = useState('');
  const [message, setMessage] = useState('');
  const [loading, setLoading] = useState(true);
  const navigate = useNavigate();

  const userEmail = localStorage.getItem('userEmail');

  const fetchNotes = async () => {
    try {
      const res = await axios.get('http://localhost:5000/notes', {
        withCredentials: true,
        headers: {
          'Content-Type': 'application/json',
        }
      });
      setNotes(res.data);
    } catch (err) {
      if (err.response?.status === 401) {
        localStorage.removeItem('userEmail');
        sessionStorage.removeItem('user_id');
        navigate('/signin');
      } else {
        setMessage(err.response?.data?.error || 'Failed to load notes');
      }
    } finally {
      setLoading(false);
    }
  };

  const createNote = async (e) => {
    e.preventDefault();
    if (!newNote.trim()) return;
    
    try {
      await axios.post('http://localhost:5000/notes', 
        { content: newNote },
        {
          withCredentials: true,
          headers: {
            'Content-Type': 'application/json',
          }
        }
      );
      setNewNote('');
      await fetchNotes();
      setMessage('Note created successfully!');
      setTimeout(() => setMessage(''), 3000);
    } catch (err) {
      setMessage(err.response?.data?.error || 'Failed to create note');
    }
  };

  const logout = async () => {
    try {
      await axios.post('http://localhost:5000/logout', {}, {
        withCredentials: true
      });
      localStorage.removeItem('userEmail');
      sessionStorage.removeItem('user_id');
      navigate('/signin');
    } catch (err) {
      setMessage(err.response?.data?.error || 'Logout failed');
    }
  };

  useEffect(() => {
    if (!userEmail) {
      navigate('/signin');
      return;
    }
    fetchNotes();
  }, [navigate, userEmail]);

  return (
    <div className="container mt-5" style={{ maxWidth: '800px' }}>
      <div className="d-flex justify-content-between align-items-center mb-4">
        <div>
          <h2>Dashboard</h2>
          <p className="text-muted mb-0">
            {userEmail ? `Welcome, ${userEmail}` : 'Welcome'}
          </p>
        </div>
        <button 
          className="btn btn-outline-danger" 
          onClick={logout}
          disabled={loading}
        >
          {loading ? 'Logging out...' : 'Logout'}
        </button>
      </div>

      {message && (
        <div className={`alert ${message.includes('success') ? 'alert-success' : 'alert-danger'}`}>
          {message}
        </div>
      )}

      <form onSubmit={createNote} className="mb-4">
        <div className="mb-3">
          <label htmlFor="noteInput" className="form-label">New Note</label>
          <textarea
            id="noteInput"
            className="form-control"
            value={newNote}
            onChange={(e) => setNewNote(e.target.value)}
            required
            rows={3}
            disabled={loading}
          />
        </div>
        <button 
          className="btn btn-success" 
          type="submit"
          disabled={loading || !newNote.trim()}
        >
          {loading ? (
            <span className="spinner-border spinner-border-sm me-2"></span>
          ) : null}
          Add Note
        </button>
      </form>

      <div className="card">
        <div className="card-header d-flex justify-content-between align-items-center">
          <h4 className="mb-0">Your Notes</h4>
          <span className="badge bg-primary rounded-pill">
            {notes.length}
          </span>
        </div>
        <div className="card-body">
          {loading ? (
            <div className="text-center py-4">
              <div className="spinner-border text-primary" role="status">
                <span className="visually-hidden">Loading...</span>
              </div>
            </div>
          ) : notes.length === 0 ? (
            <p className="text-muted text-center py-3">No notes found. Create your first note above!</p>
          ) : (
            <ul className="list-group list-group-flush">
              {notes.map((note) => (
                <li key={note.id} className="list-group-item d-flex justify-content-between align-items-start">
                  <div className="ms-2 me-auto">
                    {note.content}
                  </div>
                  <small className="text-muted">
                    {new Date(note.created_at).toLocaleString()}
                  </small>
                </li>
              ))}
            </ul>
          )}
        </div>
      </div>
    </div>
  );
}

export default Dashboard;