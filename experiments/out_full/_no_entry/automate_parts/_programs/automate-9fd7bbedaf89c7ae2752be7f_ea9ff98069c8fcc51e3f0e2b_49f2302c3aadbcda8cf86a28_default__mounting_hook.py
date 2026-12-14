import math

import sand3d as s3d


def mounting_hook_alone():
    b0 = mounting_hook_body()
    return s3d.assembly("mounting_hook_alone", b0)


def mounting_hook_body():
    return s3d.group(
        "mounting_hook_body",
        s3d.transform(mounting_hook("mounting_hook"), x=0, y=0, z=31.05, rx=0, ry=0, rz=0),
    )


def mounting_hook(
    name,
    width=25.4,
    depth=58.39,
    height=62.1,
    stem_width=12.7,
    edge_radius=5.08,
    flange_thickness=6.35,
    bore_d=15.88,
    crown_d=19.05,
    lip_d=22.23,
    slot_width=3.175,
):
    cy = depth / 2 - width / 2
    bend_y = cy - crown_d
    bend_z = -3.55
    flange_z = 15.16
    crown_z = flange_z + flange_thickness
    top_z = height / 2
    part = hook_body(name, stem_width, crown_d, edge_radius, bend_y, bend_z, flange_z)
    flange = s3d.at(s3d.cylinder("flange", width, flange_thickness), y=cy, z=flange_z)
    part = s3d.join(part, flange)
    fingers = retaining_crown(crown_d, lip_d, bore_d, slot_width, top_z - crown_z, flange_thickness)
    return s3d.join(part, s3d.at(fingers, y=cy, z=crown_z))


def hook_body(name, thickness, bend_radius, radius, cy, cz, top):
    path = s3d.arc(r=bend_radius, start=-180, end=0)
    hook = s3d.sweep(name, s3d.rect(thickness, thickness, r=radius), path)
    hook = s3d.fillet(hook, radius, edges="start")
    stem = s3d.at(
        s3d.extrude("stem", s3d.rect(thickness, thickness, r=radius), top - cz),
        y=cy + bend_radius,
        z=cz,
    )
    hook = s3d.at(hook, rx=90, rz=90, y=cy, z=cz)
    return s3d.join(hook, stem)


def retaining_crown(d, lip, bore, gap, height, straight):
    crown = s3d.cylinder("crown", d, straight)
    barb = s3d.at(s3d.cone("barb", lip, height - straight, d2=d), z=straight)
    crown = s3d.join(crown, barb)
    crown = s3d.hole(crown, bore)
    cutter = s3d.extrude("slot", s3d.rect(lip * 2, gap), height)
    cross = s3d.transform(s3d.copy(cutter), rz=90)
    return s3d.cut(crown, cutter, cross)
