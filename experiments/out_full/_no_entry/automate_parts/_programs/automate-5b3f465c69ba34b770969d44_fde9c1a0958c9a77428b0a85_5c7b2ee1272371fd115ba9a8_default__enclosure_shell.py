import math

import sand3d as s3d


def enclosure_shell_alone():
    b0 = enclosure_shell_body()
    return s3d.assembly("enclosure_shell_alone", b0)


def enclosure_shell_body():
    return s3d.group(
        "enclosure_shell_body",
        s3d.transform(enclosure_shell("enclosure_shell"), x=0, y=0, z=130.18, rx=0, ry=0, rz=0),
    )


def enclosure_shell(
    name,
    w=317.5,
    d=139.7,
    h=260.35,
    t=3.175,
    inset_width=139.7,
    panel_y=7.408,
    bore_d=69.85,
    bolt_d=5.08,
    bolt_pitch=63.5,
):
    outline = s3d.poly(
        [
            (-w / 2, d / 2),
            (-w / 2, -d / 2),
            (-inset_width / 2, panel_y),
            (inset_width / 2, panel_y),
            (w / 2, -d / 2),
            (w / 2, d / 2),
        ]
    )
    wall = s3d.extrude(name, outline, h, both=True)
    wall = s3d.shell(wall, t, open="top bottom")
    return panel_holes(wall, d / 2, t, bore_d, bolt_d, bolt_pitch)


def panel_holes(wall, y, t, bore_d, bolt_d, bolt_pitch):
    face = s3d.Frame((0, y, 0), normal=(0, 1, 0))
    wall = s3d.hole(wall, bore_d, depth=t, on=face)
    return s3d.hole(wall, bolt_d, depth=t, on=s3d.grid(2, 2, bolt_pitch, bolt_pitch, on=face))
