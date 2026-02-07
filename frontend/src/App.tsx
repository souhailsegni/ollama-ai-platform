import React from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import { useAuthStore } from './store/authStore';
import Login from './pages/Login';
import Register from './pages/Register';
import Chat from './pages/Chat';
import Models from './pages/Models';
import Conversations from './pages/Conversations';
import Settings from './pages/Settings';
import Layout from './components/Layout';
import './App.css';

function App() {
  const { token } = useAuthStore();

  return (
    <Router>
      <div className="App">
        <Routes>
          {/* Public routes */}
          <Route path="/login" element={!token ? <Login /> : <Navigate to="/chat" />} />
          <Route path="/register" element={!token ? <Register /> : <Navigate to="/chat" />} />

          {/* Protected routes */}
          <Route
            path="/"
            element={token ? <Layout /> : <Navigate to="/login" />}
          >
            <Route index element={<Navigate to="/chat" />} />
            <Route path="chat" element={<Chat />} />
            <Route path="conversations" element={<Conversations />} />
            <Route path="models" element={<Models />} />
            <Route path="settings" element={<Settings />} />
          </Route>

          {/* Catch all */}
          <Route path="*" element={<Navigate to="/" />} />
        </Routes>
      </div>
    </Router>
  );
}

export default App;
