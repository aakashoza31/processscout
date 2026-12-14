import math
import sand3d as s3d


def folding_panel_stand():
    base_panel = base_panel_body()
    folding_panel = panel(base_panel, "folding_panel", x=8.15, y=-19.25, z=73.96, rx=-59.7, ry=8.01, rz=-134.98)
    return s3d.assembly("folding_panel_stand", base_panel, folding_panel)


def panel(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    folding_panel = s3d.at(folding_panel_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", folding_panel, frame, kind="continuous")
    return folding_panel


def base_panel_body():
    angled_panel_1 = angled_panel("angled_panel_1")
    angled_panel_1 = s3d.transform(angled_panel_1, x=89.22, y=52.81, z=78.13, rx=-9.26, ry=29.97, rz=130.36)
    return s3d.group("base_panel", angled_panel_1)


def folding_panel_body(name):
    piece = angled_panel(f"{name}_piece")
    piece = s3d.transform(piece, x=98.25, y=-46.17, z=0, rx=0, ry=90, rz=58.11)
    return s3d.group(name, piece)


def angled_panel(name, w=209.31, d=215.61, t=25.4):
    half_width = w / 2
    half_depth = d / 2
    inset = d * 0.26 / 0.97
    top_width = half_width - inset
    profile = s3d.poly(
        [
            (-half_width, -half_depth),
            (half_width, -half_depth),
            (top_width, half_depth),
            (-top_width, half_depth),
        ]
    )
    return s3d.extrude(name, profile, t, both=True)
