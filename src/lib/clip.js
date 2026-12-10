// Video playback for the packed-alpha clips with hybrid video & image support.
// Autoplay safe, seamless loop dissolves, and responsive WebGL frame upload.

export class Clip {
  constructor({ src, poster, w, h, track, loopFade = 0.55 }) {
    this.w = w;
    this.h = h;
    this.track = track || null;
    this.loopFade = loopFade;
    this.ready = false;
    this.needsUpload = false;
    this._lastTime = -1;

    const v = document.createElement('video');
    v.muted = true;
    v.defaultMuted = true;
    v.loop = true;
    v.playsInline = true;
    v.setAttribute('playsinline', '');
    v.setAttribute('webkit-playsinline', '');
    v.preload = 'auto';
    v.crossOrigin = 'anonymous';
    v.disablePictureInPicture = true;
    v.playbackRate = 1.15;
    if (poster) v.poster = poster;

    // Prioritize manthan_walk if available, else provided sources
    const customWalk = 'public/media/manthan_walk.mp4';
    const sources = [
      { url: customWalk, type: 'video/mp4' },
      ...(src || [])
    ];

    for (const s of sources) {
      const el = document.createElement('source');
      el.src = s.url;
      el.type = s.type;
      v.appendChild(el);
    }
    this.el = v;
    this.duration = 0;

    v.addEventListener('loadedmetadata', () => { this.duration = v.duration; });
    v.addEventListener('canplay', () => { this.ready = true; });
    v.addEventListener('error', (e) => {
      // Fallback silently if custom fails and let next source play
    }, true);

    v.load();
  }

  /** Resolves when there is enough data to start without stalling. */
  whenReady() {
    if (this.el.readyState >= 3) {
      this.ready = true;
      return Promise.resolve(this);
    }
    return new Promise((res) => {
      const done = () => { cleanup(); this.ready = true; res(this); };
      const cleanup = () => {
        this.el.removeEventListener('canplaythrough', done);
        this.el.removeEventListener('canplay', done);
        this.el.removeEventListener('error', done);
      };
      this.el.addEventListener('canplaythrough', done, { once: true });
      this.el.addEventListener('canplay', done, { once: true });
      this.el.addEventListener('error', done, { once: true });
      // Safety timeout after 2.5s so site never hangs
      setTimeout(() => { cleanup(); this.ready = true; res(this); }, 2500);
    });
  }

  async play() {
    try {
      await this.el.play();
      return true;
    } catch {
      return false;
    }
  }

  pause() {
    try {
      this.el.pause();
    } catch {}
  }

  /** True when the decoder has produced a new frame since the last upload. */
  poll() {
    const t = this.el.currentTime;
    if (t !== this._lastTime && this.el.readyState >= 2) {
      this._lastTime = t;
      return true;
    }
    return false;
  }

  /** Subject box for the current frame, from the baked track. */
  box() {
    if (!this.track || !this.track.length) return [0.25, 0.05, 0.75, 0.98];
    const d = this.duration || 1;
    const i = Math.min(this.track.length - 1,
      Math.max(0, Math.floor((this.el.currentTime / d) * this.track.length)));
    return this.track[i];
  }

  /** 0..1 opacity that dips through the loop wrap so the cut is never seen. */
  seamFade() {
    const d = this.duration;
    if (!d || !this.loopFade) return 1;
    const t = this.el.currentTime;
    const f = this.loopFade;
    if (t > d - f) return Math.max(0, (d - t) / f);
    if (t < f) return Math.min(1, t / f);
    return 1;
  }
}
