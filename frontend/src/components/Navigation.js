import React from 'react';
import { Link, useNavigate } from 'react-router-dom';

function Navigation() {
  const navigate = useNavigate();

  const handleLogout = () => {
    localStorage.removeItem('access_token');
    localStorage.removeItem('user_id');
    localStorage.removeItem('tenant_id');
    navigate('/login');
  };

  return (
    <nav className="bg-gradient-to-r from-blue-600 to-purple-600 text-white shadow-lg">
      <div className="max-w-7xl mx-auto px-4 py-4">
        <div className="flex justify-between items-center">
          <div className="flex items-center space-x-8">
            <Link to="/dashboard" className="font-bold text-lg">MAHORAGA</Link>
            <div className="hidden md:flex space-x-6">
              <NavLink to="/dashboard" label="Dashboard" />
              <NavLink to="/experiments" label="Experiments" />
              <NavLink to="/optimization" label="Optimization" />
              <NavLink to="/meta-learning" label="Meta Learning" />
            </div>
          </div>
          <button
            onClick={handleLogout}
            className="bg-red-500 hover:bg-red-600 px-4 py-2 rounded transition"
          >
            Logout
          </button>
        </div>
      </div>
    </nav>
  );
}

function NavLink({ to, label }) {
  return (
    <Link
      to={to}
      className="hover:text-blue-200 transition font-medium"
    >
      {label}
    </Link>
  );
}

export default Navigation;
