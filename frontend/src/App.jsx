import { Routes, Route } from 'react-router-dom';
import { ThemeProvider } from './contexts/ThemeContext';
import { AuthProvider } from './contexts/AuthContext';
import Layout from './components/Layout';
import KioskWelcome from './pages/kiosk/KioskWelcome';
import KioskNewVisitor from './pages/kiosk/KioskNewVisitor';
import KioskQRScanner from './pages/kiosk/KioskQRScanner';
import KioskPreRegister from './pages/kiosk/KioskPreRegister';
import ReceptionDashboard from './pages/reception/ReceptionDashboard';
import HostPortal from './pages/host/HostPortal';
import AdminDevices from './pages/admin/AdminDevices';
import AdminTemplates from './pages/admin/AdminTemplates';
import AdminUsers from './pages/admin/AdminUsers';
import Login from './pages/auth/Login';
import ProtectedRoute from './components/ProtectedRoute';

function App() {
  return (
    <ThemeProvider>
      <AuthProvider>
        <Routes>
          <Route path="/login" element={<Login />} />
          
          {/* Kiosk Routes */}
          <Route path="/kiosk" element={<KioskWelcome />} />
          <Route path="/kiosk/new" element={<KioskNewVisitor />} />
          <Route path="/kiosk/qr" element={<KioskQRScanner />} />
          <Route path="/kiosk/preregister" element={<KioskPreRegister />} />
          
          {/* Protected Routes */}
          <Route element={<ProtectedRoute><Layout /></ProtectedRoute>}>
            <Route path="/reception" element={<ReceptionDashboard />} />
            <Route path="/host" element={<HostPortal />} />
            <Route path="/admin/devices" element={<AdminDevices />} />
            <Route path="/admin/templates" element={<AdminTemplates />} />
            <Route path="/admin/users" element={<AdminUsers />} />
          </Route>
          
          <Route path="/" element={<KioskWelcome />} />
        </Routes>
      </AuthProvider>
    </ThemeProvider>
  );
}

export default App;

