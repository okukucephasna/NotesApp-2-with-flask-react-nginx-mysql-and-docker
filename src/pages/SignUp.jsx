import React, { useState } from 'react';
import axios from 'axios';
import { Link, useNavigate } from 'react-router-dom';

function SignUp() {
  const [form, setForm] = useState({ email: '', password: '' });
  const [message, setMessage] = useState({ text: '', type: '' });
  const [loading, setLoading] = useState(false);
  const [passwordError, setPasswordError] = useState('');
  const navigate = useNavigate();

  const handleChange = (e) => {
    const { name, value } = e.target;
    setForm({ ...form, [name]: value });
    
    // Password validation
    if (name === 'password') {
      if (value.length > 0 && value.length < 8) {
        setPasswordError('Password must be at least 8 characters');
      } else {
        setPasswordError('');
      }
    }
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    
    if (passwordError) return;
    
    setLoading(true);
    setMessage({ text: '', type: '' });

    try {
      const res = await axios.post('http://localhost:5000/signup', form, {
        withCredentials: true,
        headers: {
          'Content-Type': 'application/json'
        }
      });
      
      setMessage({
        text: 'Account created successfully! Redirecting...',
        type: 'success'
      });
      
      setForm({ email: '', password: '' });
      
      // Redirect after 2 seconds
      setTimeout(() => navigate('/signin'), 2000);
      
    } catch (err) {
      const errorMessage = err.response?.data?.error || 
                         (err.code === 'ERR_NETWORK' ? 'Network error - please try again later' : 'Signup failed');
      
      setMessage({
        text: errorMessage,
        type: 'error'
      });
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="container mt-5" style={{ maxWidth: '500px' }}>
      <div className="card shadow-sm">
        <div className="card-body">
          <h2 className="card-title text-center mb-4">Create Account</h2>
          
          {message.text && (
            <div className={`alert alert-${message.type === 'success' ? 'success' : 'danger'}`}>
              {message.text}
            </div>
          )}

          <form onSubmit={handleSubmit}>
            <div className="mb-3">
              <label htmlFor="email" className="form-label">Email</label>
              <input 
                id="email"
                name="email" 
                type="email" 
                className="form-control" 
                value={form.email} 
                onChange={handleChange} 
                required
                autoComplete="email"
              />
            </div>
            
            <div className="mb-3">
              <label htmlFor="password" className="form-label">Password</label>
              <input 
                id="password"
                name="password" 
                type="password" 
                className={`form-control ${passwordError ? 'is-invalid' : ''}`} 
                value={form.password} 
                onChange={handleChange} 
                required
                minLength="8"
                autoComplete="new-password"
              />
              {passwordError && <div className="invalid-feedback">{passwordError}</div>}
              <small className="text-muted">At least 8 characters</small>
            </div>
            
            <button 
              type="submit" 
              className="btn btn-primary w-100 py-2"
              disabled={loading || passwordError}
            >
              {loading ? (
                <>
                  <span className="spinner-border spinner-border-sm me-2"></span>
                  Creating Account...
                </>
              ) : 'Sign Up'}
            </button>
          </form>

          <div className="mt-4 text-center">
            <p className="mb-0">
              Already have an account?{' '}
              <Link to="/signin" className="text-decoration-none">
                Sign In
              </Link>
            </p>
          </div>
        </div>
      </div>
    </div>
  );
}

export default SignUp;