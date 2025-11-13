import { useRef, useState } from 'react';
import Webcam from 'react-webcam';

export default function PhotoCapture({ onCapture, onCancel }) {
  const webcamRef = useRef(null);
  const [facingMode, setFacingMode] = useState('user'); // 'user' for front camera

  const capture = () => {
    const imageSrc = webcamRef.current?.getScreenshot();
    if (imageSrc) {
      onCapture(imageSrc);
    }
  };

  const switchCamera = () => {
    setFacingMode(prev => prev === 'user' ? 'environment' : 'user');
  };

  return (
    <div className="space-y-4">
      <div className="relative w-full max-w-md mx-auto">
        <Webcam
          audio={false}
          ref={webcamRef}
          screenshotFormat="image/jpeg"
          videoConstraints={{
            facingMode: facingMode,
            width: 640,
            height: 480,
          }}
          className="w-full rounded-lg"
        />
      </div>
      <div className="flex space-x-4 justify-center">
        <button onClick={switchCamera} className="btn-secondary">
          Switch Camera
        </button>
        <button onClick={capture} className="btn-primary">
          Capture Photo
        </button>
        {onCancel && (
          <button onClick={onCancel} className="btn-secondary">
            Cancel
          </button>
        )}
      </div>
    </div>
  );
}

