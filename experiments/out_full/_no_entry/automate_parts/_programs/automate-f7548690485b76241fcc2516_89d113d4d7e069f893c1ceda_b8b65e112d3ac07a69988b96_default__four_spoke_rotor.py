import math

import sand3d as s3d


def four_spoke_rotor_alone():
    b0 = four_spoke_rotor_body()
    return s3d.assembly("four_spoke_rotor_alone", b0)


def four_spoke_rotor_body():
    return s3d.group(
        "four_spoke_rotor_body",
        s3d.transform(four_spoke_rotor("four_spoke_rotor"), x=0, y=0, z=6.01, rx=0, ry=0, rz=0),
    )


def four_spoke_rotor(
    name,
    span=56.59,
    blade_w=15,
    blade_h=5,
    shaft_d=6,
    shaft_l=5,
    hub_d=8.5,
    hub_l=2.5,
    tip_chamfer=0.5,
):
    half_l = (span * math.sqrt(2) - blade_w) / 2
    half_w = blade_w / 2
    base_z = -(blade_h + hub_l + shaft_l) / 2 + tip_chamfer
    outline = s3d.poly(
        [
            (-half_w, -half_l),
            (half_w, -half_l),
            (half_w, -half_w),
            (half_l, -half_w),
            (half_l, half_w),
            (half_w, half_w),
            (half_w, half_l),
            (-half_w, half_l),
            (-half_w, half_w),
            (-half_l, half_w),
            (-half_l, -half_w),
            (-half_w, -half_w),
        ]
    )
    body = s3d.at(s3d.extrude(name, outline, blade_h, taper=45), z=base_z, rz=45)
    hub = s3d.at(s3d.cylinder("hub", hub_d, hub_l), z=base_z + blade_h)
    shaft = shaft_tip(shaft_d, shaft_l, tip_chamfer)
    shaft = s3d.at(shaft, z=base_z + blade_h + hub_l)
    return s3d.join(body, hub, shaft)


def shaft_tip(d, length, bevel):
    shaft = s3d.cylinder("shaft", d, length)
    return s3d.chamfer(shaft, bevel, edges="top", angle=45)
