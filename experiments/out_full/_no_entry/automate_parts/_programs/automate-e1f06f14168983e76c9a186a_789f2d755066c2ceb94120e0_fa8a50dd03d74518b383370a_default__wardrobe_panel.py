import math

import sand3d as s3d


def wardrobe_panel_alone():
    b0 = wardrobe_panel_body()
    return s3d.assembly("wardrobe_panel_alone", b0)


def wardrobe_panel_body():
    return s3d.group(
        "wardrobe_panel_body",
        s3d.transform(wardrobe_panel("wardrobe_panel"), x=0, y=0, z=1079.5, rx=0, ry=0, rz=0),
    )


def wardrobe_panel(name, thickness=19.05, width=381, height=2159):
    panel = s3d.extrude(name, s3d.rect(thickness, width), height, both=True)
    s3d.hole(
        panel, 6, on=s3d.grid(1, 2, 0, height * 0.30).move(x=-thickness / 2, y=-width / 2 + 22, z=0)
    )
    return panel
