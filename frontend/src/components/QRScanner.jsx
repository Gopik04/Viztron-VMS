import { useEffect, useRef, useState } from 'react';
import { Html5Qrcode } from 'html5-qrcode';

export default function QRScanner({ onScan, onError, facingMode = 'environment' }) {
  const [isScanning, setIsScanning] = useState(false);
  const html5QrCodeRef = useRef(null);
  const scannerId = 'qr-scanner';

  useEffect(() => {
    const html5QrCode = new Html5Qrcode(scannerId);
    html5QrCodeRef.current = html5QrCode;

    return () => {
      if (html5QrCodeRef.current) {
        html5QrCodeRef.current.stop().catch(() => {});
      }
    };
  }, []);

  const startScanning = async () => {
    try {
      await html5QrCodeRef.current.start(
        { facingMode },
        {
          fps: 10,
          qrbox: { width: 250, height: 250 },
        },
        (decodedText) => {
          onScan(decodedText);
          stopScanning();
        },
        (errorMessage) => {
          // Ignore errors
        }
      );
      setIsScanning(true);
    } catch (err) {
      onError(err);
    }
  };

  const stopScanning = async () => {
    try {
      await html5QrCodeRef.current.stop();
      setIsScanning(false);
    } catch (err) {
      console.error('Error stopping scanner:', err);
    }
  };

  useEffect(() => {
    startScanning();
    return () => {
      stopScanning();
    };
  }, []);

  return (
    <div className="relative">
      <div id={scannerId} className="w-full max-w-md mx-auto"></div>
      {!isScanning && (
        <button
          onClick={startScanning}
          className="btn-primary mt-4 w-full"
        >
          Start Scanner
        </button>
      )}
    </div>
  );
}

