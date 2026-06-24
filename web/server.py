import cv2
import yt_dlp
import os
from flask import Flask, request, send_file
import zipfile
import tempfile

app = Flask(__name__)

@app.route('/')
def index():
    return '''
<!DOCTYPE html>
<html>
<head><meta charset="utf-8"><title>YouTube 캡처</title></head>
<body style="font-family: Arial; max-width: 500px; margin: 50px auto;">
    <h2>YouTube 캡처 도구</h2>
    <form id="captureForm">
        <label>YouTube URL:</label><br>
        <input type="url" id="url" required style="width: 100%; padding: 8px; margin: 5px 0;"><br>
        <label>캡처 간격(초):</label><br>
        <input type="number" id="interval" value="60" min="1" style="width: 100%; padding: 8px; margin: 5px 0;"><br>
        <label>압축파일명:</label><br>
        <input type="text" id="zipname" placeholder="capture20260610" style="width: 100%; padding: 8px; margin: 5px 0;"><br><br>
        <button type="submit" style="padding: 10px 20px; background: #ff0000; color: white; border: none;">시작</button>
    </form>
    <div id="status"></div>
    <script>
    document.getElementById('captureForm').addEventListener('submit', async (e) => {
        e.preventDefault();
        const data = {
            url: document.getElementById('url').value,
            interval: document.getElementById('interval').value,
            zipname: document.getElementById('zipname').value
        };
        document.getElementById('status').innerHTML = '처리 중...';
        const res = await fetch('/capture', {method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify(data)});
        if (res.ok) {
            const blob = await res.blob();
            const url = URL.createObjectURL(blob);
            const a = document.createElement('a');
            a.href = url; a.download = data.zipname ? `${data.zipname}.zip` : 'captures.zip';
            a.click();
            document.getElementById('status').innerHTML = '작업 완료';
            URL.revokeObjectURL(url);
        } else {
            document.getElementById('status').innerHTML = '오류 발생';
        }
    });
    </script>
</body>
</html>
'''

def process_capture(video_url, interval_seconds):
    output_folder = os.path.join(tempfile.gettempdir(), 'yt_captures')
    os.makedirs(output_folder, exist_ok=True)

    ydl_opts = {'format': 'mp4/best', 'outtmpl': os.path.join(tempfile.gettempdir(), 'temp_video.mp4')}
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([video_url])

    cap = cv2.VideoCapture(os.path.join(tempfile.gettempdir(), 'temp_video.mp4'))
    fps = cap.get(cv2.CAP_PROP_FPS)
    interval_frames = int(fps * interval_seconds)

    count, frame_id = 0, 0
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret: break
        if frame_id % interval_frames == 0:
            cv2.imwrite(os.path.join(output_folder, f'capture_{count * interval_seconds}s.jpg'), frame)
            count += 1
        frame_id += 1
    cap.release()
    os.remove(os.path.join(tempfile.gettempdir(), 'temp_video.mp4'))

    zip_path = os.path.join(tempfile.gettempdir(), 'yt_captures.zip')
    with zipfile.ZipFile(zip_path, 'w') as zf:
        for f in os.listdir(output_folder):
            zf.write(os.path.join(output_folder, f), f)
    return zip_path

@app.route('/capture', methods=['POST'])
def capture():
    data = request.json
    zip_path = process_capture(data['url'], int(data.get('interval', 60)))
    zip_name = data.get('zipname', 'captures')
    return send_file(zip_path, as_attachment=True, download_name=f'{zip_name}.zip')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)