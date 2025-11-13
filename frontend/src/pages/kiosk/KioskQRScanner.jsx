import { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import QRScanner from '../../components/QRScanner';
import api from '../../services/api';

export default function KioskQRScanner() {
  const navigate = useNavigate();
  const [error, setError] = useState(null);
  const [visit, setVisit] = useState(null);

  const handleScan = async (token) => {
    try {
      // Find visit by token
      const response = await api.post('/api/visits/verify-token/', { token });
      if (response.data.valid) {
        setVisit(response.data.visit);
      } else {
        setError('Invalid QR code');
      }
    } catch (err) {
      setError('Error verifying QR code');
    }
  };

  const handleCheckIn = async () => {
    try {
      await api.post(`/api/visits/${visit.id}/checkin/`);
      navigate('/kiosk', { state: { message: 'Checked in successfully' } });
    } catch (err) {
      setError('Error checking in');
    }
  };

  if (visit) {
    return (
      <div className="min-h-screen flex items-center justify-center p-4">
        <div className="card max-w-2xl w-full text-center">
          <h2 className="text-3xl font-bold mb-6">Visit Found</h2>
          <div className="space-y-4 mb-6">
            <p className="text-xl">
              <strong>Visitor:</strong> {visit.visitor.first_name} {visit.visitor.last_name}
            </p>
            <p><strong>Purpose:</strong> {visit.purpose}</p>
            <p><strong>Status:</strong> {visit.status_display}</p>
          </div>
          <div className="flex space-x-4">
            <button
              onClick={() => setVisit(null)}
              className="btn-secondary flex-1"
            >
              Scan Another
            </button>
            {visit.status === 'approved' && (
              <button
                onClick={handleCheckIn}
                className="btn-primary flex-1"
              >
                Check In
              </button>
            )}
          </div>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen flex items-center justify-center p-4">
      <div className="card max-w-2xl w-full text-center">
        <h2 className="text-3xl font-bold mb-6">Scan QR Code</h2>
        {error && (
          <div className="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded mb-4">
            {error}
          </div>
        )}
        <QRScanner
          onScan={handleScan}
          onError={(err) => setError(err.message)}
        />
        <button
          onClick={() => navigate('/kiosk')}
          className="btn-secondary mt-4 w-full"
        >
          Back
        </button>
      </div>
    </div>
  );
}

