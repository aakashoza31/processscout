import math

import sand3d as s3d


def mounting_rail_alone():
    b0 = mounting_rail_body()
    return s3d.assembly("mounting_rail_alone", b0)


def mounting_rail_body():
    return s3d.group(
        "mounting_rail_body",
        s3d.transform(mounting_rail("mounting_rail"), x=0, y=0, z=19.05, rx=0, ry=0, rz=0),
    )


def mounting_rail(
    name,
    width=76.2,
    length=381,
    height=38.1,
    radius=63.5,
    pitch=56.15,
    peg_width=22.86,
    peg_depth=14.05,
    peg_pitch=40.64,
    rounding=5.08,
):
    crown = height / 2
    base = crown - radius + math.sqrt(radius**2 - (width / 2) ** 2)
    angle = math.degrees(math.asin(width / (2 * radius)))
    profile = s3d.poly(
        [
            (width / 2, base),
            s3d.arc(center=(0, crown - radius), r=radius, start=90 - angle, end=90 + angle),
            (-width / 2, base),
        ]
    )
    rail = s3d.at(s3d.extrude(name, profile, length, both=True), rx=90)
    peg = mounting_peg(peg_width, peg_depth, base + height / 2, rounding)
    pegs = s3d.at(peg, on=s3d.grid(2, 6, peg_pitch, pitch), z=-height / 2)
    return s3d.join(rail, pegs)


def mounting_peg(width, depth, height, r):
    peg = s3d.extrude("peg", s3d.rect(width, depth, r=r), height)
    return s3d.fillet(peg, r, edges="bottom")
