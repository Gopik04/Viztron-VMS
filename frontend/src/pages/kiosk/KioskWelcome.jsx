import { Link } from 'react-router-dom';

export default function KioskWelcome() {
  return (
    <div className="min-h-screen flex items-center justify-center bg-gradient-to-br from-primary-500 to-primary-700 dark:from-primary-900 dark:to-primary-800">
      <div className="card max-w-2xl w-full mx-4 text-center">
        <h1 className="text-5xl font-bold mb-8 text-primary-600 dark:text-primary-400">
          Welcome
        </h1>
        <p className="text-xl mb-12 text-gray-600 dark:text-gray-300">
          Please select an option to continue
        </p>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
          <Link
            to="/kiosk/new"
            className="kiosk-button bg-primary-600 hover:bg-primary-700 text-white"
          >
            New Visitor
          </Link>
          <Link
            to="/kiosk/preregister"
            className="kiosk-button bg-green-600 hover:bg-green-700 text-white"
          >
            Pre-registered
          </Link>
          <Link
            to="/kiosk/qr"
            className="kiosk-button bg-blue-600 hover:bg-blue-700 text-white"
          >
            Scan QR Code
          </Link>
          <Link
            to="/delivery"
            className="kiosk-button bg-orange-600 hover:bg-orange-700 text-white"
          >
            Delivery/Vendor
          </Link>
        </div>
      </div>
    </div>
  );
}

