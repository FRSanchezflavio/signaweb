import React from 'react';

const Navbar = () => {
  return (
    <nav className="navbar">
      <div className="container flex items-center justify-between">
        <div className="flex items-center gap-md">
          <div className="logo">
            <h1 className="logo-text">S.I.A.D.</h1>
            <p className="logo-subtitle">Inteligencia Criminal - Tucumán</p>
          </div>
        </div>
        
        <div className="nav-links flex items-center gap-md">
          <a href="/dashboard" className="nav-link">Dashboard</a>
          <a href="/mapa" className="nav-link">Mapa Táctico</a>
          <a href="/carga" className="nav-link">Carga Inteligente</a>
          <a href="/reportes" className="nav-link">Reportes</a>
        </div>
        
        <div className="nav-actions">
          <button className="btn btn-secondary">Cerrar Sesión</button>
        </div>
      </div>
      
      <style jsx>{`
        .navbar {
          background: var(--bg-tertiary);
          border-bottom: 1px solid var(--border-color);
          padding: var(--spacing-md) 0;
          position: sticky;
          top: 0;
          z-index: 100;
          backdrop-filter: blur(10px);
        }
        
        .logo-text {
          font-size: 1.5rem;
          font-weight: 700;
          background: linear-gradient(135deg, var(--accent-primary), var(--accent-secondary));
          -webkit-background-clip: text;
          -webkit-text-fill-color: transparent;
          background-clip: text;
          margin: 0;
        }
        
        .logo-subtitle {
          font-size: 0.75rem;
          color: var(--text-muted);
          margin: 0;
        }
        
        .nav-link {
          color: var(--text-secondary);
          text-decoration: none;
          padding: var(--spacing-sm) var(--spacing-md);
          border-radius: var(--radius-md);
          transition: all 0.2s;
        }
        
        .nav-link:hover {
          color: var(--text-primary);
          background: var(--bg-secondary);
        }
      `}</style>
    </nav>
  );
};

export default Navbar;
