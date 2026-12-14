import math

import sand3d as s3d


def mounting_base_alone():
    b0 = mounting_base_body()
    return s3d.assembly("mounting_base_alone", b0)


def mounting_base_body():
    return s3d.group(
        "mounting_base_body",
        s3d.transform(mounting_base("mounting_base"), x=0, y=0, z=45, rx=0, ry=0, rz=0),
    )


def mounting_base(
    name,
    w=105,
    d=80,
    h=90,
    tier=20,
    upper_w=55,
    draft=10,
    bore_d=10,
    pitch_x=76,
    pitch_y=51,
    shaft_d=15,
    shaft_x=-8.97,
    shaft_y=2.05,
):
    inset = tier * math.tan(math.radians(draft))
    base = s3d.at(s3d.extrude(name, s3d.rect(w, d), tier, taper=draft), z=-h / 2)
    raised = s3d.at(
        s3d.extrude("raised", s3d.rect(upper_w, d - 2 * inset), tier, taper=draft), z=-h / 2 + tier
    )
    base = s3d.join(base, raised)
    base = mounting_bores(base, bore_d, pitch_x, pitch_y, h, tier)
    pin = s3d.at(
        s3d.cylinder("shaft", shaft_d, h - 2 * tier), x=shaft_x, y=shaft_y, z=-h / 2 + 2 * tier
    )
    return s3d.join(base, pin)


def mounting_bores(part, diameter, px, py, height, tier):
    frames = s3d.grid(2, 2, px, py, on=s3d.Frame((0, 0, -height / 2 + tier)))
    return s3d.hole(part, diameter, depth=tier, on=frames)
