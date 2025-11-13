import { useState, useEffect } from 'react';
import api from '../../services/api';

export default function ReceptionDashboard() {
  const [queue, setQueue] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    loadQueue();
    const interval = setInterval(loadQueue, 5000); // Refresh every 5 seconds
    return () => clearInterval(interval);
  }, []);

  const loadQueue = async () => {
    try {
      const response = await api.get('/api/visits/queue/');
      setQueue(response.data);
    } catch (error) {
      console.error('Error loading queue:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleApprove = async (visitId) => {
    try {
      await api.post(`/api/visits/${visitId}/approve/`);
      loadQueue();
    } catch (error) {
      alert('Error approving visit');
    }
  };

  const handleReject = async (visitId) => {
    const reason = prompt('Rejection reason:');
    if (reason) {
      try {
        await api.post(`/api/visits/${visitId}/reject/`, { reason });
        loadQueue();
      } catch (error) {
        alert('Error rejecting visit');
      }
    }
  };

  const handleCheckIn = async (visitId) => {
    try {
      await api.post(`/api/visits/${visitId}/checkin/`);
      loadQueue();
    } catch (error) {
      alert('Error checking in');
    }
  };

  const handleCheckOut = async (visitId) => {
    try {
      await api.post(`/api/visits/${visitId}/checkout/`);
      loadQueue();
    } catch (error) {
      alert('Error checking out');
    }
  };

  if (loading) {
    return <div className="text-center py-12">Loading queue...</div>;
  }

  return (
    <div className="space-y-6">
      <h1 className="text-3xl font-bold">Reception Dashboard</h1>
      
      <div className="grid grid-cols-1 md:grid-cols-3 gap-4 mb-6">
        <div className="card">
          <h3 className="text-lg font-semibold mb-2">Pending</h3>
          <p className="text-3xl font-bold text-yellow-600">
            {queue.filter(v => v.status === 'pending').length}
          </p>
        </div>
        <div className="card">
          <h3 className="text-lg font-semibold mb-2">Approved</h3>
          <p className="text-3xl font-bold text-green-600">
            {queue.filter(v => v.status === 'approved').length}
          </p>
        </div>
        <div className="card">
          <h3 className="text-lg font-semibold mb-2">Checked In</h3>
          <p className="text-3xl font-bold text-blue-600">
            {queue.filter(v => v.status === 'checked_in').length}
          </p>
        </div>
      </div>

      <div className="card">
        <h2 className="text-2xl font-bold mb-4">Visit Queue</h2>
        <div className="overflow-x-auto">
          <table className="min-w-full divide-y divide-gray-200 dark:divide-gray-700">
            <thead className="bg-gray-50 dark:bg-gray-800">
              <tr>
                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-300 uppercase tracking-wider">
                  Visitor
                </th>
                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-300 uppercase tracking-wider">
                  Host
                </th>
                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-300 uppercase tracking-wider">
                  Purpose
                </th>
                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-300 uppercase tracking-wider">
                  Status
                </th>
                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-300 uppercase tracking-wider">
                  Actions
                </th>
              </tr>
            </thead>
            <tbody className="bg-white dark:bg-gray-900 divide-y divide-gray-200 dark:divide-gray-700">
              {queue.map((visit) => (
                <tr key={visit.id}>
                  <td className="px-6 py-4 whitespace-nowrap">
                    {visit.visitor.first_name} {visit.visitor.last_name}
                  </td>
                  <td className="px-6 py-4 whitespace-nowrap">
                    {visit.host?.first_name} {visit.host?.last_name}
                  </td>
                  <td className="px-6 py-4">{visit.purpose}</td>
                  <td className="px-6 py-4 whitespace-nowrap">
                    <span className={`px-2 py-1 text-xs rounded-full ${
                      visit.status === 'approved' ? 'bg-green-100 text-green-800' :
                      visit.status === 'pending' ? 'bg-yellow-100 text-yellow-800' :
                      'bg-blue-100 text-blue-800'
                    }`}>
                      {visit.status_display}
                    </span>
                  </td>
                  <td className="px-6 py-4 whitespace-nowrap space-x-2">
                    {visit.status === 'pending' && (
                      <>
                        <button
                          onClick={() => handleApprove(visit.id)}
                          className="btn-primary text-sm"
                        >
                          Approve
                        </button>
                        <button
                          onClick={() => handleReject(visit.id)}
                          className="btn-secondary text-sm"
                        >
                          Reject
                        </button>
                      </>
                    )}
                    {visit.status === 'approved' && (
                      <button
                        onClick={() => handleCheckIn(visit.id)}
                        className="btn-primary text-sm"
                      >
                        Check In
                      </button>
                    )}
                    {visit.status === 'checked_in' && (
                      <button
                        onClick={() => handleCheckOut(visit.id)}
                        className="btn-secondary text-sm"
                      >
                        Check Out
                      </button>
                    )}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
}

