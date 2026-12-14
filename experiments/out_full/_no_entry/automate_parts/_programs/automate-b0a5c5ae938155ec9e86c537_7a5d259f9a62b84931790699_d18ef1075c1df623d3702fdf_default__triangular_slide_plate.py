import math

import sand3d as s3d


def triangular_slide_plate_alone():
    b0 = triangular_slide_plate_body()
    return s3d.assembly("triangular_slide_plate_alone", b0)


def triangular_slide_plate_body():
    return s3d.group(
        "triangular_slide_plate_body",
        s3d.transform(
            triangular_slide_plate("triangular_slide_plate"), x=0, y=0, z=1.59, rx=0, ry=0, rz=0
        ),
    )


def triangular_slide_plate(
    name,
    w=36.75,
    d=27.75,
    t=3.18,
    hole_d=5.2,
    boss_d=11.75,
    slot_w=11,
    slot_h=4,
    slot_pitch=8,
    window_y=3,
):
    radius = boss_d / 2
    pitch = w - boss_d
    half_pitch = pitch / 2
    row_y = (d - boss_d) / 2
    tangent = math.degrees(math.atan2(-half_pitch, 2 * row_y))
    outline = s3d.poly(
        [
            (-half_pitch, d / 2),
            (half_pitch, d / 2),
            s3d.arc(center=(half_pitch, row_y), r=radius, start=90, end=tangent),
            s3d.arc(center=(0, -row_y), r=radius, start=tangent, end=-180 - tangent),
            s3d.arc(center=(-half_pitch, row_y), r=radius, start=-180 - tangent, end=-270),
        ]
    )
    plate = s3d.extrude(name, outline, t, both=True)
    drill_mounts(plate, hole_d, pitch, row_y)
    slide_windows(plate, slot_w, slot_h, slot_pitch, window_y)
    return plate


def drill_mounts(plate, diameter, pitch, row_y):
    s3d.hole(plate, diameter, on=s3d.grid(2, 1, pitch).move(y=row_y))
    s3d.hole(plate, diameter, on=(0, -row_y))


def slide_windows(plate, width, height, pitch, centre_y):
    frames = s3d.grid(1, 2, 0, pitch, on=plate.face("top")).move(y=centre_y)
    s3d.pocket(plate, s3d.rect(width, height), on=frames)
