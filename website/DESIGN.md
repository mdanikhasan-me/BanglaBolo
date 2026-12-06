# BanglaBolo website

The red-room design uses warm ivory, cherry red and dark plum. The wide terminal is the only layered interface: its title bar has red, yellow and green controls, the example selector has previous and next actions, and the input and output sit side by side on desktop. The red stage uses a lightweight vector illustration, not a wallpaper or a continuously rendered effect. Text remains selectable. On mobile the transcript stacks, and the page itself always scrolls normally.

Taste, Impeccable, Unslop (Damir Sokolovsky, CC BY 4.0), Open Design, Humanizer 4.0.0, BanglaBolo, SEO Audit, Vercel Web Interface Guidelines and Logo Design were consulted. The browser suite checks the viewport, fixed geometry, text fit, wheel events, navigation and clipboard. Design audit workflows execute the actual Taste gate, Impeccable detector and SVG audit; report their results separately from functional tests. The previous audit did not pass. The 95/100 benchmark is maintainer-reported; its methodology remains unpublished.


## Film presentation

The original film uses near-black, warm ivory and crimson. The hero now uses those colors rather than a separate pale card. The film remains uncropped. A narrow matte follows the colors sampled from its edges at four samples per second, with no runtime canvas or shader. The video plays once when visible unless reduced motion or data saving is enabled. Play, pause, seek and full-screen controls sit beneath the image. It pauses outside the viewport. The terminal remains in its own section.

The README still uses the unchanged repository GIF. The site generates an H.264 video from that GIF with scene-cut-aware motion interpolation at 30 fps. Interpolation cannot restore the original 60 fps frames, resolution or audio. If the original MP4 is present under assets, the build uses it instead. The site never changes the downloadable skill package.

Polish pass: Open Design anti-slop rules, Impeccable polish and animation guidance, Unslop by Damir Sokolovsky (CC BY 4.0), Taste and Humanizer 4.0.0. The visual audit and functional checks are separate.


## Ambient film refinement

References: [Raycast](https://www.raycast.com/) for restrained red illumination and product hierarchy; [Teenage Engineering OP–XY](https://teenage.engineering/products/op-xy) for precise software-like presentation; [FutureDeluxe for Nothing](https://futuredeluxe.com/work/nothing-a) for a consistent visual world across film and page. Firecrawl and TinyFish were used to find and inspect references. No third-party artwork, source code or branding is copied.

The full hero, including the header, shares one ambient field. Two static gradient planes crossfade their opacity as sampled scene colors change. Four Bengali text elements drift with transform animation only during visible playback. No scroll interception, canvas pixel readback, WebGL, per-frame blur or animation library. The text area has a dark contrast veil. Reduced-motion and data-saving preferences suppress autoplay. The video uses a quality-first H.264 encode with a VP9 fallback; the original MP4 is used directly if supplied in assets. Source GIF resolution and missing audio cannot be restored. The GIF in the public repository remains available, and download controls are hidden as a convenience rather than a security measure. The README and skill archive are unchanged.

Applied Impeccable polish/animate, Open Design anti-slop rules, Unslop (Damir Sokolovsky, CC BY 4.0), and Humanizer 4.0.0. The actual browser and audit results must be reported separately.


## Source fidelity and typography

The three Bengali words কথা, ভাষা, ভঙ্গি form a deliberate left-column typographic study rather than floating around the video. They sit in the hero flow below navigation and above the headline. No edge masking, blur or opacity is applied to the film. The ambient layers remain separate. The build looks for assets/banglabolo-noir.mp4 (original preferred) or assets/banglabolo-film.mp4 and remuxes its video/audio streams without re-encoding. The actual input dimensions and frame rate are validated and printed. A compatible WebM fallback remains available. Sound is user-enabled only when the source has audio. The existing GIF fallback cannot reproduce missing master details.


## Stable ambient illumination

The earlier alternation of two fading gradients could visibly dim between scenes. The new effect maintains a permanent red light bed and three fixed color fields. Their opacity follows a full-frame, offline-sampled luminance and chroma envelope with a nine-sample temporal filter and a capped change rate. The only animated property is layer opacity; the video receives no mask or filter. The backdrop remains behind a readability veil. This deliberately smooths very brief white flashes rather than matching their brightness exactly.


## Quiet hero and reading-focused comparison

Remove fake commands, locale and example counters, decorative indicator dots, and redundant terminal status bar. Keep macOS-inspired window controls and the actual example selector, stable before/after panes, replay and copy. English labels use the same sans-serif family as the rest of the site. Seven restrained, asymmetrically placed Bengali elements form a deterministic background composition with CSS perspective. No glyphs overlay the film or copy. Ambient light is deliberately muted and has a user-accessible off switch; reduced motion defaults it off. Source fidelity remains the original-MP4-first remux path. No new animation dependencies.


## Crimson editorial system

Research: [Outfit](https://www.awwwards.com/sites/outfit) (Awwwards SOTD; Firecrawl extracted vivid red #FF0001, light #EDE4DD, playful high-energy identity), [Nothin'](https://www.awwwards.com/sites/nothin) (Awwwards SOTD; strong restrained typography, monochrome foundation). These are principles, not copied layouts or assets. The reference captures returned screenshot URLs, not directly inspected pixels. The previous actual BanglaBolo browser screenshots were reviewed at 1440px, including dark and light scenes. They show a mostly charcoal page with a stretched comparison. The new design uses crimson as a major field, neutral type and a dark film stage. The red field is constant, independent from the ambient switch. Ambient is bounded, localized and slow. The comparison window is capped at 1100px with increased height. The source fallback repeats frames instead of motion-compensating letters; this is not restoration of original quality. The original master remains absent from GitHub. No template assets copied. Relevant Superpowers planning, review reception, debugging, verification and TDD guidance consulted, with automated checks added; local red-green execution was not available. Open Design, Impeccable, Unslop (Damir Sokolovsky, CC BY 4.0), Taste, Humanizer and BanglaBolo guidance consulted. 


## Playback reliability and search discovery

Public media range requests returned 206 for both formats. Independent live browser playback advanced from 4.5 to 10.8 seconds; the reported local stall was not reproduced. Content-addressed media filenames, bounded buffering recovery, format fallback, and visible status are added to reduce stale cache and unresponsive controls. The 768×432 GIF-derived source is not the original master. Red remains a dominant field; decorative Bengali lettering receives stronger contrast on both sides. Four static, linked guides cover distinct search intents. No fabricated ratings or keyword stuffing. Root-origin robots and Search Console ownership are external constraints. Google Search Central guidance: https://developers.google.com/search/docs/fundamentals/seo-starter-guide and https://developers.google.com/search/docs/fundamentals/ai-optimization-guide.
