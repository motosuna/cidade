"""Bug creatures for the cooties story (2026-11-19): chunky Roblox-style bugs built from bevelled parts.

Styles (all face +y at yaw 0, base at z = 0, kid-sized so `scale` sets the size the same way turkeys do):
  beetle      a kid turned into a beetle: green shell, big cartoon eyes      ("beetle:#ef4444" adds a cap in that colour)
  ladybug     red shell with black dots                                       ("ladybug:sash" adds the mayor's sash)
  firefly     dark body, glowing yellow tail, flapping wings (fly it with "z")
  cootie      the small cootie bug that spreads it (green, big eyes); scale 0.3-0.5 for swarms
  queen       the Cootie Queen: crowned, angry face, purple-spotted, big wings; use scale 3.5-4.5
  dog         a friendly brown dog with floppy ears and a red collar (scale 0.8)
  gatekeeper  the maze's stone giant ("gatekeeper[:reach|:wide][:red]"); use scale 3.5-4.5

Wing pivots are empties named "bugwing_L/R"; sets.prop() keyframes their flap along the prop's path.
Used through the turkey/creature system: plan beat "turkeys": [{"id": "q", "style": "queen", "scale": 4, ...}].
"""
import math

import proplib

STYLES = ("beetle", "ladybug", "firefly", "cootie", "queen", "dog", "gatekeeper", "tomato", "chicken", "roach", "duck", "plate", "trophy")


def _eyes(k, x0, y, z, r=0.32, angry=False):
    for sx in (-1, 1):
        k.sphere(r, (sx * x0, y, z), "#ffffff", scale=(1, 0.55, 1.15), rough=0.3)
        k.sphere(r * 0.48, (sx * x0 * 0.92, y + r * 0.42, z - r * 0.15), "#111111", scale=(1, 0.5, 1), rough=0.2)
        k.sphere(r * 0.14, (sx * x0 * 0.86, y + r * 0.62, z), "#ffffff", rough=0.2)           # catch-light
        if angry:
            k.box((r * 2.2, 0.18, 0.2), (sx * x0, y + 0.05, z + r * 1.25), "#111111", rot=(0, sx * 22, 0), bevel=0.05)


def _legs(k, color, n=3, half_w=1.1, ys=(0.9, 0.0, -0.9), z=0.75, thick=0.22, reach=0.9):
    for sx in (-1, 1):
        for y in ys[:n]:
            k.box((reach, thick, thick), (sx * (half_w + reach / 2 - 0.1), y, z), color, rot=(0, sx * -20, 0), bevel=0.06)
            k.box((thick, thick, z + 0.1), (sx * (half_w + reach - 0.15), y, (z + 0.1) / 2), color, bevel=0.06)


def _antennae(k, x0, y, z, color, tip, length=1.1):
    for sx in (-1, 1):
        k.box((0.1, 0.1, length), (sx * x0, y + 0.25, z + length / 2), color, rot=(-25, sx * 20, 0), bevel=0.03)
        k.sphere(0.16, (sx * (x0 + 0.2), y + 0.55, z + length * 0.95), tip)


def _wings(k, x0, y, z, L, W, color="#dff6ff", emit=0.35, tilt=20):
    """Two wing pivots (bugwing_L / bugwing_R) at the back; each holds a translucent-looking pane + a vein."""
    import bpy
    for sx, nm in ((-1, "L"), (1, "R")):
        piv = bpy.data.objects.new("bugwing_" + nm, None)
        bpy.context.scene.collection.objects.link(piv)
        piv.parent = k.root
        piv.location = (sx * x0, y, z)
        piv["side"] = sx
        w = k.sphere(1.0, (0, 0, 0), color, scale=(L / 2, W / 2, 0.05), emit=emit, rough=0.2)   # oval wing
        v = k.box((L * 0.85, 0.08, 0.07), (0, 0, 0), "#7dd3fc", bevel=0.02)                     # vein
        for o in (w, v):
            o.parent = piv
            o.location = (sx * L / 2, -W * 0.3, 0.0 if o is w else 0.05)
            o.rotation_euler = (0, 0, math.radians(sx * -tilt))


def beetle(k, cap=None, shell="#2fa84f", dots=None):
    dark = "#14532d" if not dots else "#111111"
    k.box((2.3, 3.0, 0.6), (0, -0.1, 0.75), "#1f2937", bevel=0.2)                          # belly
    k.sphere(1.45, (0, -0.25, 1.35), shell, scale=(0.95, 1.2, 0.62), rough=0.25)           # shell
    k.box((0.09, 3.2, 0.12), (0, -0.25, 2.25), dark, rot=(0, 0, 0), bevel=0.02)             # wing-case split
    if dots:
        for (x, y) in ((-0.7, 0.4), (0.7, 0.4), (-0.85, -0.7), (0.85, -0.7), (-0.4, -1.5), (0.4, -1.5), (0, 0.9)):
            k.sphere(0.28, (x, y - 0.25, 2.0 - 0.15 * abs(x)), "#111111", scale=(1, 1, 0.45), rough=0.3)
    k.box((1.5, 1.2, 1.15), (0, 1.7, 1.3), "#1f2937", bevel=0.3)                            # head
    _eyes(k, 0.42, 2.25, 1.55, r=0.3)
    k.box((0.5, 0.1, 0.12), (0, 2.32, 0.95), "#111111", bevel=0.03)                         # mouth
    _antennae(k, 0.35, 1.9, 1.85, "#111111", "#111111")
    _legs(k, "#111111", half_w=1.0, ys=(0.8, -0.1, -1.0), z=0.7)
    if cap:                                                                                 # the kid's cap
        k.box((1.3, 1.2, 0.45), (0, 1.65, 2.05), cap, bevel=0.15)
        k.box((1.2, 0.8, 0.12), (0, 2.4, 1.86), cap, bevel=0.04)


def ladybug(k, sash=False):
    beetle(k, shell="#e11d2e", dots=True)
    if sash:
        k.box((0.35, 0.12, 2.6), (0, 0.5, 1.75), "#facc15", rot=(55, 0, 90), bevel=0.04)


def firefly(k):
    k.box((1.3, 1.4, 1.1), (0, 0.4, 1.5), "#3f2a1d", bevel=0.3)                             # thorax
    k.box((1.15, 1.8, 1.0), (0, -1.1, 1.35), "#fde047", emit=3.0, bevel=0.35)               # glowing tail
    k.box((1.1, 1.0, 1.0), (0, 1.5, 1.6), "#1f2937", bevel=0.3)                             # head
    k.box((1.25, 0.5, 0.25), (0, 1.3, 2.15), "#ef4444", bevel=0.08)                         # red head shield
    _eyes(k, 0.32, 2.0, 1.65, r=0.26)
    _antennae(k, 0.25, 1.6, 2.0, "#111111", "#111111", length=1.0)
    _legs(k, "#111111", half_w=0.6, ys=(0.7, 0.2, -0.3), z=0.85, thick=0.16, reach=0.6)
    _wings(k, 0.35, 0.2, 2.1, 2.3, 1.3)


def cootie(k):
    k.sphere(1.0, (0, -0.1, 1.15), "#5fd13f", scale=(1.0, 1.2, 0.85), rough=0.4)            # round body
    for (x, y, z) in ((-0.55, -0.6, 1.7), (0.6, -0.2, 1.8), (0.0, -1.1, 1.3), (0.7, -0.9, 1.1)):
        k.sphere(0.22, (x, y, z), "#3c9a2a", scale=(1, 1, 0.5), rough=0.4)
    k.sphere(0.75, (0, 1.05, 1.4), "#7ee05a", rough=0.4)                                     # head
    _eyes(k, 0.3, 1.62, 1.55, r=0.3)
    k.box((0.45, 0.1, 0.1), (0, 1.78, 1.05), "#14532d", bevel=0.03)
    _antennae(k, 0.3, 1.05, 2.0, "#14532d", "#a3e635", length=0.9)
    _legs(k, "#14532d", half_w=0.85, ys=(0.6, -0.1, -0.8), z=0.6, thick=0.17, reach=0.7)


def queen(k):
    body, spot, dark = "#4fbf35", "#7c3aed", "#14532d"
    k.sphere(1.3, (0, -1.4, 1.5), body, scale=(1.0, 1.35, 0.8), rough=0.35)                 # abdomen
    k.box((2.1, 1.6, 1.6), (0, 0.4, 1.7), body, bevel=0.4)                                   # thorax
    for (x, y, z) in ((-0.7, -1.2, 2.3), (0.75, -1.8, 2.1), (0.1, -2.5, 1.8), (-0.9, -2.2, 1.3), (0.9, -0.7, 2.2)):
        k.sphere(0.3, (x, y, z), spot, scale=(1, 1, 0.5), rough=0.3)
    k.box((2.0, 1.7, 1.7), (0, 1.75, 2.35), "#5fd13f", bevel=0.45)                           # big head
    _eyes(k, 0.48, 2.6, 2.55, r=0.38, angry=True)
    k.box((1.0, 0.12, 0.2), (0, 2.66, 1.85), "#111111", bevel=0.04)                          # frown
    for sx in (-1, 1):                                                                       # mandibles
        k.box((0.25, 0.8, 0.25), (sx * 0.45, 2.75, 1.55), dark, rot=(0, 0, sx * 25), bevel=0.08)
    gold = "#facc15"
    k.box((1.5, 1.2, 0.3), (0, 1.75, 3.35), gold, bevel=0.08)                                # crown band
    for i, x in enumerate((-0.55, 0.0, 0.55)):
        k.cyl(0.22, 0.6, (x, 1.75 + (0.35 if i == 1 else 0.0), 3.75), gold, r2=0.02, sides=4, bevel=0.0)
        k.sphere(0.1, (x, 2.3, 3.4), ("#ef4444", "#3b82f6", "#ef4444")[i])
    _antennae(k, 0.55, 1.75, 3.3, dark, "#a3e635", length=1.3)
    _legs(k, dark, half_w=1.0, ys=(0.9, 0.0, -0.9), z=1.0, thick=0.3, reach=1.2)
    _wings(k, 0.6, -0.2, 2.6, 3.2, 1.8, color="#e9d5ff", emit=0.4, tilt=25)


def dog(k, coat="#c58a50"):
    k.box((1.3, 2.6, 1.2), (0, 0, 1.55), coat, bevel=0.3)                                  # body
    k.box((1.15, 1.1, 1.05), (0, 1.55, 2.35), coat, bevel=0.3)                             # head
    k.box((0.7, 0.7, 0.5), (0, 2.25, 2.15), "#e8c79c", bevel=0.18)                         # snout
    k.sphere(0.16, (0, 2.62, 2.3), "#111111", rough=0.3)                                   # nose
    k.box((0.4, 0.04, 0.12), (0, 2.6, 1.98), "#7f1d1d", bevel=0.03)                        # mouth
    k.box((0.3, 0.15, 0.32), (0, 2.5, 1.8), "#f472b6", bevel=0.08)                         # tongue
    for sx in (-1, 1):
        k.sphere(0.13, (sx * 0.3, 2.1, 2.6), "#111111", rough=0.2)                         # eyes
        k.sphere(0.04, (sx * 0.27, 2.21, 2.65), "#ffffff", rough=0.2)
        k.box((0.3, 0.45, 0.7), (sx * 0.62, 1.4, 2.5), "#7c4a24", rot=(0, sx * -15, 0), bevel=0.1)   # floppy ears
        for y in (0.9, -0.9):
            k.box((0.38, 0.38, 1.0), (sx * 0.4, y, 0.5), coat, bevel=0.1)                  # legs
            k.box((0.42, 0.5, 0.18), (sx * 0.4, y + 0.08, 0.09), "#e8c79c", bevel=0.06)    # paws
    k.box((0.22, 0.9, 0.22), (0, -1.6, 2.2), coat, rot=(-40, 0, 0), bevel=0.08)            # tail
    k.box((1.2, 0.2, 0.25), (0, 1.0, 2.0), "#ef4444", bevel=0.06)                          # collar


def tomato(k, mood="angry"):
    """An angry kid turned into a tomato (canal Cidade): shiny red body, leaf crown, stubby legs, cartoon face."""
    red = "#e5322d"
    k.sphere(1.55, (0, 0, 2.0), red, scale=(1.1, 1.0, 0.88), rough=0.22)                      # body
    k.sphere(0.32, (-0.65, 1.05, 2.75), "#ff8a80", scale=(1, 0.4, 0.7), rough=0.15)            # shine
    for j in range(5):                                                                          # leaf crown
        a = math.radians(90 + j * 72)
        k.box((0.36, 1.05, 0.1), (0.42 * math.cos(a), 0.42 * math.sin(a), 3.33), "#2f9e44",
              rot=(12, 0, math.degrees(a) - 90), bevel=0.04)
    k.box((0.2, 0.2, 0.5), (0, 0, 3.55), "#3f6212", bevel=0.05)                                 # stem
    _eyes(k, 0.5, 1.42, 2.35, r=0.32)
    if mood == "angry":
        for sx in (-1, 1):                                                                      # angry brows (\ /)
            k.box((0.72, 0.18, 0.2), (sx * 0.5, 1.47, 2.78), "#111111", rot=(0, sx * -24, 0), bevel=0.05)
        for sx in (-1, 1):                                                                      # frown
            k.box((0.42, 0.12, 0.13), (sx * 0.2, 1.5, 1.72 + 0.06), "#4a0d0d", rot=(0, sx * 20, 0), bevel=0.04)
    else:
        for sx in (-1, 1):                                                                      # smile
            k.box((0.42, 0.12, 0.13), (sx * 0.2, 1.5, 1.72), "#4a0d0d", rot=(0, sx * -20, 0), bevel=0.04)
    for sx in (-1, 1):
        k.box((0.38, 0.38, 0.78), (sx * 0.55, 0, 0.39), "#2f9e44", bevel=0.1)                    # legs
        k.box((0.5, 0.62, 0.18), (sx * 0.55, 0.1, 0.09), "#1f6f33", bevel=0.06)                  # feet
        k.box((0.7, 0.26, 0.26), (sx * 1.85, 0, 2.05), "#2f9e44", rot=(0, sx * 30, 0), bevel=0.08)  # arms


def chicken(k):
    """A scared kid turned into a chubby little hen (canal Cidade): round white body, red comb, big shiny eyes."""
    white, cream, orange, red = "#fbf8ef", "#f1e9d6", "#f59e0b", "#e5322d"
    k.sphere(1.35, (0, -0.15, 1.7), white, scale=(1.05, 1.12, 0.95), rough=0.55)               # body
    k.sphere(0.98, (0, 0.55, 3.05), white, scale=(1.0, 0.95, 1.0), rough=0.55)                  # head
    for y, z, r in ((0.35, 4.1, 0.3), (0.72, 4.05, 0.26), (0.02, 3.98, 0.24)):                   # comb
        k.sphere(r, (0, y, z), red, scale=(0.6, 1.0, 1.0), rough=0.4)
    _eyes(k, 0.42, 1.38, 3.28, r=0.27)
    k.box((0.46, 0.55, 0.24), (0, 1.62, 2.86), orange, bevel=0.11)                               # beak
    k.box((0.34, 0.4, 0.16), (0, 1.52, 2.66), "#d97706", bevel=0.07)
    k.sphere(0.17, (0, 1.38, 2.42), red, scale=(0.8, 0.7, 1.3), rough=0.4)                        # wattle
    for sx in (-1, 1):
        k.sphere(0.17, (sx * 0.66, 1.25, 2.86), "#ffb4b4", scale=(1, 0.45, 0.7), rough=0.6)       # cheeks
        k.sphere(0.72, (sx * 1.3, -0.2, 1.8), cream, scale=(0.35, 1.2, 0.85), rough=0.6)          # wings
        k.box((0.2, 0.2, 0.62), (sx * 0.5, 0, 0.42), orange, bevel=0.07)                          # legs
        k.box((0.55, 0.72, 0.16), (sx * 0.5, 0.18, 0.08), orange, bevel=0.06)                     # feet
    for z, x in ((2.35, 0.0), (2.1, -0.4), (2.1, 0.4)):                                           # tail
        k.sphere(0.42, (x, -1.6, z), cream, scale=(0.6, 1.0, 1.2), rough=0.6)


def duck(k):
    """Someone who honked, turned into a chubby yellow duck (canal Cidade)."""
    yellow, wing, orange = "#ffd83d", "#f6c21c", "#f97316"
    k.sphere(1.35, (0, -0.25, 1.55), yellow, scale=(1.05, 1.2, 0.85), rough=0.55)               # body
    k.sphere(1.0, (0, 0.55, 3.0), yellow, scale=(1.0, 0.95, 1.0), rough=0.55)                    # head
    _eyes(k, 0.42, 1.38, 3.28, r=0.27)
    k.box((0.95, 0.8, 0.2), (0, 1.7, 2.82), orange, bevel=0.09)                                  # flat bill
    k.box((0.75, 0.6, 0.14), (0, 1.6, 2.63), "#c2410c", bevel=0.06)
    k.sphere(0.2, (0, 0.5, 4.02), wing, scale=(0.6, 1.2, 1.1), rough=0.6)                         # tuft
    for sx in (-1, 1):
        k.sphere(0.17, (sx * 0.68, 1.27, 2.85), "#ff9d9d", scale=(1, 0.45, 0.7), rough=0.6)       # cheeks
        k.sphere(0.72, (sx * 1.32, -0.3, 1.65), wing, scale=(0.35, 1.2, 0.8), rough=0.6)          # wings
        k.box((0.2, 0.2, 0.55), (sx * 0.5, 0, 0.4), orange, bevel=0.07)                           # legs
        k.box((0.72, 0.8, 0.14), (sx * 0.5, 0.22, 0.07), orange, bevel=0.06)                      # webbed feet
    k.sphere(0.5, (0, -1.8, 2.0), wing, scale=(0.7, 1.0, 1.0), rough=0.6)                         # tail


def plate(k, dirty=False):
    """A kid who skipped the dishes, turned into a dinner plate standing on little legs (canal Cidade)."""
    k.sphere(1.75, (0, 0, 2.35), "#f8fafc", scale=(1.0, 0.2, 1.0), rough=0.15)                   # rim
    k.sphere(1.48, (0, 0.14, 2.35), "#60a5fa", scale=(1.0, 0.18, 1.0), rough=0.2)                # blue ring
    k.sphere(1.32, (0, 0.24, 2.35), "#ffffff", scale=(1.0, 0.18, 1.0), rough=0.12)               # centre
    _eyes(k, 0.45, 0.52, 2.65, r=0.28)
    for sx in (-1, 1):
        k.box((0.4, 0.1, 0.12), (sx * 0.18, 0.5, 1.82), "#4a0d0d", rot=(0, sx * -22, 0), bevel=0.04)   # smile
        k.box((0.24, 0.24, 0.7), (sx * 0.55, 0, 0.4), "#475569", bevel=0.08)                     # legs
        k.box((0.5, 0.65, 0.18), (sx * 0.55, 0.12, 0.09), "#334155", bevel=0.06)                 # shoes
        k.box((0.8, 0.2, 0.2), (sx * 2.0, 0, 2.2), "#475569", rot=(0, sx * 28, 0), bevel=0.07)   # arms
    if dirty:
        for x, z, r in ((-0.8, 1.7, 0.28), (0.75, 1.55, 0.22), (0.9, 3.15, 0.2), (-0.55, 3.35, 0.17)):
            k.sphere(r, (x, 0.45, z), "#c2410c", scale=(1.3, 0.25, 0.9), rough=0.5)


def trophy(k):
    """A golden cup (canal Cidade); about 3 tall at scale 1, hold it with scale 0.5 and a "z"."""
    gold = "#fbbf24"
    k.box((1.5, 1.2, 0.5), (0, 0, 0.25), "#7c2d12", bevel=0.1)                                   # base
    k.box((0.35, 0.35, 0.9), (0, 0, 0.95), gold, rough=0.2, bevel=0.08)                          # stem
    k.sphere(0.95, (0, 0, 2.15), gold, scale=(1.0, 0.85, 1.0), rough=0.18)                       # cup
    k.box((2.0, 1.55, 0.22), (0, 0, 2.85), gold, rough=0.18, bevel=0.1)                          # lip
    for sx in (-1, 1):
        k.box((0.5, 0.22, 0.2), (sx * 1.1, 0, 2.55), gold, rough=0.2, bevel=0.07)                # handles
        k.box((0.2, 0.22, 0.75), (sx * 1.3, 0, 2.25), gold, rough=0.2, bevel=0.07)
        k.box((0.45, 0.22, 0.2), (sx * 1.1, 0, 1.92), gold, rough=0.2, bevel=0.07)


def gatekeeper(k, pose="down", red=False):
    """The maze's Gatekeeper (2026-11-20): a hunched stone giant, mossy, heavy brow, glowing eyes (cyan, or red when
    it hunts), a big nose (it sniffs) and arms so long the fists hang by its ankles. Kid-sized like the other
    creatures: about 7.3 tall at scale 1, so scale 3.5-4.5 makes it 26-33 studs (the maze walls are 36).
    pose: "down" (arms hanging), "reach" (both arms straight forward, hands open), "wide" (arms out to the sides,
    wall to wall). Build variants and swap them with show/hide to change pose or eye colour."""
    import bpy
    st, st2, moss = "#a2a6aa", "#b3b6b8", "#4f9a3f"
    eye = "#ff2a2a" if red else "#5ef2ff"
    dark = eye                                                         # cracks glow with the eyes (reads at night)
    for sx in (-1, 1):                                                                    # legs + feet
        k.box((1.2, 1.3, 2.4), (sx * 0.8, -0.1, 1.3), st, rough=0.9, bevel=0.12)
        k.box((1.5, 1.9, 0.6), (sx * 0.8, 0.15, 0.3), st2, rough=0.9, bevel=0.12)
        k.box((0.7, 0.12, 0.07), (sx * 0.8, 0.56, 1.6), dark, emit=2.5, rough=0.9, bevel=0.0)       # knee crack
    k.box((2.9, 1.5, 0.9), (0, -0.1, 2.9), st2, rough=0.9, bevel=0.15)                   # hips
    k.box((3.8, 2.1, 2.9), (0, 0.1, 4.7), st, rot=(10, 0, 0), rough=0.9, bevel=0.2)       # hunched torso
    k.box((1.6, 0.12, 0.08), (0.6, 1.2, 4.2), dark, rot=(10, 0, 20), emit=2.5, rough=0.9, bevel=0.0)    # cracks
    k.box((0.08, 0.12, 1.0), (-0.9, 1.2, 5.2), dark, rot=(10, 12, 0), emit=2.5, rough=0.9, bevel=0.0)
    for sx in (-1, 1):                                                                    # mossy shoulders
        k.box((1.5, 1.9, 0.5), (sx * 1.6, 0.0, 6.25), moss, rough=0.95, bevel=0.15)
    k.box((2.2, 2.0, 1.8), (0, 0.75, 6.8), st2, rough=0.9, bevel=0.2)                     # head
    k.box((2.4, 0.7, 0.55), (0, 1.75, 7.35), st, rough=0.9, bevel=0.12)                   # heavy brow
    for sx in (-1, 1):
        k.box((0.6, 0.12, 0.3), (sx * 0.5, 1.78, 6.95), eye, emit=9.0, rough=0.4, bevel=0.03)   # glowing eyes
    k.box((0.55, 0.7, 0.75), (0, 1.95, 6.55), st, rough=0.9, bevel=0.12)                  # big nose
    k.box((1.3, 0.12, 0.14), (0, 1.77, 6.0), "#2b2f36", rough=0.9, bevel=0.0)                  # stone mouth slit
    k.box((1.2, 1.4, 0.4), (0.2, 0.6, 7.85), moss, rough=0.95, bevel=0.12)                # moss on its head
    for sx, nm in ((-1, "L"), (1, "R")):                                                  # long arms on pivots
        piv = bpy.data.objects.new("gk_arm_" + nm, None)
        bpy.context.scene.collection.objects.link(piv)
        piv.parent = k.root
        piv.location = (sx * 2.35, 0.2, 6.0)
        parts = [k.box((1.1, 1.1, 2.8), (0, 0, -1.4), st, rough=0.9, bevel=0.12),        # upper arm
                 k.box((1.2, 1.2, 2.6), (0, 0.05, -4.0), st2, rough=0.9, bevel=0.12),     # forearm
                 k.box((1.6, 1.4, 1.3), (0, 0.1, -5.9), st, rough=0.9, bevel=0.15),       # big hand
                 k.box((0.35, 0.4, 0.8), (-0.5, 0.55, -6.7), st2, rough=0.9, bevel=0.06),  # fingers
                 k.box((0.35, 0.4, 0.8), (0.0, 0.6, -6.75), st2, rough=0.9, bevel=0.06),
                 k.box((0.35, 0.4, 0.8), (0.5, 0.55, -6.7), st2, rough=0.9, bevel=0.06),
                 k.box((0.6, 0.12, 0.07), (0.1, 0.6, -2.6), dark, emit=2.5, rough=0.9, bevel=0.0)]    # elbow crack
        for o in parts:
            loc = o.location.copy()
            o.parent = piv
            o.location = loc
        if pose == "reach":
            piv.rotation_euler = (math.radians(95), 0, math.radians(sx * 6))
        elif pose == "wide":
            piv.rotation_euler = (math.radians(-15), math.radians(sx * 95), 0)
        else:
            piv.rotation_euler = (math.radians(6), math.radians(sx * 6), 0)


def build(style_spec, loc=(0, 0, 0), yaw=0.0, scale=1.0):
    style, _, arg = str(style_spec).partition(":")
    k = proplib.Kit("bug_" + style)
    if style == "beetle":
        beetle(k, cap=arg or None)
    elif style == "ladybug":
        ladybug(k, sash=(arg == "sash"))
    elif style == "firefly":
        firefly(k)
    elif style == "cootie":
        cootie(k)
    elif style == "queen":
        queen(k)
    elif style == "dog":
        dog(k)
    elif style == "tomato":                          # "tomato" (angry) or "tomato:happy"
        tomato(k, mood=arg or "angry")
    elif style == "chicken":
        chicken(k)
    elif style == "duck":
        duck(k)
    elif style == "plate":                           # "plate" or "plate:dirty"
        plate(k, dirty=(arg == "dirty"))
    elif style == "trophy":
        trophy(k)
    elif style == "roach":
        beetle(k, shell="#7a4a21")
    elif style == "gatekeeper":                      # "gatekeeper", "gatekeeper:reach", "gatekeeper:wide:red"
        opts = arg.split(":") if arg else []
        gatekeeper(k, pose=next((o for o in opts if o in ("down", "reach", "wide")), "down"), red="red" in opts)
    else:
        raise ValueError("unknown creature style %r" % style_spec)
    k.root.location = loc
    k.root.rotation_euler = (0, 0, math.radians(yaw))
    k.root.scale = (scale, scale, scale)
    return k.root


def is_bug(style_spec):
    return str(style_spec).partition(":")[0] in STYLES
