import { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import api from '../../services/api';
import { addToQueue } from '../../services/offlineQueue';
import PhotoCapture from '../../components/PhotoCapture';

export default function KioskNewVisitor() {
  const navigate = useNavigate();
  const [formData, setFormData] = useState({
    first_name: '',
    last_name: '',
    email: '',
    phone: '',
    id_number: '',
    vehicle_number: '',
    purpose: '',
    special_requirements: '',
  });
  const [photo, setPhoto] = useState(null);
  const [showCamera, setShowCamera] = useState(false);
  const [loading, setLoading] = useState(false);

  const handleChange = (e) => {
    setFormData({ ...formData, [e.target.name]: e.target.value });
  };

  const handlePhotoCapture = (imageSrc) => {
    setPhoto(imageSrc);
    setShowCamera(false);
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);

    try {
      // Convert photo to blob if needed
      let photoFile = null;
      if (photo) {
        const response = await fetch(photo);
        const blob = await response.blob();
        photoFile = new File([blob], 'photo.jpg', { type: 'image/jpeg' });
      }

      const formDataToSend = new FormData();
      Object.keys(formData).forEach(key => {
        if (formData[key]) {
          formDataToSend.append(key, formData[key]);
        }
      });
      if (photoFile) {
        formDataToSend.append('photo', photoFile);
      }

      const response = await api.post('/api/visits/', {
        visitor_data: {
          first_name: formData.first_name,
          last_name: formData.last_name,
          email: formData.email,
          phone: formData.phone,
          id_number: formData.id_number,
          vehicle_number: formData.vehicle_number,
          special_requirements: formData.special_requirements,
        },
        visit_type: 'walkin',
        purpose: formData.purpose,
      });

      // If offline, add to queue
      if (!navigator.onLine) {
        await addToQueue({
          type: 'CREATE_VISIT',
          data: formDataToSend,
        });
        alert('Visit queued for sync when online');
      }

      navigate('/kiosk', { state: { message: 'Visit created successfully' } });
    } catch (error) {
      console.error('Error creating visit:', error);
      alert('Error creating visit. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  if (showCamera) {
    return (
      <PhotoCapture
        onCapture={handlePhotoCapture}
        onCancel={() => setShowCamera(false)}
      />
    );
  }

  return (
    <div className="min-h-screen flex items-center justify-center p-4">
      <div className="card max-w-2xl w-full">
        <h2 className="text-3xl font-bold mb-6">New Visitor Registration</h2>
        <form onSubmit={handleSubmit} className="space-y-4">
          <div className="grid grid-cols-2 gap-4">
            <div>
              <label className="block text-sm font-medium mb-2">First Name *</label>
              <input
                type="text"
                name="first_name"
                value={formData.first_name}
                onChange={handleChange}
                required
                className="input-field"
              />
            </div>
            <div>
              <label className="block text-sm font-medium mb-2">Last Name *</label>
              <input
                type="text"
                name="last_name"
                value={formData.last_name}
                onChange={handleChange}
                required
                className="input-field"
              />
            </div>
          </div>

          <div>
            <label className="block text-sm font-medium mb-2">Email</label>
            <input
              type="email"
              name="email"
              value={formData.email}
              onChange={handleChange}
              className="input-field"
            />
          </div>

          <div>
            <label className="block text-sm font-medium mb-2">Phone</label>
            <input
              type="tel"
              name="phone"
              value={formData.phone}
              onChange={handleChange}
              className="input-field"
            />
          </div>

          <div>
            <label className="block text-sm font-medium mb-2">ID Number</label>
            <input
              type="text"
              name="id_number"
              value={formData.id_number}
              onChange={handleChange}
              className="input-field"
            />
          </div>

          <div>
            <label className="block text-sm font-medium mb-2">Vehicle Number</label>
            <input
              type="text"
              name="vehicle_number"
              value={formData.vehicle_number}
              onChange={handleChange}
              className="input-field"
            />
          </div>

          <div>
            <label className="block text-sm font-medium mb-2">Purpose of Visit *</label>
            <textarea
              name="purpose"
              value={formData.purpose}
              onChange={handleChange}
              required
              rows={3}
              className="input-field"
            />
          </div>

          <div>
            <label className="block text-sm font-medium mb-2">Special Requirements</label>
            <textarea
              name="special_requirements"
              value={formData.special_requirements}
              onChange={handleChange}
              rows={2}
              className="input-field"
            />
          </div>

          <div>
            <button
              type="button"
              onClick={() => setShowCamera(true)}
              className="btn-secondary mb-4"
            >
              {photo ? 'Retake Photo' : 'Take Photo'}
            </button>
            {photo && (
              <img src={photo} alt="Visitor" className="w-32 h-32 object-cover rounded-lg" />
            )}
          </div>

          <div className="flex space-x-4">
            <button
              type="button"
              onClick={() => navigate('/kiosk')}
              className="btn-secondary flex-1"
            >
              Cancel
            </button>
            <button
              type="submit"
              disabled={loading}
              className="btn-primary flex-1"
            >
              {loading ? 'Submitting...' : 'Submit'}
            </button>
          </div>
        </form>
      </div>
    </div>
  );
}

