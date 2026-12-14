import math

import sand3d as s3d


def rotor_cage_alone():
    b0 = rotor_cage_body()
    return s3d.assembly("rotor_cage_alone", b0)


def rotor_cage_body():
    return s3d.group(
        "rotor_cage_body",
        s3d.transform(rotor_cage("rotor_cage"), x=0, y=0, z=52.45, rx=0, ry=0, rz=0),
    )


def rotor_cage(
    name,
    diameter=76.2,
    height=104.9,
    plate=3.3,
    bore_d=12.7,
    web_t=1.5,
    web_inner=19.2,
    web_outer=34.23,
    skew=1.7,
    hole_d=2.8,
    hole_pitch=14,
):
    bottom = s3d.at(
        s3d.extrude(name, s3d.circle(diameter), plate, both=True), z=-(height - plate) / 2
    )
    top = s3d.at(s3d.extrude("top", s3d.circle(diameter), plate, both=True), z=(height - plate) / 2)
    cage = s3d.join(bottom, top)
    cage = add_vanes(cage, height - 2 * plate, web_t, web_inner, web_outer, skew)
    s3d.hole(cage, bore_d)
    s3d.hole(cage, hole_d, on=s3d.grid(2, 2, hole_pitch, hole_pitch))
    return cage


def add_vanes(cage, height, thickness, inner, outer, skew):
    outline = s3d.poly(
        [
            (-skew - thickness / 2, inner),
            (-thickness / 2, outer),
            (thickness / 2, outer),
            (-skew + thickness / 2, inner),
        ]
    )
    vane = s3d.extrude("vane", outline, height, both=True)
    return s3d.join(cage, s3d.at(vane, on=s3d.ring(10, 0)))
