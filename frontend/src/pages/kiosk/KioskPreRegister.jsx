import { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import api from '../../services/api';

export default function KioskPreRegister() {
  const navigate = useNavigate();
  const [idNumber, setIdNumber] = useState('');
  const [loading, setLoading] = useState(false);
  const [visit, setVisit] = useState(null);

  const handleSearch = async (e) => {
    e.preventDefault();
    setLoading(true);
    try {
      // Search for pre-registered visit by ID number
      const response = await api.get('/api/visits/', {
        params: { search: idNumber }
      });
      if (response.data.results && response.data.results.length > 0) {
        setVisit(response.data.results[0]);
      } else {
        alert('No pre-registered visit found');
      }
    } catch (error) {
      alert('Error searching for visit');
    } finally {
      setLoading(false);
    }
  };

  const handleCheckIn = async () => {
    try {
      await api.post(`/api/visits/${visit.id}/checkin/`);
      navigate('/kiosk', { state: { message: 'Checked in successfully' } });
    } catch (err) {
      alert('Error checking in');
    }
  };

  if (visit) {
    return (
      <div className="min-h-screen flex items-center justify-center p-4">
        <div className="card max-w-2xl w-full text-center">
          <h2 className="text-3xl font-bold mb-6">Pre-registered Visit</h2>
          <div className="space-y-4 mb-6">
            <p className="text-xl">
              <strong>Visitor:</strong> {visit.visitor.first_name} {visit.visitor.last_name}
            </p>
            <p><strong>Host:</strong> {visit.host?.first_name} {visit.host?.last_name}</p>
            <p><strong>Purpose:</strong> {visit.purpose}</p>
            <p><strong>Status:</strong> {visit.status_display}</p>
          </div>
          <div className="flex space-x-4">
            <button
              onClick={() => setVisit(null)}
              className="btn-secondary flex-1"
            >
              Search Another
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
      <div className="card max-w-2xl w-full">
        <h2 className="text-3xl font-bold mb-6">Pre-registered Entry</h2>
        <form onSubmit={handleSearch} className="space-y-4">
          <div>
            <label className="block text-sm font-medium mb-2">ID Number *</label>
            <input
              type="text"
              value={idNumber}
              onChange={(e) => setIdNumber(e.target.value)}
              required
              className="input-field"
              placeholder="Enter your ID number"
            />
          </div>
          <div className="flex space-x-4">
            <button
              type="button"
              onClick={() => navigate('/kiosk')}
              className="btn-secondary flex-1"
            >
              Back
            </button>
            <button
              type="submit"
              disabled={loading}
              className="btn-primary flex-1"
            >
              {loading ? 'Searching...' : 'Search'}
            </button>
          </div>
        </form>
      </div>
    </div>
  );
}

