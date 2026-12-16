"""TripoSR — the lightest engine, runs even on a 4GB GPU."""

from __future__ import annotations

from ..config import PipelineConfig
from .base import EngineInfo, Engine, MissingDependency


class TripoSR(Engine):
    info = EngineInfo(
        id="tripo_sr",
        name="TripoSR",
        description="Fast · ~5s per image",
        vram_min_gb=4.0,
        weights_license="MIT",
        commercial_use=True,
        pbr=False,
        repo="stabilityai/TripoSR",
    )

    _model = None
    _rembg_session = None

    def _load(self):
        if self._model is not None:
            return self._model
        try:
            from tsr.system import TSR  # type: ignore
        except ImportError as exc:  # pragma: no cover - depends on download
            raise MissingDependency(
                "tsr (TripoSR)",
                "TripoSR has no setup.py/pyproject.toml, so it cannot be pip-installed "
                "from git. See docs/step-by-step-vscode.md, step 7, for the real install "
                "steps: clone the repo as a sibling folder, build torchmcubes against a "
                "throwaway CPU-only PyTorch (no CUDA Toolkit needed), install the rest of "
                "TripoSR's dependencies without its old exact pins, patch its checkpoint "
                "loading for current transformers versions, and make tsr importable via a "
                ".pth file.",
            ) from exc

        import torch

        model = TSR.from_pretrained(
            self.info.repo,
            config_name="config.yaml",
            weight_name="model.ckpt",
        )
        model.renderer.set_chunk_size(8192)
        model.to("cuda" if torch.cuda.is_available() else "cpu")
        TripoSR._model = model
        return model

    def _generate(self, image, cfg: PipelineConfig):  # pragma: no cover - needs a GPU
        import numpy as np
        import rembg
        import torch
        from PIL import Image
        from tsr.utils import remove_background, resize_foreground

        model = self._load()
        device = "cuda" if torch.cuda.is_available() else "cpu"

        # TripoSR requires a foreground-only image composited over a mid-gray
        # background; run background removal unless the image already has an
        # alpha mask (e.g. from the segmentation stage), same as the engine's
        # own run.py.
        if TripoSR._rembg_session is None:
            TripoSR._rembg_session = rembg.new_session()
        fg = remove_background(image, TripoSR._rembg_session)
        fg = resize_foreground(fg, 0.85)
        fg = np.array(fg).astype(np.float32) / 255.0
        fg = fg[:, :, :3] * fg[:, :, 3:4] + (1 - fg[:, :, 3:4]) * 0.5
        image = Image.fromarray((fg * 255.0).astype(np.uint8))

        with torch.no_grad():
            codes = model([image], device=device)
            meshes = model.extract_mesh(codes, has_vertex_color=cfg.generate_texture)
        return meshes[0]
