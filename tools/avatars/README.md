# Polysocial 3D heads and icons

Modelled in code and rendered with Blender. The Polysocial section of truth.polysocial.cc uses six of them (`site/truth/img/platform/`).

    python3 -m venv v && v/bin/pip install bpy scikit-image pillow   # bpy 5.3, Python 3.13
    v/bin/python heads.py 640 32 beard bot-blue                      # size, samples, names
    v/bin/python icons.py 512 32 chat twins verified mask
    v/bin/python thumbnail.py 1600 40                                # the essay's picture

Pictures land in `out/`. In `heads.py`, expressions are the arguments of `human()` and poses are in `POSE`.
On the site `beard` is `human.webp` and `bot-blue` is `agent.webp`. Each picture is trimmed to its edges and saved as WebP, at most 224px a side (`chat.webp` 320px).
`essay.png` is laid over `#ffc9b8` and saved as `site/truth/img/conversation-economy.webp`.
