<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/brand/logo-dark-v2.png">
    <source media="(prefers-color-scheme: light)" srcset="assets/brand/logo-light-v2.png">
    <img width="320" alt="Espresso3D" src="assets/brand/logo-light-v2.png">
  </picture>
</p>

<p align="center"><em>Turn an image into a 3D model on your own machine.</em></p>

<p align="center">
  <img width="220" src="assets/badges/badge_em-construcao-orange-v1.svg"><br>
  <a href="https://www.python.org/" title="Python: the language the app is written in"><img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.10 or newer"></a>
  <a href="https://www.gradio.app/" title="Gradio: powers the local web interface"><img src="https://img.shields.io/badge/Gradio-6.0%2B-F97316?style=for-the-badge" alt="Gradio 6.0 or newer"></a>
  <a href="https://trimesh.org/" title="Trimesh: loads, processes, and exports 3D meshes"><img src="https://img.shields.io/badge/Trimesh-4.0%2B-475569?style=for-the-badge" alt="Trimesh 4.0 or newer"></a><br>
  <a href="https://numpy.org/" title="NumPy: array math used throughout mesh processing"><img src="https://img.shields.io/badge/NumPy-1.24%2B-013243?style=for-the-badge&logo=numpy&logoColor=white" alt="NumPy 1.24 or newer"></a>
  <a href="https://python-pillow.org/" title="Pillow: reads and processes input images"><img src="https://img.shields.io/badge/Pillow-10%2B-64748B?style=for-the-badge" alt="Pillow 10 or newer"></a>
  <a href="https://scipy.org/" title="SciPy: numerical routines used in mesh processing"><img src="https://img.shields.io/badge/SciPy-1.11%2B-245C87?style=for-the-badge&logo=scipy&logoColor=white" alt="SciPy 1.11 or newer"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-6D4587?style=for-the-badge" alt="MIT License"></a>
</p>

Espresso3D is a local image-to-3D application with a Gradio interface. The
interface and export tools work without a generation engine; creating models
requires CUDA-enabled PyTorch, an installed engine, and its model weights.

## Preview

<p align="left">
  <a href="https://developer.mozilla.org/en-US/docs/Web/Guide/HTML/HTML5" title="HTML5: structure of the interactive mockup page"><img src="https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white" alt="HTML5"></a>
  <a href="https://developer.mozilla.org/en-US/docs/Web/CSS" title="CSS3: styling of the interactive mockup page"><img src="https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css&logoColor=white" alt="CSS3"></a>
  <a href="https://developer.mozilla.org/en-US/docs/Web/JavaScript" title="JavaScript: interactivity of the mockup page"><img src="https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black" alt="JavaScript"></a>
</p>

<p align="center">
  <img src="assets/interface/interface-v5-2.webp" alt="Espresso3D interface preview">
</p>

[Open the interactive mockup](https://lianeheidemann.github.io/espresso-3d/) ·
The mockup previews the interface; it does not generate 3D models.



 ## Features

- Image-to-3D configuration, batch runs, and model library.
- Mesh processing and export to formats including GLB, OBJ, STL, FBX, USDZ,
  and VRM.
- Optional natural-language agent with Ollama or cloud providers.
- Optional image enhancement and object-part segmentation.
- Rigging, pose application, and pose extraction from photos are not yet
  implemented.


## Quick start

Requires Python 3.10 or newer. To open the local interface:

```powershell
git clone https://github.com/lianeheidemann/espresso-3d.git
cd espresso-3d
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
python -m espresso3d
```

Open `http://localhost:7860`. For a guided Windows and VS Code setup, see
[`docs/step-by-step-vscode.md`](docs/step-by-step-vscode.md). See the
[hardware requirements](docs/requisitos-hardware.md) before selecting a 3D engine.

`http://localhost:7860` is not a hosted website: it is a local web server that
`python -m espresso3d` starts on your own machine, and the page in your
browser only works while that command keeps running. If you close the
terminal it's running in, press Ctrl+C, close VS Code, or shut down or sleep
the computer, the server stops and the page in your browser goes blank or
stops responding — reopening the browser tab will not bring it back. To use
the app again, run `python -m espresso3d` again (with the virtual environment
activated) and open `http://localhost:7860` again. Keep that terminal open
and running for as long as you want to use the interface.

### 3D generation

Practical generation requires CUDA-enabled PyTorch, an engine, and its weights;
an NVIDIA GPU is recommended. CPU generation may be much slower. CUDA-enabled
PyTorch was installed and confirmed against the reference RTX 3060 on
2026-12-16; see [hardware requirements](docs/requisitos-hardware.md) for the
exact command and output. Install PyTorch with the command generated by the
[official PyTorch selector](https://pytorch.org/get-started/locally/) for your
OS, package manager and CUDA version.

Some engines (Stable Fast 3D, for example) use weights that are *gated* on
Hugging Face: you must request access on the model's page, create a read
token, and make that token available locally. Do this on your own machine —
never commit a token or paste it into chat:

1. Request access on the model's Hugging Face page (e.g.
   [`stabilityai/stable-fast-3d`](https://huggingface.co/stabilityai/stable-fast-3d)).
2. Create a read token at
   [huggingface.co/settings/tokens](https://huggingface.co/settings/tokens).
3. Create a `.env` file in the project root (already in `.gitignore`) with:
   ```
   HF_TOKEN=your_token_here
   ```
4. Load it into your PowerShell session before running the app:
   ```powershell
   Get-Content .env | ForEach-Object { if ($_ -match '^([^=]+)=(.*)$') { Set-Item "Env:$($matches[1])" $matches[2] } }
   ```

The **TripoSR** engine was validated end-to-end on the reference RTX 3060 on
2026-12-16: a real image produced a textured `.glb` mesh through the app's own
**Image → 3D** tab (3,999 faces, 37.8s, no warnings; also tested with 20,000
polygons/Smart Topology, 19,999 faces). Both engines' adapters now run
background removal before generation — without it, a real photo (not a
pre-cropped example) confuses the model into producing a meaningless mesh; see
step 7 of the guide below for the bug and fix. TripoSR is not pip-installable
(its repository has no `setup.py`/`pyproject.toml`); see
[`docs/step-by-step-vscode.md`](docs/step-by-step-vscode.md), step 7, for the
real install steps, which do not require installing the CUDA Toolkit.

The **Stable Fast 3D** engine (also not pip-installable, and needing two
native C++ extensions compiled locally) was installed and validated on its
own, via its own `run.py` script, producing a real 20,000-face `.glb` after
fixing four real compatibility bugs — see step 7 of the guide for details.
Testing it through the app itself, though, hit a real hardware limit: loading
its full model stack (heavier than TripoSR's) alongside everything else
normally running on the 16 GB RAM reference machine came close to exhausting
system RAM and interrupted generation. This is a genuine resource constraint
on that machine, not a confirmed app bug, and in-app validation is still
pending with more RAM headroom free. InstantMesh is present as an engine
adapter but not yet validated.

<p align="left">
  <a href="https://pytorch.org/" title="PyTorch: runs the 3D generation engines"><img src="https://img.shields.io/badge/PyTorch-optional-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white" alt="PyTorch, optional for the base app"></a>
  <a href="https://developer.nvidia.com/cuda-toolkit" title="CUDA: NVIDIA GPU acceleration for generation"><img src="https://img.shields.io/badge/CUDA-required%20for%20GPU-76B900?style=for-the-badge&logo=nvidia&logoColor=white" alt="CUDA for GPU generation"></a>
  <a href="https://github.com/VAST-AI-Research/TripoSR" title="TripoSR: fast image-to-3D engine, no PBR textures"><img src="https://img.shields.io/badge/TripoSR-optional-475569?style=for-the-badge" alt="TripoSR optional engine"></a>
  <a href="https://github.com/Stability-AI/stable-fast-3d" title="Stable Fast 3D: image-to-3D engine with PBR textures"><img src="https://img.shields.io/badge/Stable%20Fast%203D-optional-334155?style=for-the-badge" alt="Stable Fast 3D optional engine"></a>
  <a href="https://github.com/TencentARC/InstantMesh" title="InstantMesh: multi-view image-to-3D engine"><img src="https://img.shields.io/badge/InstantMesh-optional-1E40AF?style=for-the-badge" alt="InstantMesh optional engine"></a>
</p>

| Engine | Suggested VRAM | Notes |
|---|---:|---|
| TripoSR | 4 GB+ | Fast; no PBR textures |
| Stable Fast 3D | 6 GB+ | PBR textures; check its model license for commercial use; also needs system RAM headroom beyond the base app (came close to exhausting 16 GB on the reference machine) |
| InstantMesh | 8 GB+ | Multi-view generation |

Install only the engine you intend to use. Engine packages and model weights
are maintained separately and may have their own requirements and licenses.

### Optional integrations

<p align="left">
  <a href="https://www.blender.org/" title="Blender: additional mesh export formats, including FBX and USDZ"><img src="https://img.shields.io/badge/Blender-optional-F5792A?style=for-the-badge&logo=blender&logoColor=white" alt="Blender optional integration"></a>
  <a href="https://ollama.com/" title="Ollama: runs the local LLM for the natural-language agent"><img src="https://img.shields.io/badge/Ollama-optional-374151?style=for-the-badge" alt="Ollama optional integration"></a>
  <a href="https://segment-anything.com/" title="Segment Anything: splits an image into separate objects"><img src="https://img.shields.io/badge/Segment%20Anything-optional-4158D0?style=for-the-badge" alt="Segment Anything optional integration"></a>
  <a href="https://github.com/xinntao/Real-ESRGAN" title="Real-ESRGAN: upscales and enhances input images"><img src="https://img.shields.io/badge/Real--ESRGAN-optional-6D28D9?style=for-the-badge" alt="Real-ESRGAN optional integration"></a>
</p>

| Integration | Purpose | Current status |
|---|---|---|
| Blender | Additional export formats, including FBX and USDZ | Required for some formats |
| Segment Anything | Split an image into separate objects | Optional; needs a model checkpoint |
| Real-ESRGAN | Image enhancement | Optional |
| Ollama or cloud provider | Natural-language agent | Optional; keyword mode is available |
| UniRig / MediaPipe | Rigging and pose tools | Not implemented; installing them alone does not enable these features |

## Development

Install the development dependencies with `python -m pip install -e ".[dev]"`.
Run the test suite with:

<a href="https://pytest.org/" title="pytest: the test framework used for this project's test suite"><img src="https://img.shields.io/badge/pytest-8%2B-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white" alt="pytest 8 or newer"></a>

```powershell
python -m pytest -q
```

As of 2026-12-16, the local setup passed 81 tests on Python 3.11.9 and Gradio
6.33.1. This is an environment snapshot, not a guarantee for every supported
configuration.

### Project layout

```text
espresso-3d/
├── assets/             # project images and visual media
├── docs/               # setup and project documentation
├── mockup/             # static interactive preview published to GitHub Pages
├── src/espresso3d/     # application, engines, pipeline, agent, and library
├── tests/              # automated tests
├── AGENTS.md           # contributor guidance
├── pyproject.toml      # package metadata and dependency ranges
└── requirements.txt    # dependency list and observed versions
```

To add an engine, implement the `Engine` interface under
`src/espresso3d/engines/` and register it in `ENGINES`.

## Roadmap
> - [x] Interface, pipeline, export and model library
> - [x] CUDA-enabled PyTorch validated on the reference GPU (see [hardware requirements](docs/requisitos-hardware.md))
> - [x] End-to-end mesh generation validated on real hardware (TripoSR; Stable Fast 3D validated on its own, in-app test pending more RAM headroom; InstantMesh still pending)
> - [ ] Rigging, pose application, and pose extraction from photos
> - [ ] Research framework (dataset, metrics, hardware profiling, statistical analysis)

[Detailed visual roadmap](https://claude.ai/artifact/DDg13FKR7u9FB4rjskedkX)

## License

The application source is licensed under [MIT](LICENSE). Integrated models and
optional tools may have separate licenses; review them before commercial use.
