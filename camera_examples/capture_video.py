#!/usr/bin/env python3
"""
Raspberry Pi Camera - Video Capture Example
Records video using picamera2 library
"""

from picamera2 import Picamera2
import time
import os

def capture_video(filename="video.h264", duration=10, resolution=(1920, 1080), framerate=30):
    """Capture video for specified duration"""
    print(f"Recording video: {filename}")
    print(f"Duration: {duration} seconds")
    print(f"Resolution: {resolution[0]}x{resolution[1]}")
    print(f"Frame rate: {framerate} fps")
    
    picam2 = Picamera2()
    
    try:
        # Configure for video
        video_config = picam2.create_video_configuration(
            main={"size": resolution},
            controls={"FrameRate": framerate}
        )
        picam2.configure(video_config)
        
        # Start camera
        picam2.start()
        print("Camera started, waiting for stabilization...")
        time.sleep(2)
        
        # Start recording
        print("Recording started...")
        picam2.start_recording(filename)
        
        # Record for specified duration
        time.sleep(duration)
        
        # Stop recording
        picam2.stop_recording()
        print(f"Recording stopped. Video saved: {filename}")
        
        # Get file size
        if os.path.exists(filename):
            size = os.path.getsize(filename)
            print(f"File size: {size / (1024*1024):.2f} MB")
        
    except Exception as e:
        print(f"Error recording video: {e}")
        print("Make sure:")
        print("  1. Camera is connected properly")
        print("  2. Camera interface is enabled")
        print("  3. Sufficient storage space available")
    finally:
        picam2.stop()
        print("Camera stopped")


def capture_video_mp4(filename="video.mp4", duration=10, resolution=(1920, 1080), framerate=30):
    """Capture video in MP4 format (requires ffmpeg)"""
    print(f"Recording MP4 video: {filename}")
    print("Note: This requires ffmpeg to be installed")
    
    import subprocess
    
    # First record as H.264
    temp_file = "temp_video.h264"
    capture_video(temp_file, duration, resolution, framerate)
    
    # Convert to MP4 using ffmpeg
    try:
        print(f"Converting to MP4...")
        cmd = [
            "ffmpeg",
            "-i", temp_file,
            "-c", "copy",
            "-y",  # Overwrite output file
            filename
        ]
        subprocess.run(cmd, check=True, capture_output=True)
        print(f"MP4 video saved: {filename}")
        
        # Remove temporary file
        if os.path.exists(temp_file):
            os.remove(temp_file)
            
    except subprocess.CalledProcessError as e:
        print(f"Error converting to MP4: {e}")
        print("Install ffmpeg: sudo apt install ffmpeg")
    except FileNotFoundError:
        print("ffmpeg not found. Install with: sudo apt install ffmpeg")


def capture_timelapse(output_dir="timelapse", interval=5, count=20, resolution=(1920, 1080)):
    """Capture timelapse sequence"""
    print(f"Timelapse capture:")
    print(f"  Output directory: {output_dir}")
    print(f"  Interval: {interval} seconds")
    print(f"  Total frames: {count}")
    
    # Create output directory
    os.makedirs(output_dir, exist_ok=True)
    
    picam2 = Picamera2()
    
    try:
        config = picam2.create_still_configuration(main={"size": resolution})
        picam2.configure(config)
        picam2.start()
        time.sleep(2)
        
        for i in range(count):
            filename = os.path.join(output_dir, f"frame_{i:04d}.jpg")
            print(f"Capturing frame {i+1}/{count}: {filename}")
            picam2.capture_file(filename)
            
            if i < count - 1:  # Don't wait after last frame
                time.sleep(interval)
        
        print(f"Timelapse complete! {count} frames saved to {output_dir}/")
        print("To create video from frames:")
        print(f"  ffmpeg -r 10 -i {output_dir}/frame_%04d.jpg -vcodec libx264 timelapse.mp4")
        
    except Exception as e:
        print(f"Error: {e}")
    finally:
        picam2.stop()


def capture_motion_detection(filename="motion_video.h264", threshold=10, max_duration=60):
    """Capture video when motion is detected"""
    print("Motion Detection Video Capture")
    print(f"Threshold: {threshold}")
    print(f"Max duration: {max_duration} seconds")
    print("Press Ctrl+C to stop")
    
    import numpy as np
    
    picam2 = Picamera2()
    
    try:
        # Configure for video with lower resolution for faster processing
        video_config = picam2.create_video_configuration(
            main={"size": (640, 480)}
        )
        picam2.configure(video_config)
        picam2.start()
        time.sleep(2)
        
        # Get initial frame for comparison
        print("Calibrating...")
        time.sleep(1)
        array = picam2.capture_array()
        prev_frame = np.mean(array)
        
        motion_detected = False
        recording = False
        start_time = time.time()
        
        print("Monitoring for motion...")
        
        while time.time() - start_time < max_duration:
            # Capture frame
            array = picam2.capture_array()
            current_frame = np.mean(array)
            
            # Calculate difference
            diff = abs(current_frame - prev_frame)
            
            if diff > threshold:
                if not motion_detected:
                    print(f"Motion detected! (Difference: {diff:.2f})")
                    motion_detected = True
                    if not recording:
                        picam2.start_recording(filename)
                        recording = True
                        print("Recording started...")
            else:
                if motion_detected and recording:
                    print("Motion stopped. Stopping recording...")
                    picam2.stop_recording()
                    recording = False
                    motion_detected = False
                    print(f"Video saved: {filename}")
                    break
            
            prev_frame = current_frame
            time.sleep(0.1)
        
        if recording:
            picam2.stop_recording()
            print(f"Video saved: {filename}")
            
    except KeyboardInterrupt:
        print("\nStopped by user")
        if recording:
            picam2.stop_recording()
    except Exception as e:
        print(f"Error: {e}")
    finally:
        picam2.stop()


if __name__ == "__main__":
    import sys
    
    print("Raspberry Pi Camera - Video Capture")
    print("=" * 50)
    
    if len(sys.argv) > 1:
        command = sys.argv[1]
        
        if command == "record":
            filename = sys.argv[2] if len(sys.argv) > 2 else "video.h264"
            duration = int(sys.argv[3]) if len(sys.argv) > 3 else 10
            capture_video(filename, duration)
        elif command == "mp4":
            filename = sys.argv[2] if len(sys.argv) > 2 else "video.mp4"
            duration = int(sys.argv[3]) if len(sys.argv) > 3 else 10
            capture_video_mp4(filename, duration)
        elif command == "timelapse":
            output_dir = sys.argv[2] if len(sys.argv) > 2 else "timelapse"
            interval = int(sys.argv[3]) if len(sys.argv) > 3 else 5
            count = int(sys.argv[4]) if len(sys.argv) > 4 else 20
            capture_timelapse(output_dir, interval, count)
        elif command == "motion":
            filename = sys.argv[2] if len(sys.argv) > 2 else "motion_video.h264"
            threshold = float(sys.argv[3]) if len(sys.argv) > 3 else 10
            capture_motion_detection(filename, threshold)
        else:
            print("Unknown command")
    else:
        print("Usage examples:")
        print("  python3 capture_video.py record [filename] [duration]  - Record H.264 video")
        print("  python3 capture_video.py mp4 [filename] [duration]   - Record MP4 video")
        print("  python3 capture_video.py timelapse [dir] [interval] [count] - Timelapse")
        print("  python3 capture_video.py motion [filename] [threshold] - Motion detection")
        print("\nDefault: Recording 10 second video...")
        capture_video()

