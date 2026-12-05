import React from "react";
import { AbsoluteFill, useCurrentFrame, useVideoConfig } from "remotion";
import { Pill, Pointer, out, tween, useTheme } from "./marks";

const Orb = ({ x, y, r, color, f, phase, ring }) => (
  <div style={{
    position: "absolute", left: x - r + Math.sin(f / 38 + phase) * 46, top: y - r + Math.cos(f / 47 + phase) * 38,
    width: r * 2, height: r * 2, borderRadius: "50%", filter: `blur(${ring ? 22 : 70}px)`,
    background: ring ? "transparent" : color, border: ring ? `${r / 5}px solid ${color}` : "none",
  }} />
);

// words rise in one after another; words listed in `mark` get the highlight
const Words = ({ text, mark = [], f, delay, size, color, markStyle }) => (
  <div style={{ display: "flex", flexWrap: "wrap", justifyContent: "center", columnGap: size * 0.26, rowGap: size * 0.12, fontSize: size, fontWeight: 800, lineHeight: 1.14, letterSpacing: -size * 0.025, color }}>
    {text.split(" ").map((w, i) => {
      const k = tween(f, delay + i * 3, delay + i * 3 + 14, 0, 1, out);
      return <span key={i} style={{ opacity: k, translate: `0px ${(1 - k) * 44}px`, ...(mark.includes(w) ? markStyle : null) }}>{w}</span>;
    })}
  </div>
);

const Cursor = ({ x, y, label, f, delay }) => {
  const k = tween(f, delay, delay + 24, 0, 1, out);
  return (
    <div style={{ position: "absolute", left: x + (1 - k) * 220, top: y + (1 - k) * 160 + Math.sin(f / 14) * 6, opacity: k }}>
      <Pointer size={64} />
      <Pill style={{ left: 50, top: 52 }}>{label}</Pill>
    </div>
  );
};

const useFade = () => {
  const f = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  return [f, Math.min(tween(f, 0, 6), tween(f, durationInFrames - 8, durationInFrames, 1, 0))];
};

const Dark = ({ children, f, opacity }) => {
  const { colors } = useTheme();
  return (
    <AbsoluteFill style={{ background: colors.dark, overflow: "hidden", opacity }}>
      <Orb f={f} x={230} y={170} r={330} color={`${colors.indigo}CC`} phase={0} />
      <Orb f={f} x={1760} y={940} r={290} color={`${colors.lime}88`} phase={2} />
      <Orb f={f} x={1640} y={140} r={170} color={`${colors.lime}AA`} phase={4} ring />
      <Orb f={f} x={240} y={940} r={130} color={`${colors.lavender}99`} phase={1} ring />
      {children}
    </AbsoluteFill>
  );
};

const centred = { alignItems: "center", justifyContent: "center", textAlign: "center" };

export const Cover = ({ video }) => {
  const [f, opacity] = useFade();
  const { colors, cursorLabels } = useTheme();
  return (
    <Dark f={f} opacity={opacity}>
      <AbsoluteFill style={{ ...centred, gap: 48, padding: "0 190px" }}>
        {video.kicker ? <div style={{ opacity: tween(f, 2, 14), color: colors.lime, border: `2px solid ${colors.lime}`, borderRadius: 999, padding: "10px 30px", fontSize: 30, fontWeight: 800, letterSpacing: 4, textTransform: "uppercase" }}>{video.kicker}</div> : null}
        <Words f={f} delay={6} size={112} color="white" text={video.title} mark={video.highlight} markStyle={{ color: colors.lime }} />
        {video.subtitle ? <div style={{ opacity: tween(f, 36, 52), color: colors.soft, fontSize: 40, fontWeight: 500 }}>{video.subtitle}</div> : null}
      </AbsoluteFill>
      <Cursor f={f} delay={34} x={1420} y={690} label={cursorLabels.cover} />
    </Dark>
  );
};

export const Section = ({ item }) => {
  const [f, opacity] = useFade();
  const { colors } = useTheme();
  return (
    <AbsoluteFill style={{ background: `radial-gradient(circle at ${30 + f / 6}% 15%, ${colors.sectionLight} 0%, ${colors.sectionMid} 45%, ${colors.lime} 100%)`, overflow: "hidden", opacity }}>
      <Orb f={f * 1.5} x={1650} y={880} r={300} color={`${colors.lavender}AA`} phase={1} />
      <Orb f={f * 1.5} x={220} y={230} r={150} color="#FFFFFFCC" phase={3} ring />
      <div style={{ position: "absolute", right: 90, top: -90, fontSize: 620, fontWeight: 800, color: `${colors.ink}12`, scale: String(tween(f, 0, 40, 1.12, 1)) }}>{item.number}</div>
      <AbsoluteFill style={{ ...centred, gap: 44, padding: "0 200px" }}>
        <div style={{ opacity: tween(f, 2, 12), background: colors.ink, color: colors.lime, borderRadius: 999, padding: "12px 32px", fontSize: 30, fontWeight: 800, letterSpacing: 4 }}>PART {item.number} OF {item.of}</div>
        <Words f={f} delay={6} size={128} color={colors.ink} text={item.part} />
        <div style={{ display: "flex", gap: 16 }}>
          {Array.from({ length: item.of }, (_, i) => i + 1).map((n) => <div key={n} style={{ width: n === item.number ? tween(f, 10, 30, 36, 120) : 36, height: 14, borderRadius: 7, background: n <= item.number ? colors.ink : `${colors.ink}33` }} />)}
        </div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

export const Outro = ({ video }) => {
  const [f, opacity] = useFade();
  const { colors, cursorLabels } = useTheme();
  return (
    <Dark f={f} opacity={opacity}>
      <AbsoluteFill style={{ ...centred, gap: 22, padding: "0 200px" }}>
        <div style={{ marginBottom: 32 }}>
          <Words f={f} delay={4} size={124} color="white" text={video.outro.title} mark={video.outro.highlight} markStyle={{ background: colors.lime, color: colors.ink, borderRadius: 22, padding: "0 26px" }} />
        </div>
        {(video.outro.lines || []).map((line, i) => (
          <div key={line} style={{ opacity: tween(f, 30 + i * 16, 46 + i * 16), color: colors.soft, fontSize: 42, fontWeight: 500, background: "#FFFFFF14", border: "1px solid #FFFFFF26", borderRadius: 22, padding: "18px 38px" }}>{line}</div>
        ))}
      </AbsoluteFill>
      <Cursor f={f} delay={44} x={1440} y={250} label={cursorLabels.outro} />
    </Dark>
  );
};
