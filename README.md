# GenLayer Spinner

A GenLayer-branded loading spinner, built for the Portal's ["Design the GenLayer
Spinner"](https://genlayer.com) community mission. A 10-second, seamlessly
looping [Lottie](https://airbnb.io/lottie/) animation: the real GenLayer mark
sits still at the center while a Kinetic Cobalt comet-trail ring sweeps around
it, with a thinner secondary ring for depth — the same "static mark, orbiting
comet ring" language used by premium exchange-app loaders (Bybit's loading
state was the named reference point for the motion genre).

![GenLayer Spinner](assets/spinner-artwork.svg)

## What's in this repo

```
assets/
  brand/                        official GenLayer mark SVGs (genlayer.com/brand)
  spinner-artwork.svg           static source artwork (the resting/frame-0 pose)
  genlayer-spinner-light.json   Lottie animation, for light backgrounds
  genlayer-spinner-dark.json    Lottie animation, for dark backgrounds
scripts/
  generate_lottie.py            hand-authors the bodymovin/Lottie JSON
  generate_svg_artwork.py       generates the static SVG from the same geometry
frontend/                       Vite + React + TS demo app and reusable component
```

## Design

- **Brand source**: the real GenLayer mark (from the official brand kit at
  genlayer.com/brand) and the official palette — Kinetic Cobalt `#110FFF`,
  Carbon Void `#070707`, Ceramic Node `#F5F5F5`, Photon `#FFFFFF`, plus the
  functional grays (Chassis `#CACACA`, Asphalt `#606060`).
- **Motion**: the mark stays put (legible at any size, never distorted) while
  a Kinetic Cobalt ring — drawn with a gradient stroke that fades from
  transparent to full opacity along the arc — sweeps around it in a
  continuous rotation. A thinner, slower, counter-rotating secondary ring
  adds depth without competing with the primary read. The mark itself
  breathes very slightly (a 100%→104%→100% scale/opacity pulse) so it feels
  alive without ever morphing the logo's geometry.
- **Loop**: both rings complete a whole number of rotations across the
  10-second cycle, so frame 0 and the final frame are pixel-identical — the
  animation tiles forever with no jump-cut, which is also why it looks
  correct if you stop it and hold on the last frame for a known-duration load.
- **Theming**: shipped as two color variants (`-light.json` mark in Carbon
  Void, `-dark.json` mark in Photon) so it reads cleanly on both backgrounds,
  as the mission brief requires. The ring stays Kinetic Cobalt in both.

## Using the raw Lottie file

Either JSON works with any standard Lottie player (`lottie-web`,
`react-lottie`, native mobile Lottie SDKs, etc.):

```js
import lottie from "lottie-web";
import animationData from "./assets/genlayer-spinner-dark.json";

lottie.loadAnimation({
  container: document.getElementById("spinner"),
  renderer: "svg",
  loop: true,
  autoplay: true,
  animationData,
});
```

## Using the React component

```bash
cd frontend
npm install
npm run dev
```

```tsx
import { GenLayerSpinner } from "./components/GenLayerSpinner";

<GenLayerSpinner size={64} theme="auto" />
```

`GenLayerSpinner` props:

| Prop    | Type                          | Default   | Notes                                                              |
| ------- | ----------------------------- | --------- | ------------------------------------------------------------------- |
| `size`  | `number`                      | `64`      | Rendered square size in px.                                        |
| `theme` | `"light" \| "dark" \| "auto"` | `"auto"`  | `"auto"` follows `prefers-color-scheme`.                           |
| `loop`  | `boolean`                     | `true`    | `false` plays once and holds on the resting frame (10s, one-shot). |
| `label` | `string`                      | `"Loading"` | Accessible label (`role="status"`).                               |

## Regenerating the Lottie/SVG assets

```bash
python3 scripts/generate_lottie.py
python3 scripts/generate_svg_artwork.py
```

Both scripts parse the official mark geometry directly from
`assets/brand/genlayer-mark-*.svg` and hand-author the bodymovin keyframes
(rotation, trim path, gradient stroke) — no design-tool export involved.

## Brand attribution

The GenLayer wordmark and mark are GenLayer's brand assets, used here per the
public brand kit at genlayer.com/brand for this Portal community mission.
