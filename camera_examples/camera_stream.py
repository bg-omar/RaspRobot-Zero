#!/usr/bin/env python3
"""
Raspberry Pi Camera - Live Stream Example
Streams camera feed using picamera2 library
"""

from picamera2 import Picamera2
import time

def preview_stream(duration=30):
    """Display live camera preview"""
    print(f"Starting camera preview for {duration} seconds...")
    print("Press Ctrl+C to stop early")
    
    picam2 = Picamera2()
    
    try:
        # Configure camera
        config = picam2.create_preview_configuration()
        picam2.configure(config)
        
        # Start camera
        picam2.start()
        print("Camera started")
        
        # Start preview (requires display)
        picam2.start_preview()
        print("Preview started")
        
        # Run for specified duration
        time.sleep(duration)
        
    except KeyboardInterrupt:
        print("\nStopped by user")
    except Exception as e:
        print(f"Error: {e}")
        print("Note: Preview requires a display. Use network stream for headless operation.")
    finally:
        picam2.stop_preview()
        picam2.stop()
        print("Camera stopped")


def network_stream(port=8080, resolution=(640, 480), framerate=30):
    """Stream camera over network using HTTP (requires flask)"""
    print(f"Starting network stream on port {port}")
    print(f"Resolution: {resolution[0]}x{resolution[1]}")
    print(f"Frame rate: {framerate} fps")
    print(f"Access at: http://<pi-ip>:{port}/stream")
    print("Press Ctrl+C to stop")
    
    picam2 = None
    try:
        from flask import Flask, Response
        import cv2
        import threading
        
        app = Flask(__name__)
        picam2 = Picamera2()
        
        # Configure camera
        video_config = picam2.create_video_configuration(
            main={"size": resolution},
            controls={"FrameRate": framerate}
        )
        picam2.configure(video_config)
        picam2.start()
        time.sleep(2)
        
        def generate_frames():
            """Generator function for video frames"""
            while True:
                # Capture frame
                array = picam2.capture_array()
                
                # Convert to JPEG
                import io
                from PIL import Image
                img = Image.fromarray(array)
                buf = io.BytesIO()
                img.save(buf, format='JPEG')
                frame = buf.getvalue()
                
                # Yield frame in multipart format
                yield (b'--frame\r\n'
                       b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')
        
        @app.route('/stream')
        def video_stream():
            """Video streaming route"""
            return Response(generate_frames(),
                          mimetype='multipart/x-mixed-replace; boundary=frame')
        
        @app.route('/')
        def index():
            """Main page"""
            return '''
            <html>
            <head>
                <title>Raspberry Pi Camera Stream</title>
            </head>
            <body>
                <h1>Raspberry Pi Camera Stream</h1>
                <img src="/stream" width="640" height="480">
            </body>
            </html>
            '''
        
        print("Starting Flask server...")
        app.run(host='0.0.0.0', port=port, threaded=True)
        
    except ImportError:
        print("Error: Flask and/or OpenCV not installed")
        print("Install with: pip3 install flask opencv-python")
    except Exception as e:
        print(f"Error: {e}")
    finally:
        if picam2 is not None:
            try:
                picam2.stop()
            except:
                pass


def save_frames_stream(output_dir="frames", duration=10, interval=0.5):
    """Stream and save frames at intervals"""
    print(f"Saving frames to: {output_dir}")
    print(f"Duration: {duration} seconds")
    print(f"Interval: {interval} seconds")
    
    import os
    os.makedirs(output_dir, exist_ok=True)
    
    picam2 = Picamera2()
    
    try:
        config = picam2.create_preview_configuration()
        picam2.configure(config)
        picam2.start()
        time.sleep(2)
        
        start_time = time.time()
        frame_count = 0
        
        print("Capturing frames...")
        while time.time() - start_time < duration:
            filename = os.path.join(output_dir, f"frame_{frame_count:05d}.jpg")
            picam2.capture_file(filename)
            frame_count += 1
            print(f"Captured frame {frame_count}: {filename}")
            time.sleep(interval)
        
        print(f"Captured {frame_count} frames")
        
    except KeyboardInterrupt:
        print(f"\nStopped by user. Captured {frame_count} frames")
    except Exception as e:
        print(f"Error: {e}")
    finally:
        picam2.stop()


def simple_stream_test():
    """Simple stream test - just verify camera works"""
    print("Simple Camera Stream Test")
    print("=" * 50)
    
    picam2 = Picamera2()
    
    try:
        config = picam2.create_preview_configuration()
        picam2.configure(config)
        picam2.start()
        time.sleep(2)
        
        print("Camera initialized successfully")
        print("Capturing test frame...")
        picam2.capture_file("test_stream.jpg")
        print("Test frame saved: test_stream.jpg")
        
        # Get camera info
        print("\nCamera Info:")
        print(f"  Sensor: {picam2.camera_properties.get('Model', 'Unknown')}")
        print(f"  Resolution: {config['main']['size']}")
        
    except Exception as e:
        print(f"Error: {e}")
    finally:
        picam2.stop()


if __name__ == "__main__":
    import sys
    
    print("Raspberry Pi Camera - Live Stream")
    print("=" * 50)
    
    if len(sys.argv) > 1:
        command = sys.argv[1]
        
        if command == "preview":
            duration = int(sys.argv[2]) if len(sys.argv) > 2 else 30
            preview_stream(duration)
        elif command == "network":
            port = int(sys.argv[2]) if len(sys.argv) > 2 else 8080
            network_stream(port)
        elif command == "save":
            output_dir = sys.argv[2] if len(sys.argv) > 2 else "frames"
            duration = int(sys.argv[3]) if len(sys.argv) > 3 else 10
            interval = float(sys.argv[4]) if len(sys.argv) > 4 else 0.5
            save_frames_stream(output_dir, duration, interval)
        elif command == "test":
            simple_stream_test()
        else:
            print("Unknown command")
    else:
        print("Usage examples:")
        print("  python3 camera_stream.py preview [duration]  - Display preview (requires display)")
        print("  python3 camera_stream.py network [port]     - Network stream (requires flask)")
        print("  python3 camera_stream.py save [dir] [duration] [interval] - Save frames")
        print("  python3 camera_stream.py test               - Test camera connection")
        print("\nDefault: Running test...")
        simple_stream_test()

