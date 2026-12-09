#!/usr/bin/env python3
"""Builds index.html for the portfolio. Edit the data below, then run: python3 build.py"""
from html import escape as e
from pathlib import Path

GH = "https://github.com/Kiptoo-Deus"

# ---------------------------------------------------------------- products
PRODUCTS = [
    dict(name="SpatialEQ", tag="Released · Free · Open source", img="img/spatialeq.jpg",
         text="System-wide parametric EQ and spatial audio with an interactive 3D interface. "
              "Runs as a standalone app on macOS, Windows and Android, and as a VST3/AU plug-in. "
              "One branded installer per platform covers the app and every plug-in format.",
         stack="C++ · Core Audio · WASAPI · Svelte UI in WebView · Swift · Kotlin",
         links=[("Download v1.2.0", f"{GH}/SpatialEQ/releases/tag/v1.2.0"),
                ("Source", f"{GH}/SpatialEQ"),
                ("Review by The Audio Steward", "https://www.youtube.com/watch?v=I3ssPUJ-lQU")]),
    dict(name="Patch Bay Router", tag="Open source · MIT", img="img/patchbay-hero.jpg",
         text="Six effect modules (filter, saturator, delay, pitch, gate, reverb) in a wooden rack, "
              "wired with patch cables you drag in the UI. Cables are routed with lock-free union-find "
              "nets; any backward cable becomes a DC-blocked, limited feedback path. The UI is rendered "
              "from a Blender model I built.",
         stack="C++ · VST3 SDK · VSTGUI · Audio Unit · Blender/Python",
         links=[("Source", f"{GH}/patch-bay-router")]),
    dict(name="Mawimbi", tag="Coming soon", img="img/mawimbi.jpg",
         text="A vintage radio as an effect: tune the dial between stations and the signal drifts, "
              "fades, whistles and breaks up, with AM, SW and FM modes and 40 presets. "
              "Universal macOS installer, Moonbase licensing with trials.",
         stack="C++ · VST3 · Audio Unit · VSTGUI · moonbase-cpp · Blender",
         links=[("savannahdsp.com", "https://savannahdsp.com/mawimbi")]),
    dict(name="Mwangwi", tag="Coming soon", img="img/mwangwi.jpg",
         text="Mwangwi means echo in Swahili. A delay pedal with Time, Feedback, Mix and Tone, "
              "tap tempo and bypass footswitches. The plug-in UI is the 3D pedal itself, "
              "pre-rendered frame by frame so it looks exactly like the model.",
         stack="C++ · VST3 · Audio Unit · VSTGUI · Blender",
         links=[("savannahdsp.com", "https://savannahdsp.com/mwangwi")]),
]

# ---------------------------------------------------------------- commercial plug-ins for other companies
CLIENT = [
    dict(name="Vulture Limiter", tag="Terror Audio · Lead developer", img="img/vulture.jpg", fit=True,
         text="A loudness plug-in that pushes up to +24 dB of gain into a tanh saturation stage with a hard "
              "ceiling at 0 dBFS, so it limits and colours at the same time. Both controls are smoothed per sample "
              "to avoid zipper noise. I also built its licence-key and trial system, a separate licence generator "
              "app, and automated Windows and macOS builds.",
         stack="C++ · JUCE · VST3 · Audio Unit · GitHub Actions",
         links=[("Terror Audio", "https://www.terroraudio.com/")]),
    dict(name="The Great British Spring", tag="Audiopunks · Released 2024", img="img/gbs.jpg",
         text="A true-stereo spring reverb plug-in modelled on a pair of 1980s Accutronics spring tanks, "
              "with pre-delay, reverb time and filters added on top of the original hardware. "
              "Sold commercially in AU, VST3 and AAX for macOS and Windows, and endorsed by mix engineers "
              "Tchad Blake and Chris Coady.",
         stack="C++ · AU · VST3 · AAX · macOS · Windows",
         links=[("Product page", "https://audiopunks.com/plugins/the-great-british-spring")]),
]

# ---------------------------------------------------------------- open source (from gh, 2026-12-09)
MERGED = [
    ("microsoft/vcpkg", [
        (53998, "[libnatpmp] Add new port"), (54083, "[cimg] Fix SHA512 of source archive"),
        (54127, "[vcpkg-make] Use an iOS host triplet to enable cross builds"),
        (54158, "[simdutf] Update to 9.2.1"), (54159, "[tesseract] Update to 5.5.3"),
        (54179, "[poco] Update to 1.15.4"), (54199, "[openssl] Update to 3.6.5"),
        (54304, "[spout2] Note that SpoutDX requires the dx feature"),
        (54313, "[openjph] Work around MSVC x86 internal compiler error"),
        (54347, "[vst3sdk] Update to 3.8.1"), (54355, "[intelrdfpmathlib] Update to 20U5"),
        (54375, "[openblas] Update to 0.3.34"), (54415, "[scintilla] Update to 5.6.7"),
        (54419, "[libid3tag] Update to 0.16.4"),
        (54740, "[kcoreaddons] Fix debug QML plugin objects path on static triplets")]),
    ("microsoft/vcpkg-tool", [(2153, "x-add-version --overwrite-version: update the version scheme")]),
    ("microsoft/DirectX-Headers", [
        (279, "D3DX12GetCopyableFootprints: reject subresource index equal to the count"),
        (280, "d3d12: declare D3D12_RT_FORMAT_ARRAY with a typedef")]),
    ("microsoft/DirectXMath", [
        (347, "Fix GCC -Wpedantic and -Wunused-but-set-variable warnings"),
        (348, "Fix SHMath CMake build on non-Windows platforms")]),
    ("microsoft/DirectXMesh", [
        (324, "WaveFrontReader: handle MTL xyz and spectral colors and 'd -halo'"),
        (329, "WaveFrontReader: read per-vertex colors from 'v x y z r g b'")]),
    ("microsoft/SEAL", [(763, "Accept Microsoft GSL 5 when using an installed GSL")]),
    ("microsoft/ebpf-for-windows", [(5609, "Fix off-by-one in ebpf_result_to_ntstatus bounds check")]),
    ("canonical/multipass", [
        (5354, "[daemon] Use the C locale for runtime info probes"),
        (5355, "[cli] Reject zone indices too large for an int")]),
    ("canonical/mir", [
        (5345, "Use Rectangle::centre() for rectangle midpoints"),
        (5346, "Add a std::formatter for std::exception")]),
    ("kfrlib/kfr", [(279, "Fix countr_zero for 64-bit values on 32-bit MSVC targets")]),
    ("aous72/OpenJPH", [(395, "Work around MSVC x86 internal compiler error in the AVX2 encoder")]),
]
OPEN = [
    ("microsoft/msquic", [
        (6332, "Avoid dual-mode ephemeral ports already used by IPv4 sockets on macOS"),
        (6340, "Stop requested max ACK delay from growing on each ACK_FREQUENCY exchange"),
        (6417, "Reset connection flow control accounting when 0-RTT is rejected"),
        (6421, "Close kqueue sockets before CxPlatSocketDelete returns"),
        (6488, "Free the retired chunk in QuicRecvBufferResetRead")]),
    ("microsoft/DirectXShaderCompiler", [
        (8980, "Fix constant folding of frac for negative values"),
        (8988, "Convert matrix out/inout arguments with a matrix cast"),
        (8989, "Make conditional operators on objects rvalues")]),
    ("microsoft/DirectXTex", [(746, "Implement FlipRotate without WIC for non-Windows platforms")]),
    ("microsoft/onnxruntime", [(33302, "Accept an installed Microsoft.GSL 5")]),
    ("microsoft/vcpkg", [
        (54133, "[libkml] Fix C++20 builds against intrusive_ptr of incomplete types"),
        (54157, "[kfr] Update to 7.1.0"), (54200, "[raylib] Export link dependencies of the static library"),
        (54418, "[ms-gsl] Update to 5.0.1"), (54129, "[liblemon] Update to 2020-07-29")]),
    ("ARM-software/CMSIS-DSP", [(353, "Add arm_cmplx_mult_real_f64")]),
    ("OpenMathLib/OpenBLAS", [(6114, "Fix ARMV9SME kernel selection in CMake cross builds")]),
    ("libkml/libkml", [(284, "Fix C++20 builds: declare intrusive_ptr hooks next to the smart pointers")]),
]

# ---------------------------------------------------------------- own projects
# (category, name, description, stack, url or None for private)
PROJECTS = [
    ("Audio & DSP", "aec-library", "Real-time acoustic echo cancellation for VoIP: NLMS with fixed-point support, "
     "double-talk detection, up to 8 channels, GoogleTest suites, a benchmark harness and an Android JNI binding. 29 stars.",
     "C++17 · CMake · JNI", f"{GH}/aec-library"),
    ("Audio & DSP", "ESP32-S3 voice firmware", "About 6,200 lines of firmware for the ESP32-S3 Korvo-2 board: echo cancellation task, "
     "platform abstraction layer, safety monitor, config manager, metrics, CLI and HTTP server.",
     "C · C++ · ESP-IDF", None),
    ("Audio & DSP", "Noise suppressor SDK", "Three real-time noise suppression strategies (spectral subtraction, decision-directed Wiener, "
     "a trained GRU network) measured on a held-out test set. The GRU is the only one that improves intelligibility "
     "(+0.020 STOI, +0.285 PESQ) and runs at 2.8% CPU on an Android phone.",
     "C++ · Python · Android NDK", None),
    ("Audio & DSP", "NeuralEcho", "Hybrid echo cancellation research platform: a SIMD-accelerated NLMS pre-filter in C++20 "
     "plus a convolutional-recurrent residual echo suppressor through ONNX Runtime from Rust.",
     "C++20 · Rust · ONNX Runtime", f"{GH}/NeuralEcho"),
    ("Audio & DSP", "Chimera Engine", "An element-based sample instrument plug-in inspired by workstation keyboards: layered elements, "
     "multisample zones, envelopes, LFOs, filters, modulation and effects.",
     "C++20 · JUCE · CMake", f"{GH}/ChimeraEngine"),
    ("Audio & DSP", "AuraTuner", "Guitar and bass tuner with a shared C++ DSP core (harmonic product spectrum fused with "
     "autocorrelation for octave disambiguation) and a native Android app.",
     "C++ · KissFFT · Kotlin · Jetpack Compose", f"{GH}/AuraTuner"),
    ("Audio & DSP", "Sentinel Audio", "Automatic feedback suppression for live sound: FFT analysis at 48 kHz, three-stage detection, "
     "and notch control of a Behringer XR16 over OSC.", "Python · OSC", f"{GH}/SentinelAudio"),
    ("Audio & DSP", "Radar signal pipeline", "Deterministic signal-processing chain with an explainable ML classification layer, "
     "evaluated under noise.", "Python · NumPy", f"{GH}/radar_signal_ml"),
    ("Audio & DSP", "AM/FM modulator simulator", "Simulates a radio transmission chain: modulation, channel and demodulation in real time.",
     "C++", f"{GH}/Real-Time-Audio-Modulator-Demodulator-Simulator"),
    ("Audio & DSP", "Audio Analyzer", "Spectrum and level analyzer plug-in with a console-style GUI.",
     "C++ · JUCE", f"{GH}/Audio-Analyzer-with-CLA-Style-GUI"),
    ("Audio & DSP", "Dynamic Multi-Effect", "VST3 multi-effect with real-time visualisation.", "C++ · VST3", f"{GH}/DynamicMultiEffect"),
    ("Mobile & real-time", "Forge", "Low-latency audio engine and small DAW-style iOS app: a C++ TickEngine for sample-accurate "
     "timing, an Objective-C++ AVAudioEngine bridge and a SwiftUI front end.",
     "C++ · Objective-C++ · SwiftUI", f"{GH}/Forge"),
    ("Mobile & real-time", "Mobile audio engine", "Low-latency audio engine for Android and iOS on the native APIs (AAudio and Core Audio).",
     "C++ · AAudio · Core Audio", f"{GH}/cross-platform-mobile-audio-engine"),
    ("Mobile & real-time", "Real-time BPM detector", "Live tempo detection from the microphone with native iOS and Android apps.",
     "Swift · AVAudioEngine · Kotlin", f"{GH}/Realtime-BPM"),
    ("Mobile & real-time", "Audio Recorder", "iOS recorder with a live waveform and filters.", "Swift", f"{GH}/Audio-Recorder-App"),
    ("Mobile & real-time", "Real-time audio demo", "Microphone-to-speaker pass-through with PortAudio, written as a teaching project.",
     "C++ · PortAudio", f"{GH}/realtime-audio-demo"),
    ("Systems & tools", "CarrierBridge", "Privacy-first messaging platform for poor connectivity: end-to-end encryption with the "
     "Double Ratchet protocol, Go back end and Android client, with CI.",
     "C++ · Go · Kotlin", f"{GH}/SecureComm-WIP"),
    ("Systems & tools", "AeroPlan", "Flight planner for MSFS, X-Plane and Prepar3D: A* routing, MapTiler maps, "
     "export to .pln, .fms and .lnmpln.", "C++ · Qt", f"{GH}/AeroPlan"),
    ("Systems & tools", "WinCompatShim", "Windows API shims with fallbacks so newer DWM features degrade cleanly on Windows 10.",
     "C++ · Win32", f"{GH}/WinCompatShim"),
    ("Systems & tools", "MediaLock", "DRM simulator: machine-bound licence keys and encrypted media that only decrypts on the licensed machine.",
     "C++ · Crypto++ · Qt", f"{GH}/MediaLock"),
    ("Systems & tools", "GameEngine", "A small 3D engine on OpenGL 3.3 and SDL2.", "C++ · OpenGL · SDL2", f"{GH}/GameEngine"),
    ("Systems & tools", "pulsehub", "System monitoring dashboard prototype across a Rust and C++ boundary.", "Rust · C++ · ImGui", f"{GH}/pulsehub"),
]

# ---------------------------------------------------------------- experience (verified against LinkedIn)
EXPERIENCE = [
    ("Jun 2026 – Present", "Founder & CTO", "Savannah DSP", "Nairobi",
     ["Started an audio plug-in company and lead a team of four. I write the plug-ins, their DSP and their UIs.",
      "Shipped SpatialEQ on macOS, Windows and Android with VST3 and AU builds and one installer per platform.",
      "Built Mawimbi and Mwangwi with Moonbase licensing, trials and universal macOS installers; launch is online on 11 Dec 2026."]),
    ("Sep 2026 – Present", "Open source contributor", "Microsoft, Canonical and upstream C/C++ projects", "Remote",
     ["30 pull requests merged upstream: 24 in Microsoft repositories (vcpkg, vcpkg-tool, DirectX, SEAL, eBPF for Windows) "
      "and 4 in Canonical's Multipass and Mir.",
      "More under review in msquic, DirectXShaderCompiler, ONNX Runtime, CMSIS-DSP and OpenBLAS."]),
    ("Feb 2026 – Jun 2026", "Native iOS & watchOS Developer", "IKONOBLAST", "Belgium (remote, freelance)",
     ["Built native Swift and SwiftUI apps for iPhone and Apple Watch."]),
    ("Nov 2024 – Jan 2026", "C++ Developer (Contract)", "Terror Audio", "Remote",
     ["Core C++ developer on the company's plug-ins and lead developer of Vulture Limiter.",
      "Worked on the licensing and delivery back end and code signing."]),
    ("Sep 2024 – Jul 2025", "C++ Developer", "Abacus Internet Solutions", "Calgary (remote)",
     ["C++ development for a Canadian software company."]),
    ("Apr 2024 – Sep 2025", "C++ Developer (Freelance)", "Audiopunks", "Remote",
     ["Worked on The Great British Spring, a spring reverb plug-in released in June 2024."]),
    ("Dec 2023 – Sep 2024", "C++ Developer", "Music Worx", "Switzerland (remote)",
     ["Built a Flask API, ported the audio code to Android through the NDK, and made the installers and in-app updater."]),
]

SKILLS = [
    ("Languages", "C++ (11–20), C, Swift, Objective-C++, Kotlin, Python, Rust (basic), Go (basic), TypeScript"),
    ("Audio", "Real-time DSP, filters and EQ, adaptive filtering (NLMS), noise suppression, pitch and tempo detection, "
              "VST3, Audio Unit, VSTGUI, JUCE, Core Audio, WASAPI, AAudio, PortAudio"),
    ("Platforms", "macOS, iOS, watchOS, Windows, Linux, Android NDK, ESP32-S3 (ESP-IDF)"),
    ("Build & tooling", "CMake, vcpkg, Xcode, MSVC, Clang, GCC, GitHub Actions, GoogleTest, pkg and Inno Setup installers"),
    ("UI & 3D", "Qt 6, SwiftUI, Jetpack Compose, Svelte, Vue, Blender (Python scripted renders for plug-in UIs)"),
]

CERTS = ["CISSP", "CRISC", "CompTIA Network+", "Microsoft Certified: DevOps Engineer Expert",
         "Microsoft Certified: Azure Administrator Associate", "Microsoft Certified: Azure Fundamentals (AZ-900)",
         "AWS Certified Solutions Architect – Associate", "AWS Certified DevOps Engineer – Professional",
         "OCI Architect Associate", "Oracle Certified DevOps Professional"]

# ---------------------------------------------------------------- render
EMAIL = "deusjoel150@gmail.com"

def a(text, url):
    return f'<a href="{e(url)}" target="_blank" rel="noopener">{e(text)}</a>'

def product(p, cls="work"):
    pic = ""
    if p.get("img"):
        fit = " fit" if p.get("fit") else ""
        pic = f'<figure class="shot{fit}"><img src="{p["img"]}" alt="{e(p["name"])}" loading="lazy"></figure>'
    lk = "".join(f'<a class="txt" href="{e(u)}" target="_blank" rel="noopener">{e(t)}</a>' for t, u in p["links"])
    return f'''<article class="{cls}">
  {pic}
  <div class="work-text"><p class="meta">{e(p["tag"])}</p><h3>{e(p["name"])}</h3>
  <p>{e(p["text"])}</p><p class="mono">{e(p["stack"])}</p>{f'<p class="lk">{lk}</p>' if lk else ""}</div>
</article>'''

def oss(groups):
    rows = []
    for repo, prs in groups:
        items = "".join(f'<li><a href="https://github.com/{repo}/pull/{n}" target="_blank" rel="noopener">'
                        f'<span class="mono">#{n}</span> {e(t)}</a></li>' for n, t in prs)
        rows.append(f'<div class="row"><div class="mono key">{e(repo)}</div><ul class="plain">{items}</ul></div>')
    return "".join(rows)

def projects():
    out = []
    for cat in dict.fromkeys(c for c, *_ in PROJECTS):
        out.append(f'</div><h3 class="sub">{e(cat)}</h3><div class="projgrid">')
        for c, name, desc, stack, url in PROJECTS:
            if c != cat:
                continue
            title = a(name, url) if url else f'{e(name)} <span class="note">private, code on request</span>'
            out.append(f'<div class="proj"><h4>{title}</h4><p>{e(desc)}</p><p class="mono">{e(stack)}</p></div>')
    return ("".join(out) + "</div>")[6:]

def experience():
    return "".join(
        f'<div class="row"><div class="mono key">{e(d)}</div><div><h3>{e(role)}, {e(org)}</h3>'
        f'<p class="meta">{e(loc)}</p><ul>{"".join(f"<li>{e(x)}</li>" for x in bl)}</ul></div></div>'
        for d, role, org, loc, bl in EXPERIENCE)

n_merged = sum(len(p) for _, p in MERGED)
n_ms = sum(len(p) for r, p in MERGED if r.startswith("microsoft/"))
n_open = sum(len(p) for _, p in OPEN)
assert n_merged == 30 and n_ms == 24, (n_merged, n_ms)

tpl = Path(__file__).with_name("template.html").read_text()
html = (tpl.replace("{{FEATURED}}", product(PRODUCTS[0], "work featured"))
           .replace("{{PRODUCTS}}", "".join(product(p) for p in PRODUCTS[1:]))
           .replace("{{CLIENT}}", "".join(product(p) for p in CLIENT))
           .replace("{{MERGED}}", oss(MERGED)).replace("{{OPEN}}", oss(OPEN))
           .replace("{{N_MERGED}}", str(n_merged)).replace("{{N_MS}}", str(n_ms)).replace("{{N_OPEN}}", str(n_open))
           .replace("{{PROJECTS}}", projects())
           .replace("{{EXPERIENCE}}", experience())
           .replace("{{SKILLS}}", "".join(f'<div class="row"><div class="key">{e(k)}</div><p>{e(v)}</p></div>' for k, v in SKILLS))
           .replace("{{CERTS}}", "".join(f"<li>{e(c)}</li>" for c in CERTS))
           .replace("{{EMAIL}}", EMAIL))
assert "{{" not in html
Path(__file__).with_name("index.html").write_text(html)
print(f"index.html written: {n_merged} merged ({n_ms} Microsoft), {n_open} open")
