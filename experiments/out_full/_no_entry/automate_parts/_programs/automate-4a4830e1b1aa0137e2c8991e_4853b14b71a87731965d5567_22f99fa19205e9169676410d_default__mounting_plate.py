import math

import sand3d as s3d


def mounting_plate_alone():
    b0 = mounting_plate_body()
    return s3d.assembly("mounting_plate_alone", b0)


def mounting_plate_body():
    return s3d.group(
        "mounting_plate_body",
        s3d.transform(mounting_plate("mounting_plate"), x=0, y=0, z=37.88, rx=0, ry=0, rz=0),
    )


def mounting_plate(
    name,
    w=70.5,
    t=3,
    h=75.75,
    lobe_d=20.5,
    crown_d=41,
    bore_d=25,
    screw_d=4.5,
    side_pitch=50,
    foot_pitch=30,
    rise=25,
    crown_rise=20,
):
    r = lobe_d / 2
    top_z = h / 2 - crown_d / 2
    side_z = top_z - crown_rise
    foot_z = side_z - rise
    upper = math.degrees(
        math.acos((crown_d / 2 - r) / math.hypot(side_pitch / 2, crown_rise))
        - math.atan2(crown_rise, side_pitch / 2)
    )
    lower = -math.degrees(math.atan2((side_pitch - foot_pitch) / 2, rise))
    outline = s3d.poly(
        [
            (-foot_pitch / 2, -h / 2),
            (foot_pitch / 2, -h / 2),
            s3d.arc(center=(foot_pitch / 2, foot_z), r=r, start=-90, end=lower),
            s3d.arc(center=(side_pitch / 2, side_z), r=r, start=lower, end=upper),
            s3d.arc(center=(0, top_z), r=crown_d / 2, start=upper, end=180 - upper),
            s3d.arc(center=(-side_pitch / 2, side_z), r=r, start=180 - upper, end=180 - lower),
            s3d.arc(center=(-foot_pitch / 2, foot_z), r=r, start=180 - lower, end=270),
        ]
    )
    plate = s3d.extrude(name, outline, t, both=True)
    plate = mounting_bores(plate, bore_d, screw_d, top_z, side_z, foot_z, side_pitch, foot_pitch)
    return s3d.at(plate, rx=90)


def mounting_bores(plate, bore_d, screw_d, top_z, side_z, foot_z, side_pitch, foot_pitch):
    s3d.hole(plate, bore_d, on=(0, top_z))
    s3d.hole(plate, screw_d, on=s3d.grid(2, 1, side_pitch).move(y=side_z))
    s3d.hole(plate, screw_d, on=s3d.grid(2, 1, foot_pitch).move(y=foot_z))
    return plate
