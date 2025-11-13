import { useState, useEffect } from 'react';
import api from '../../services/api';

export default function AdminTemplates() {
  const [mailTemplates, setMailTemplates] = useState([]);
  const [smsTemplates, setSmsTemplates] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    loadTemplates();
  }, []);

  const loadTemplates = async () => {
    try {
      const [mailRes, smsRes] = await Promise.all([
        api.get('/api/templates/mail/'),
        api.get('/api/templates/sms/'),
      ]);
      setMailTemplates(mailRes.data.results || mailRes.data);
      setSmsTemplates(smsRes.data.results || smsRes.data);
    } catch (error) {
      console.error('Error loading templates:', error);
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return <div className="text-center py-12">Loading templates...</div>;
  }

  return (
    <div className="space-y-6">
      <h1 className="text-3xl font-bold">Mail & SMS Templates</h1>
      
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        <div className="card">
          <h2 className="text-2xl font-bold mb-4">Email Templates</h2>
          <div className="space-y-4">
            {mailTemplates.map((template) => (
              <div key={template.id} className="border rounded-lg p-4">
                <h3 className="font-semibold">{template.name}</h3>
                <p className="text-sm text-gray-500">{template.template_type_display}</p>
                <p className="text-sm mt-2">{template.subject}</p>
              </div>
            ))}
          </div>
        </div>

        <div className="card">
          <h2 className="text-2xl font-bold mb-4">SMS Templates</h2>
          <div className="space-y-4">
            {smsTemplates.map((template) => (
              <div key={template.id} className="border rounded-lg p-4">
                <h3 className="font-semibold">{template.name}</h3>
                <p className="text-sm text-gray-500">{template.template_type_display}</p>
                <p className="text-sm mt-2">{template.message}</p>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}

