import React from "react";
import { AbsoluteFill, Audio, Composition, Sequence, cancelRender, continueRender, delayRender, interpolate, registerRoot, staticFile } from "remotion";
import { getAvailableFonts } from "@remotion/google-fonts";
import { Cover, Outro, Section } from "./cards";
import { Explain, Walkthrough } from "./steps";
import { ThemeContext, clamp } from "./marks";

const loadTheFont = async (name) => {
  const font = getAvailableFonts().find((x) => x.fontFamily === name);
  if (!font) throw new Error(`theme.font "${name}" is not a Google font`);
  const mod = await font.load();
  const subsets = ["latin", "latin-ext", "vietnamese"].filter((s) => s in mod.getInfo().unicodeRanges);
  const loaded = mod.loadFont("normal", { weights: ["500", "700", "800"], subsets });
  await loaded.waitUntilDone();
  return loaded.fontFamily;
};

const useFont = (name) => {
  const [family, setFamily] = React.useState(null);
  const [handle] = React.useState(() => delayRender("font"));
  React.useEffect(() => {
    loadTheFont(name).then((f) => { setFamily(f); continueRender(handle); }).catch(cancelRender);
  }, [name, handle]);
  return family;
};

const sequence = ({ video, theme }) => {
  const { timing, fps } = theme;
  const rows = [{ el: <Cover video={video} />, s: timing.intro }];
  let n = 0;
  for (const item of video.items) {
    if (item.part) rows.push({ el: <Section item={item} />, s: timing.section });
    else if (video.type === "explain" || item.kind === "explain") rows.push({ el: <Explain item={item} hasFace={Boolean(video.sources.face)} />, s: item.duration, speech: true });
    else rows.push({ el: <Walkthrough item={item} n={++n} />, s: item.duration });
  }
  rows.push({ el: <Outro video={video} />, s: timing.outro });
  let from = 0;
  for (const r of rows) {
    r.from = from;
    r.len = Math.round(r.s * fps);
    from += r.len;
  }
  return { rows, total: from };
};

const Video = (props) => {
  const { theme } = props;
  const family = useFont(theme.font);
  const { rows, total } = sequence(props);
  const edge = theme.fps / 2;
  // music fades in and out, and stays silent while someone is speaking
  const volume = (f) => rows.filter((r) => r.speech).reduce(
    (v, r) => v * interpolate(f, [r.from - edge, r.from, r.from + r.len, r.from + r.len + edge], [1, 0, 0, 1], clamp),
    theme.music.volume * interpolate(f, [0, 2 * theme.fps, total - 3 * theme.fps, total], [0, 1, 1, 0], clamp),
  );
  if (!family) return null;
  return (
    <ThemeContext.Provider value={theme}>
      <AbsoluteFill style={{ fontFamily: family }}>
        {rows.map((r, i) => <Sequence key={i} from={r.from} durationInFrames={r.len}>{r.el}</Sequence>)}
        <Audio src={staticFile("bg.wav")} volume={volume} />
      </AbsoluteFill>
    </ThemeContext.Provider>
  );
};

const Root = () => (
  <Composition
    id="video" component={Video} width={1920} height={1080} fps={30} durationInFrames={30}
    defaultProps={{ video: null, theme: null }}
    calculateMetadata={({ props }) => ({ durationInFrames: sequence(props).total, fps: props.theme.fps })}
  />
);

registerRoot(Root);
