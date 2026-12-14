import math

import sand3d as s3d


def pinion_gear_alone():
    b0 = pinion_gear_body()
    return s3d.assembly("pinion_gear_alone", b0)


def pinion_gear_body():
    return s3d.group(
        "pinion_gear_body",
        s3d.transform(pinion_gear("pinion_gear"), x=0, y=0, z=14.85, rx=0, ry=0, rz=0),
    )


def pinion_gear(
    name,
    diameter=31.17,
    root_d=27.69,
    width=7,
    boss_d=10,
    boss_h=1,
    bore_d=6,
    spline_d=1,
    sector_angle=50,
    cone_angle=49.52,
    rim_length=1.02,
):
    thickness = width - 2 * boss_h
    root = root_d / 2
    radius = diameter / 2
    slope_h = (radius - root) / math.tan(math.radians(cone_angle))
    rim_start = thickness / 2 - rim_length
    core = s3d.extrude(name, s3d.circle(root_d), thickness, both=True)
    flange_sectors(core, root, radius, thickness, rim_start, slope_h, sector_angle, spline_d)
    boss = s3d.at(s3d.cylinder("boss", boss_d, boss_h), z=thickness / 2)
    other = s3d.transform(s3d.copy(boss), mirror="z")
    s3d.join(core, boss, other)
    splined_bore(core, bore_d, spline_d, width)
    return s3d.at(core, rx=90)


def flange_sectors(ob, root, radius, thickness, rim_start, slope_h, angle, overlap):
    rim = s3d.revolve(
        "rim",
        s3d.poly(
            [
                (root - overlap, -thickness / 2),
                (radius, -thickness / 2),
                (radius, -rim_start),
                (root, -rim_start + slope_h),
                (root, rim_start - slope_h),
                (radius, rim_start),
                (radius, thickness / 2),
                (root - overlap, thickness / 2),
            ]
        ),
        angle=angle,
    )
    return s3d.join(ob, s3d.at(rim, on=s3d.ring(4, 0, start=(90 - angle) / 2)))


def splined_bore(ob, diameter, spline_d, width):
    s3d.hole(ob, diameter)
    rib = s3d.extrude("spline", s3d.circle(spline_d), width, both=True)
    web = s3d.at(
        s3d.extrude("spline_web", s3d.rect(spline_d, spline_d), width, both=True), x=spline_d / 2
    )
    s3d.join(rib, web)
    ribs = s3d.at(rib, on=s3d.ring(4, (diameter - spline_d) / 2))
    return s3d.join(ob, ribs)
