document.getElementById('start').addEventListener('click', async () => {
  const interval = parseInt(document.getElementById('interval').value) || 60;
  const speed = parseFloat(document.getElementById('speed').value) || 1;
  const folder = document.getElementById('folder').value || 'default';
  
  const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });
  
  chrome.scripting.executeScript({
    target: { tabId: tab.id },
    func: startCapture,
    args: [interval, speed, folder]
  });
});

function startCapture(interval, speed, folder) {
  const video = document.querySelector('video');
  if (!video) {
    alert('YouTube 영상을 찾을 수 없습니다');
    return;
  }
  
  video.playbackRate = speed;
  
  let count = 0;
  const intervalMs = interval * 1000;
  
  const canvas = document.createElement('canvas');
  
  setInterval(() => {
    if (video.paused || video.ended) return;
    
    canvas.width = video.videoWidth;
    canvas.height = video.videoHeight;
    const ctx = canvas.getContext('2d');
    ctx.drawImage(video, 0, 0, canvas.width, canvas.height);
    
    canvas.toBlob(blob => {
      const url = URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = `capture_${count * interval}s.jpg`;
      a.click();
      URL.revokeObjectURL(url);
    });
    
    count++;
  }, intervalMs);
}