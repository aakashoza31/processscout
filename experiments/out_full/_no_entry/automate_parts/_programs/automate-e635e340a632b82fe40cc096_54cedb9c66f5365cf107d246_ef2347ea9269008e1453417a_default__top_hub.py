import math

import sand3d as s3d


def top_hub_alone():
    b0 = top_hub_body()
    return s3d.assembly("top_hub_alone", b0)


def top_hub_body():
    return s3d.group(
        "top_hub_body",
        s3d.transform(top_hub("top_hub"), x=0, y=0, z=70.71, rx=0, ry=0, rz=0),
    )


def top_hub(
    name, w=80, d=90.71, h=141.42, edge_r=15, back_y=-25.36, groove_d=10, leaf_t=2.5, pin_d=3
):
    apex = back_y + h / 2
    rear = back_y - 2 * edge_r
    extent = apex - rear
    profile = s3d.poly([(-extent, rear), (0, apex), (extent, rear)], fillet=edge_r)
    core = s3d.extrude(name, profile, w, both=True)
    core = s3d.fillet(core, edge_r, edges="top bottom")
    core = s3d.at(core, ry=90)
    trim = s3d.at(s3d.box("rear trim", w * 2, d * 2, h * 2), y=back_y - d, z=-h)
    core = s3d.cut(core, trim)
    seam = s3d.wire(
        "seam", [(0, back_y, h / 2), (0, apex, 0), (0, back_y, -h / 2)], groove_d, fillet=edge_r
    )
    core = s3d.cut(core, seam)
    leaves = hinge_leaves(leaf_t, groove_d, pin_d, back_y, h)
    return s3d.join(core, leaves, s3d.transform(s3d.copy(leaves), mirror="x"))


def hinge_leaves(t, r, pin_d, back_y, h):
    outline = s3d.poly([s3d.arc(center=(0, 0), r=r, start=90, end=270), (r, -r), (r, r)])
    leaf = s3d.extrude("hinge leaf", outline, t, both=True)
    leaf = s3d.hole(leaf, pin_d)
    leaf = s3d.at(leaf, ry=90)
    frames = s3d.grid(
        3, 2, 2 * t, h - 4 * r, on=s3d.Frame((-(2 * r - t / 2), back_y - r, 0), normal=(0, -1, 0))
    )
    copies = s3d.at(leaf, on=frames)
    return s3d.join(copies[0], copies[1:])
