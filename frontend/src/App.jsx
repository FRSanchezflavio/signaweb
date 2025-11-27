import React from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import { AuthProvider, useAuth } from './context/AuthContext';
import Navbar from './components/Navbar';
import Login from './pages/Login';
import SmartEntry from './pages/SmartEntry';
import './index.css';

const ProtectedRoute = ({ children }) => {
  const { user, loading } = useAuth();

  if (loading) {
    return (
      <div style={{ 
        display: 'flex', 
        alignItems: 'center', 
        justifyContent: 'center', 
        minHeight: '100vh' 
      }}>
        <div className="spinner"></div>
      </div>
    );
  }

  return user ? children : <Navigate to="/login" />;
};

const Dashboard = () => {
  return (
    <div className="container" style={{ paddingTop: 'var(--spacing-xl)' }}>
      <h1 className="title">Dashboard - S.I.A.D.</h1>
      <div className="grid-dashboard">
        <div className="card">
          <h3 className="subtitle">Reportes Recientes</h3>
          <p className="text-muted">Últimos delitos registrados en el sistema</p>
        </div>
        
        <div className="card">
          <h3 className="subtitle">Estadísticas</h3>
          <p className="text-muted">Análisis de datos delictuales</p>
        </div>
        
        <div className="card">
          <h3 className="subtitle">Mapa de Calor</h3>
          <p className="text-muted">Zonas de mayor incidencia</p>
        </div>
        
        <div className="card">
          <h3 className="subtitle">Alertas</h3>
          <p className="text-muted">Notificaciones importantes</p>
        </div>
      </div>

      <style jsx>{`
        .grid-dashboard {
          display: grid;
          grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
          gap: var(--spacing-lg);
          margin-top: var(--spacing-xl);
        }
      `}</style>
    </div>
  );
};

function AppContent() {
  const { user } = useAuth();

  return (
    <Router>
      {user && <Navbar />}
      <Routes>
        <Route path="/login" element={<Login />} />
        <Route
          path="/dashboard"
          element={
            <ProtectedRoute>
              <Dashboard />
            </ProtectedRoute>
          }
        />
        <Route
          path="/carga"
          element={
            <ProtectedRoute>
              <SmartEntry />
            </ProtectedRoute>
          }
        />
        <Route path="/" element={<Navigate to="/dashboard" />} />
      </Routes>
    </Router>
  );
}

function App() {
  return (
    <AuthProvider>
      <AppContent />
    </AuthProvider>
  );
}

export default App;
