import React from "react";
import { AbsoluteFill, OffthreadVideo, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { Mark, camera, tween, useTheme } from "./marks";

// the source frame under the zoom camera, with its labels drawn on top
const Screen = ({ item, box, muted, t }) => {
  const cam = camera(item.zoom || [], t, box.w / 1920);
  const marks = item.marks || [];
  return (
    <div style={{ position: "absolute", top: 0, left: box.left, width: box.w, height: box.h, overflow: "hidden" }}>
      <div style={{ position: "absolute", width: 1920, height: 1080, transformOrigin: "0 0", transform: `scale(${cam.s}) translate(${-cam.left}px, ${-cam.top}px)` }}>
        <OffthreadVideo muted={muted} src={staticFile(`${item.id}.mp4`)} style={{ width: 1920, height: 1080 }} />
      </div>
      {marks.map((m, i) => <Mark key={i} mark={m} next={marks[i + 1]} t={t} cam={cam} box={box} />)}
    </div>
  );
};

const useStep = () => {
  const f = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  return [f / fps, Math.min(tween(f, 0, 8), tween(f, durationInFrames - 8, durationInFrames, 1, 0))];
};

const WALK = { w: 1696, h: 954, left: 112 };

export const Walkthrough = ({ item, n }) => {
  const [t, opacity] = useStep();
  const { colors } = useTheme();
  return (
    <AbsoluteFill style={{ background: colors.ink }}>
      <AbsoluteFill style={{ opacity }}>
        <Screen item={item} box={WALK} muted t={t} />
        <div style={{ position: "absolute", top: WALK.h, left: WALK.left, width: WALK.w, height: 1080 - WALK.h, display: "flex", alignItems: "center", gap: 26 }}>
          <div style={{ background: colors.lime, color: colors.ink, fontSize: 34, fontWeight: 800, width: 68, height: 68, borderRadius: 34, display: "flex", alignItems: "center", justifyContent: "center", flex: "none" }}>{n}</div>
          <div style={{ color: "white", fontSize: 44, fontWeight: 700 }}>{item.caption}</div>
        </div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

const FULL = { w: 1920, h: 1080, left: 0 };

export const Explain = ({ item, hasFace }) => {
  const [t, opacity] = useStep();
  const { colors, face } = useTheme();
  const corner = item.face || face.corner;
  const show = hasFace && corner !== "none";
  const where = { [corner[0] === "t" ? "top" : "bottom"]: face.margin, [corner[1] === "l" ? "left" : "right"]: face.margin };
  return (
    <AbsoluteFill style={{ background: colors.ink }}>
      <AbsoluteFill style={{ opacity }}>
        <Screen item={item} box={FULL} muted={false} t={t} />
        {show ? (
          <div style={{ position: "absolute", ...where, width: face.size, height: face.size, borderRadius: face.radius, overflow: "hidden", border: `${face.border}px solid ${colors.lime}`, boxShadow: "0 12px 32px rgba(10,8,40,.4)" }}>
            <OffthreadVideo muted src={staticFile(`${item.id}_face.mp4`)} style={{ width: "100%", height: "100%", objectFit: "cover" }} />
          </div>
        ) : null}
        {item.caption ? (
          <div style={{ position: "absolute", bottom: face.margin, [corner === "bl" ? "right" : "left"]: face.margin, background: colors.ink, color: "white", borderRadius: 18, padding: "16px 30px", fontSize: 38, fontWeight: 700, maxWidth: 1920 - face.size - face.margin * 4 }}>{item.caption}</div>
        ) : null}
      </AbsoluteFill>
    </AbsoluteFill>
  );
};
