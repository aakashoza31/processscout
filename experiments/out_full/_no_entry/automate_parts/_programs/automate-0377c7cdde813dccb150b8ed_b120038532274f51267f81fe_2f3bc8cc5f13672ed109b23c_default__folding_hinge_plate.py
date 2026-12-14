import math

import sand3d as s3d


def folding_hinge_plate_alone():
    b0 = folding_hinge_plate_body()
    return s3d.assembly("folding_hinge_plate_alone", b0)


def folding_hinge_plate_body():
    return s3d.group(
        "folding_hinge_plate_body",
        s3d.transform(
            folding_hinge_plate("folding_hinge_plate"), x=0, y=0, z=124.65, rx=0, ry=0, rz=0
        ),
    )


def folding_hinge_plate(
    name,
    w=117.15,
    t=5,
    h=249.3,
    lobe_r=33,
    outer_r=84.15,
    crown_r=20.465,
    neck_r=19.235,
    waist_r=48.93,
    foot_r=15,
    pin_d=12,
    mount_d=9,
    mount_pitch=90,
    pin_pitch=15,
):
    # Arc centres in the plate's X/Z drawing.
    lobe = (-25.57, 47.96)
    crown = (4.32, 104.19)
    neck = (-35.08, 99.32)
    waist = (-36.29, -33.27)
    foot = (w / 2 - foot_r, -h / 2 + foot_r)
    a = direction(lobe, crown)
    b = direction(crown, neck) + 360
    c = direction(lobe, neck)
    d = direction(waist, lobe)
    slope = 11
    profile = s3d.poly(
        [
            (w / 2, foot[1]),
            (w / 2, lobe[1]),
            s3d.arc(center=lobe, r=outer_r, start=0, end=a),
            s3d.arc(center=crown, r=crown_r, start=a, end=b),
            s3d.arc(center=neck, r=neck_r, start=b - 180, end=c - 180),
            s3d.arc(center=lobe, r=lobe_r, start=c, end=d + 180),
            s3d.arc(center=waist, r=waist_r, start=d, end=slope),
            s3d.arc(center=foot, r=foot_r, start=180 + slope, end=360),
        ]
    )
    plate = s3d.extrude(name, profile, t, both=True)
    plate = pin_pattern(plate, pin_d, lobe, outer_r - crown_r, a, pin_pitch)
    plate = s3d.hole(plate, pin_d, on=lobe)
    plate = s3d.hole(
        plate,
        mount_d,
        on=s3d.grid(1, 2, 0, mount_pitch, on=s3d.Frame((foot[0], foot[1] + mount_pitch / 2, 0))),
    )
    return s3d.at(plate, rx=90)


def direction(a, b):
    return math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))


def pin_pattern(plate, diameter, center, radius, start, pitch):
    return s3d.hole(
        plate,
        diameter,
        on=s3d.ring(
            3,
            radius,
            start=start - 2 * pitch,
            angle=2 * pitch,
            on=s3d.Frame((center[0], center[1], 0)),
        ),
    )
