import React from "react";
import { Easing, interpolate } from "remotion";

export const ease = Easing.bezier(0.45, 0, 0.2, 1);
export const out = Easing.bezier(0.16, 1, 0.3, 1);
export const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" };
export const tween = (v, a, b, from = 0, to = 1, easing = ease) => interpolate(v, [a, b], [from, to], { ...clamp, easing });
export const ThemeContext = React.createContext(null);
export const useTheme = () => React.useContext(ThemeContext);

// camera: [start, end, zoom, focusX, focusY] windows, in clip seconds and source pixels
export const camera = (windows, t, fit) => {
  const keys = [[0, 1, 960, 540]];
  const push = (at, z, x, y) => keys.push([Math.max(at, keys[keys.length - 1][0] + 0.01), z, x, y]);
  windows.forEach(([a, b, z, x, y], i) => {
    const prev = windows[i - 1];
    const next = windows[i + 1];
    if (!prev || a - prev[1] > 0.9) push(a - 0.3, 1, 960, 540);
    push(a + 0.35, z, x, y);
    push(b - 0.2, z, x, y);
    if (!next || next[0] - b > 0.9) push(b + 0.35, 1, 960, 540);
  });
  let i = 0;
  while (i < keys.length - 2 && t > keys[i + 1][0]) i++;
  const p = keys[i], q = keys[i + 1] || p;
  const k = q === p ? 0 : tween(t, p[0], q[0]);
  const mix = (n) => p[n] + (q[n] - p[n]) * k;
  const z = mix(1);
  const x = Math.min(Math.max(mix(2), 960 / z), 1920 - 960 / z);
  const y = Math.min(Math.max(mix(3), 540 / z), 1080 - 540 / z);
  return { s: fit * z, left: x - 960 / z, top: y - 540 / z };
};

export const Pointer = ({ size = 44 }) => {
  const { colors } = useTheme();
  return (
    <svg width={size} height={size} viewBox="0 0 24 24" style={{ display: "block", filter: "drop-shadow(0 4px 8px rgba(0,0,0,.35))" }}>
      <path d="M4 2 L20 11 L12.5 13 L9 20 Z" fill={colors.lime} stroke={colors.ink} strokeWidth="1.4" strokeLinejoin="round" />
    </svg>
  );
};

export const Pill = ({ children, style }) => {
  const { colors } = useTheme();
  return <div style={{ position: "absolute", background: colors.lime, color: colors.ink, fontSize: 32, fontWeight: 800, padding: "10px 22px", borderRadius: 999, whiteSpace: "nowrap", boxShadow: "0 8px 24px rgba(10,8,40,.35)", ...style }}>{children}</div>;
};

// keeps a label of roughly this width inside the video box
const place = (box, x, y, label) => {
  const w = label.length * 17.5 + 44;
  return { left: Math.min(Math.max(x - w / 2, 14), box.w - w - 14), top: Math.min(Math.max(y, 14), box.h - 74) };
};

export const Mark = ({ mark, next, t, cam, box }) => {
  const { colors } = useTheme();
  const at = (x, y) => [(x - cam.left) * cam.s, (y - cam.top) * cam.s];
  const [kind, start] = mark;
  // a click label leaves before the next mark arrives
  const dur = kind === "click" ? Math.min(1.5, next ? next[1] - start - 0.3 : 1.5) : mark[2];
  if (t < start - 0.35 || t > start + dur) return null;
  const opacity = Math.min(tween(t, start - 0.35, start - 0.1), tween(t, start + dur - 0.25, start + dur, 1, 0));
  if (kind === "click") {
    const [, , x, y, label] = mark;
    const [sx, sy] = at(x, y);
    const glide = tween(t, start - 0.35, start, 1, 0);
    const ripple = (delay) => {
      if (t < start + delay) return null;
      const k = tween(t, start + delay, start + delay + 0.6, 0, 1, Easing.out(Easing.cubic));
      const r = 14 + 52 * k;
      return <div style={{ position: "absolute", left: sx - r, top: sy - r, width: r * 2, height: r * 2, borderRadius: "50%", border: `6px solid ${colors.lime}`, boxShadow: `0 0 0 2px ${colors.ink}`, opacity: 1 - k }} />;
    };
    const press = t > start && t < start + 0.18 ? 0.82 : 1;
    return (
      <div style={{ opacity }}>
        {ripple(0)}
        {ripple(0.22)}
        <div style={{ position: "absolute", left: sx - 8 + glide * 70, top: sy - 4 + glide * 55, scale: String(press) }}><Pointer size={52} /></div>
        <Pill style={place(box, sx, sy > box.h - 190 ? sy - 118 : sy + 66, label)}>{label}</Pill>
      </div>
    );
  }
  if (kind === "box") {
    const [, , , x, y, w, h, label] = mark;
    const [sx, sy] = at(x, y);
    const bw = w * cam.s, bh = h * cam.s;
    const pulse = 6 + 3 * Math.sin((t - start) * 7);
    return (
      <div style={{ opacity }}>
        <div style={{ position: "absolute", left: sx - 8, top: sy - 8, width: bw + 16, height: bh + 16, borderRadius: 14, border: `5px solid ${colors.indigo}`, boxShadow: `0 0 0 ${pulse}px ${colors.lime}99` }} />
        <Pill style={place(box, sx + bw / 2, sy > 110 ? sy - 86 : sy + bh + 28, label)}>{label}</Pill>
      </div>
    );
  }
  // "type" and "tag": a labelled spot
  const [, , , x, y, label] = mark;
  const [sx, sy] = at(x, y);
  const above = kind === "type" ? sy - 110 : sy;
  return (
    <div style={{ opacity, translate: `0px ${Math.sin((t - start) * 4) * 4}px` }}>
      {kind === "tag" ? <div style={{ position: "absolute", left: sx - 36, top: above - 34 }}><Pointer size={40} /></div> : null}
      <Pill style={{ ...place(box, sx, above, label), ...(kind === "type" ? { background: colors.indigo, color: "white" } : null) }}>
        {kind === "type" ? "⌨  " : ""}{label}
      </Pill>
    </div>
  );
};
