import math

import sand3d as s3d


def filament_drive_gear_alone():
    b0 = filament_drive_gear_body()
    return s3d.assembly("filament_drive_gear_alone", b0)


def filament_drive_gear_body():
    return s3d.group(
        "filament_drive_gear_body",
        s3d.transform(
            filament_drive_gear("filament_drive_gear"), x=0, y=0, z=8.04, rx=0, ry=0, rz=0
        ),
    )


def filament_drive_gear(
    name,
    shaft_d=12.6,
    width=11,
    bore_d=5,
    groove_ring=14.84,
    groove_r=2.09,
    groove_y=2.465,
    cone_d=12.19,
    cone_angle=27.02,
    edge=0.255,
    radial_d=3,
    radial_y=-2.33,
):
    radius = shaft_d / 2
    half = width / 2
    major = groove_ring / 2
    small = cone_d / 2
    reach = math.sqrt(groove_r**2 - (major - small) ** 2)
    run = (radius - small) / math.tan(math.radians(cone_angle))
    start = math.degrees(math.atan2(-reach, small - major))
    end = -360 - start
    outline = s3d.poly(
        [
            (0, -half),
            (radius - edge, -half),
            (radius, -half + edge),
            (radius, groove_y - reach - run),
            (small, groove_y - reach),
            s3d.arc(center=(major, groove_y), r=groove_r, start=start, end=end),
            (radius, groove_y + reach + run),
            (radius, half - edge),
            (radius - edge, half),
            (0, half),
        ]
    )
    gear = s3d.transform(s3d.revolve(name, outline), rx=90)
    gear = s3d.transform(gear, mirror="y")
    gear = axial_bore(gear, bore_d, width, edge)
    gear = radial_bore(gear, radial_d, radial_y, radius)
    return gear


def axial_bore(gear, diameter, length, edge):
    return s3d.hole(
        gear,
        diameter,
        on=s3d.Frame((0, -length / 2, 0), normal=(0, -1, 0)),
        csk=(diameter + 2 * edge, 90),
    )


def radial_bore(gear, diameter, y, radius):
    return s3d.hole(gear, diameter, depth=radius, on=s3d.Frame((0, y, radius)))
