import React, { useState } from 'react';
import { crimeService } from '../services/api';

const SmartEntry = () => {
  const [texto, setTexto] = useState('');
  const [processing, setProcessing] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);

  const handleProcess = async () => {
    if (!texto.trim()) {
      setError('Por favor ingrese el texto de la denuncia');
      return;
    }

    setProcessing(true);
    setError(null);

    try {
      const data = await crimeService.processWithAI(texto);
      setResult(data);
    } catch (err) {
      setError('Error al procesar la denuncia. Intente nuevamente.');
      console.error(err);
    } finally {
      setProcessing(false);
    }
  };

  const handleSave = async () => {
    if (!result) return;

    try {
      await crimeService.createReport({
        texto_original: texto,
        tipo: result.tipo,
        modalidad: result.modalidad,
        direccion: result.ubicacion?.direccion,
        descripcion_sospechosos: result.involucrados,
      });

      alert('Reporte guardado exitosamente');
      setTexto('');
      setResult(null);
    } catch (err) {
      setError('Error al guardar el reporte');
      console.error(err);
    }
  };

  return (
    <div className="smart-entry-container fade-in">
      <div className="container">
        <h1 className="title">Carga Inteligente con IA</h1>
        <p className="text-muted" style={{ marginBottom: 'var(--spacing-xl)' }}>
          Pegue el texto de la denuncia y la IA extraerá automáticamente la información relevante
        </p>

        <div className="grid-layout">
          <div className="card">
            <h2 className="subtitle">Texto de la Denuncia</h2>
            <textarea
              className="textarea"
              placeholder="Pegue aquí el relato de la víctima o el sumario policial..."
              value={texto}
              onChange={(e) => setTexto(e.target.value)}
              rows={15}
            />
            
            {error && (
              <div className="alert alert-danger" style={{ marginTop: 'var(--spacing-md)' }}>
                {error}
              </div>
            )}

            <div className="flex gap-md" style={{ marginTop: 'var(--spacing-lg)' }}>
              <button
                className="btn btn-primary"
                onClick={handleProcess}
                disabled={processing}
              >
                {processing ? (
                  <>
                    <div className="spinner" style={{ width: '20px', height: '20px' }}></div>
                    Procesando...
                  </>
                ) : (
                  '🤖 Procesar con IA'
                )}
              </button>
              
              <button
                className="btn btn-secondary"
                onClick={() => {
                  setTexto('');
                  setResult(null);
                  setError(null);
                }}
              >
                Limpiar
              </button>
            </div>
          </div>

          {result && (
            <div className="card fade-in">
              <h2 className="subtitle">Resultado del Análisis</h2>
              
              <div className="result-grid">
                <div className="result-item">
                  <label className="result-label">Tipo de Delito</label>
                  <div className="badge badge-primary">{result.tipo}</div>
                </div>

                <div className="result-item">
                  <label className="result-label">Modalidad</label>
                  <div className="badge badge-success">{result.modalidad}</div>
                </div>

                <div className="result-item">
                  <label className="result-label">Ubicación</label>
                  <p className="result-value">{result.ubicacion?.direccion || 'No especificada'}</p>
                </div>

                <div className="result-item">
                  <label className="result-label">Descripción de Involucrados</label>
                  <p className="result-value">{result.involucrados || 'No especificado'}</p>
                </div>

                <div className="result-item">
                  <label className="result-label">Confianza del Análisis</label>
                  <div className="confidence-bar">
                    <div
                      className="confidence-fill"
                      style={{ width: `${(result.confianza || 0) * 100}%` }}
                    ></div>
                  </div>
                  <span className="result-value">{((result.confianza || 0) * 100).toFixed(0)}%</span>
                </div>
              </div>

              <button
                className="btn btn-success"
                onClick={handleSave}
                style={{ marginTop: 'var(--spacing-lg)', width: '100%' }}
              >
                💾 Guardar Reporte
              </button>
            </div>
          )}
        </div>
      </div>

      <style jsx>{`
        .smart-entry-container {
          min-height: 100vh;
          padding: var(--spacing-xl) 0;
        }

        .grid-layout {
          display: grid;
          grid-template-columns: 1fr 1fr;
          gap: var(--spacing-xl);
        }

        @media (max-width: 968px) {
          .grid-layout {
            grid-template-columns: 1fr;
          }
        }

        .result-grid {
          display: flex;
          flex-direction: column;
          gap: var(--spacing-lg);
        }

        .result-item {
          display: flex;
          flex-direction: column;
          gap: var(--spacing-sm);
        }

        .result-label {
          font-size: 0.875rem;
          font-weight: 600;
          color: var(--text-muted);
          text-transform: uppercase;
          letter-spacing: 0.05em;
        }

        .result-value {
          color: var(--text-primary);
          margin: 0;
        }

        .confidence-bar {
          width: 100%;
          height: 8px;
          background: var(--bg-secondary);
          border-radius: var(--radius-md);
          overflow: hidden;
        }

        .confidence-fill {
          height: 100%;
          background: linear-gradient(90deg, var(--accent-success), var(--accent-primary));
          transition: width 0.5s ease;
        }

        .alert {
          padding: var(--spacing-md);
          border-radius: var(--radius-md);
          font-size: 0.875rem;
        }

        .alert-danger {
          background: rgba(239, 68, 68, 0.1);
          border: 1px solid var(--accent-danger);
          color: var(--accent-danger);
        }
      `}</style>
    </div>
  );
};

export default SmartEntry;
