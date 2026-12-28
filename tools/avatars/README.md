# Polysocial heads

The ten 3D heads and robots on truth.polysocial.cc (`site/truth/img/people/`), modelled in code and rendered with Blender.

    python3 -m venv v && v/bin/pip install bpy scikit-image pillow   # bpy 5.3, Python 3.13
    v/bin/python heads.py 640 32 beard bot                           # size, samples, names

Pictures land in `out/`. Expressions are the arguments of `human()`, poses are in `POSE`.
The site's `quiff`, `locs`, `long` and `cap` are `curls`, `coils`, `red` and `fringe` here. Each is trimmed, centred on a square and saved as a 256px WebP.
