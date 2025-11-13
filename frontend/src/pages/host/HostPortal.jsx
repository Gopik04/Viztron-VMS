import { useState, useEffect } from 'react';
import api from '../../services/api';

export default function HostPortal() {
  const [visits, setVisits] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    loadVisits();
  }, []);

  const loadVisits = async () => {
    try {
      const response = await api.get('/api/visits/');
      setVisits(response.data.results || response.data);
    } catch (error) {
      console.error('Error loading visits:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleApprove = async (visitId) => {
    try {
      await api.post(`/api/visits/${visitId}/approve/`);
      loadVisits();
    } catch (error) {
      alert('Error approving visit');
    }
  };

  const handleReject = async (visitId) => {
    const reason = prompt('Rejection reason:');
    if (reason) {
      try {
        await api.post(`/api/visits/${visitId}/reject/`, { reason });
        loadVisits();
      } catch (error) {
        alert('Error rejecting visit');
      }
    }
  };

  if (loading) {
    return <div className="text-center py-12">Loading...</div>;
  }

  const pendingVisits = visits.filter(v => v.status === 'pending');

  return (
    <div className="space-y-6">
      <h1 className="text-3xl font-bold">Host Portal</h1>
      
      <div className="card">
        <h2 className="text-2xl font-bold mb-4">Pending Approvals</h2>
        {pendingVisits.length === 0 ? (
          <p className="text-gray-500">No pending visits</p>
        ) : (
          <div className="space-y-4">
            {pendingVisits.map((visit) => (
              <div key={visit.id} className="border rounded-lg p-4">
                <div className="flex justify-between items-start">
                  <div>
                    <h3 className="font-semibold text-lg">
                      {visit.visitor.first_name} {visit.visitor.last_name}
                    </h3>
                    <p className="text-gray-600 dark:text-gray-400">{visit.purpose}</p>
                    <p className="text-sm text-gray-500">
                      Expected: {visit.expected_arrival ? new Date(visit.expected_arrival).toLocaleString() : 'N/A'}
                    </p>
                  </div>
                  <div className="flex space-x-2">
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
                  </div>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>

      <div className="card">
        <h2 className="text-2xl font-bold mb-4">All Visits</h2>
        <div className="overflow-x-auto">
          <table className="min-w-full divide-y divide-gray-200 dark:divide-gray-700">
            <thead className="bg-gray-50 dark:bg-gray-800">
              <tr>
                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-300 uppercase">
                  Visitor
                </th>
                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-300 uppercase">
                  Purpose
                </th>
                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-300 uppercase">
                  Status
                </th>
                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-300 uppercase">
                  Date
                </th>
              </tr>
            </thead>
            <tbody className="bg-white dark:bg-gray-900 divide-y divide-gray-200 dark:divide-gray-700">
              {visits.map((visit) => (
                <tr key={visit.id}>
                  <td className="px-6 py-4">
                    {visit.visitor.first_name} {visit.visitor.last_name}
                  </td>
                  <td className="px-6 py-4">{visit.purpose}</td>
                  <td className="px-6 py-4">
                    <span className={`px-2 py-1 text-xs rounded-full ${
                      visit.status === 'approved' ? 'bg-green-100 text-green-800' :
                      visit.status === 'pending' ? 'bg-yellow-100 text-yellow-800' :
                      'bg-gray-100 text-gray-800'
                    }`}>
                      {visit.status_display}
                    </span>
                  </td>
                  <td className="px-6 py-4">
                    {new Date(visit.created_at).toLocaleDateString()}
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

