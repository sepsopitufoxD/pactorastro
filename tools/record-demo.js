(() => {
  const startButton = document.querySelector("#start");
  const stopButton = document.querySelector("#stop");
  const status = document.querySelector("#status");
  const timer = document.querySelector("#timer");
  const result = document.querySelector("#result");

  if (!startButton || !stopButton || !status || !timer || !result) return;

  const formatDuration = (milliseconds) => {
    const seconds = Math.floor(milliseconds / 1000);
    const minutesPart = String(Math.floor(seconds / 60)).padStart(2, "0");
    const secondsPart = String(seconds % 60).padStart(2, "0");
    return minutesPart + ":" + secondsPart;
  };

  let stream;
  let recorder;
  let chunks = [];
  let startedAt = 0;
  let timerId;

  function resetControls() {
    clearInterval(timerId);
    startButton.disabled = false;
    stopButton.disabled = true;
    stream?.getTracks().forEach((track) => track.stop());
    stream = undefined;
  }

  async function startCapture() {
    if (!navigator.mediaDevices?.getDisplayMedia || !window.MediaRecorder) {
      status.textContent = "Este navegador no admite la captura de pantalla.";
      return;
    }

    try {
      stream = await navigator.mediaDevices.getDisplayMedia({
        video: { frameRate: { ideal: 15, max: 20 } },
        audio: false,
      });

      const mimeType = [
        "video/webm;codecs=vp9",
        "video/webm;codecs=vp8",
        "video/webm",
      ].find((candidate) => MediaRecorder.isTypeSupported(candidate));
      const options = { videoBitsPerSecond: 1800000 };
      if (mimeType) options.mimeType = mimeType;

      recorder = new MediaRecorder(stream, options);
      chunks = [];
      recorder.addEventListener("dataavailable", (event) => {
        if (event.data.size > 0) chunks.push(event.data);
      });
      recorder.addEventListener("stop", () => {
        const file = new Blob(chunks, {
          type: recorder.mimeType || "video/webm",
        });
        const downloadUrl = URL.createObjectURL(file);
        const downloadLink = document.createElement("a");
        downloadLink.href = downloadUrl;
        downloadLink.download = "PactoRastro-ASI-One-demo.webm";
        downloadLink.textContent =
          "Descargar video (" + (file.size / 1048576).toFixed(1) + " MB)";
        result.replaceChildren(downloadLink);
        status.textContent =
          "Captura terminada. El archivo todavía no se ha enviado al concurso.";
        resetControls();
      }, { once: true });

      recorder.start(1000);
      startedAt = Date.now();
      timerId = setInterval(() => {
        timer.textContent = formatDuration(Date.now() - startedAt);
      }, 250);
      startButton.disabled = true;
      stopButton.disabled = false;
      status.textContent = "Grabando la pestaña que elegiste.";

      stream.getVideoTracks()[0]?.addEventListener("ended", () => {
        if (recorder?.state === "recording") recorder.stop();
      }, { once: true });
    } catch (error) {
      status.textContent = "No se pudo iniciar la captura: " + error.message;
      resetControls();
    }
  }

  function stopCapture() {
    timer.textContent = formatDuration(Date.now() - startedAt);
    if (recorder?.state === "recording") {
      recorder.stop();
      return;
    }
    resetControls();
  }

  startButton.addEventListener("click", startCapture);
  stopButton.addEventListener("click", stopCapture);
})();
