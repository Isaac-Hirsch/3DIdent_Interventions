# 3DIdent Causal

A modified version of the [3DIdent](https://github.com/brendel-group/cl-ica) dataset for causal representation learning experiments. The original rendering pipeline (derived from CLEVR) is reused; the latent sampling has been adapted to support observational and interventional regimes over object hue, spotlight hue, and background hue.

## Overview

Latents are split into three groups:
- **Positions** — fixed (sampled with small Gaussian noise around the center)
- **Rotations** — observational variables, sampled uniformly
- **Hues** (object, spotlight, background) — intervenable variables

Each interventional regime shifts the sampling range of the targeted hue. Datasets are generated for the observational distribution (`obs`) and for single- and pairwise-hue interventions (`obj`, `sl`, `bg`, `obj-sl`, `sl-bg`, `obj-bg`).

## Usage

Set the `blender` path in the generation scripts, then run:

```bash
./generate_dataset.sh        # observational + single interventions
./generate_dataset_combos.sh # pairwise interventions
```

Each script renders images via Blender using `generate_clevr_dataset_images.py`. If you would like to generate your own latents, use the -r flag which invokes `generate_dataset_latent.py` to sample latents.

## Attribution

Based on 3DIdent from [brendel-group/cl-ica](https://github.com/brendel-group/cl-ica), which itself derives from CLEVR. See `ORIGINAL_LICENSE`, `ORIGINAL_PATENTS`, and `NOTICE` for upstream terms.
