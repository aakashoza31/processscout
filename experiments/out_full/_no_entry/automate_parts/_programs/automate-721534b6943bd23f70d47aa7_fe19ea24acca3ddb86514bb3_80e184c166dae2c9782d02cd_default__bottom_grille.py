import math

import sand3d as s3d


def bottom_grille_alone():
    b0 = bottom_grille_body()
    return s3d.assembly("bottom_grille_alone", b0)


def bottom_grille_body():
    return s3d.group(
        "bottom_grille_body",
        s3d.transform(bottom_grille("bottom_grille"), x=0, y=0, z=2.67, rx=0, ry=0, rz=0),
    )


def bottom_grille(
    name,
    w=55.1,
    d=56.88,
    t=5.35,
    plate_t=3,
    hex_d=8.5,
    pitch=13.85,
    row_pitch=8.5,
    corner_r=6.09,
    boss_d=7,
    boss_h=1.85,
    mount_d=6,
    hole_d=2.5,
    mount_x=20.12,
    mount_y=21.06,
    bevel=0.75,
):
    bottom = -t / 2
    plate = s3d.at(s3d.extrude(name, s3d.rect(w, d, r=corner_r), plate_t), z=bottom)
    vent_pattern(plate, hex_d, pitch, row_pitch, bevel)
    pads = s3d.at(
        s3d.cylinder("pads", boss_d, boss_h),
        on=s3d.grid(2, 2, 2 * mount_x, 2 * mount_y),
        z=bottom + plate_t,
    )
    plate = s3d.join(plate, pads)
    lips = s3d.at(
        s3d.cylinder("lips", hole_d + 1, t - plate_t - boss_h),
        on=s3d.grid(2, 2, 2 * mount_x, 2 * mount_y),
        z=bottom + plate_t + boss_h,
    )
    plate = s3d.join(plate, lips)
    mounting_holes(plate, hole_d, mount_d, mount_x, mount_y, bevel)
    return plate


def vent_pattern(plate, diameter, pitch, row_pitch, bevel):
    profile = s3d.polygon(6, diameter)
    top = s3d.bbox(plate, "+Z")
    s3d.pocket(plate, profile, on=s3d.grid(2, 1, pitch, on=top).move(y=2 * row_pitch))
    s3d.pocket(plate, profile, on=s3d.grid(3, 1, pitch, on=top).move(y=row_pitch))
    s3d.pocket(plate, profile, on=s3d.grid(2, 1, pitch, on=top))
    s3d.pocket(plate, profile, on=s3d.grid(3, 1, pitch, on=top).move(y=-row_pitch))
    s3d.pocket(plate, profile, on=s3d.grid(2, 1, pitch, on=top).move(y=-2 * row_pitch))
    s3d.chamfer(plate, bevel, edges="cut")


def mounting_holes(plate, hole_d, counter_d, x, y, bevel):
    s3d.hole(plate, hole_d, on=s3d.grid(2, 2, 2 * x, 2 * y))
    underside = s3d.bbox(plate, "-Z")
    s3d.hole(
        plate,
        counter_d,
        depth=1 + bevel,
        csk=(counter_d + 2 * bevel, 90),
        on=s3d.grid(2, 2, 2 * x, 2 * y, on=underside),
    )
