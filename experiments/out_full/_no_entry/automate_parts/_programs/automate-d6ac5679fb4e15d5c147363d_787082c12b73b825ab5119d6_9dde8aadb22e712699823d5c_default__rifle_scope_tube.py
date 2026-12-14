import math

import sand3d as s3d


def rifle_scope_tube_alone():
    b0 = rifle_scope_tube_body()
    return s3d.assembly("rifle_scope_tube_alone", b0)


def rifle_scope_tube_body():
    return s3d.group(
        "rifle_scope_tube_body",
        s3d.transform(rifle_scope_tube("rifle_scope_tube"), x=0, y=0, z=37.7, rx=0, ry=0, rz=0),
    )


def rifle_scope_tube(
    name,
    length=342.91,
    end_d=50.8,
    tube_d=29.21,
    bore_d=19.05,
    mount_d=38.1,
    mount_width=13.97,
    mount_pitch=76.2,
    axis_x=1.19,
    axis_z=3.4,
    turret_y=19.05,
    knob_d=19.24,
    stem_d=5.08,
    stem_h=15.24,
):
    scope = s3d.at(turned_tube(name, length, end_d, tube_d, bore_d), rx=-90, x=axis_x, z=axis_z)
    frames = s3d.grid(1, 2, 0, mount_pitch, on=s3d.Frame((axis_x, turret_y, axis_z)))
    s3d.join(scope, s3d.at(scope_mount(mount_d, tube_d, mount_width), on=frames))
    stem = s3d.at(
        s3d.cylinder("adjustment stem", stem_d, stem_h),
        x=axis_x,
        y=turret_y,
        z=axis_z + mount_d / 2 - stem_d / 2,
    )
    cap = s3d.at(
        s3d.cylinder("stem cap", tube_d / 2, stem_d / 4),
        x=axis_x,
        y=turret_y,
        z=axis_z + mount_d / 2 - stem_d / 2 + stem_h,
    )
    saddle = s3d.at(
        s3d.cylinder("turret saddle", knob_d, stem_d / 2),
        x=axis_x,
        y=turret_y,
        z=axis_z + tube_d / 2 - stem_d / 2,
    )
    side = adjustment_drum(knob_d, stem_h, stem_d)
    side = s3d.at(side, ry=-90, x=axis_x - tube_d / 2, y=turret_y, z=axis_z)
    other = s3d.at(
        adjustment_drum(knob_d, stem_d, stem_d), ry=90, x=axis_x + tube_d / 2, y=turret_y, z=axis_z
    )
    return s3d.join(scope, stem, cap, saddle, side, other)


def turned_tube(name, length, end_d, tube_d, bore_d):
    r = end_d / 2
    t = tube_d / 2
    b = bore_d / 2
    wall = 2.54
    outline = s3d.poly(
        [
            (r, -length / 2),
            (r, -96),
            s3d.spline([(r, -96), (24, -82), (19, -62), (t, -31)]),
            (t, 50),
            (20.59, 98),
            (r, 125),
            (r, length / 2),
            (r - wall, length / 2),
            (r - wall, 143),
            (20.32, 133),
            (20.32, 99),
            (b, 63),
            (b, -26),
            (20.32, -96),
            (20.32, -133),
            (r - wall, -143),
            (r - wall, -length / 2),
        ]
    )
    return s3d.revolve(name, outline)


def scope_mount(d, tube_d, width):
    ring = s3d.extrude("mount", s3d.circle(d), width, both=True)
    s3d.hole(ring, tube_d)
    ring = s3d.at(ring, rx=90)
    leg = s3d.extrude(
        "mount leg",
        s3d.poly(
            [
                (d / 2 - 5, -7),
                (d / 2, -7),
                (d / 2 - 3, -28),
                (d / 2 - 3, -40),
                (d / 2 - 10, -40),
                (d / 2 - 10, -33),
            ]
        ),
        width,
        both=True,
    )
    leg = s3d.at(leg, rx=90)
    s3d.hole(leg, width / 3, on=s3d.Frame((d / 2 - 6.5, -width / 2, -35), normal=(0, -1, 0)))
    return s3d.join(ring, leg, s3d.transform(s3d.copy(leg), mirror="x"))


def adjustment_drum(d, length, rim):
    drum = s3d.cylinder("drum", d, length)
    lip = s3d.at(s3d.cylinder("drum rim", d + rim / 2, rim), z=length - rim / 2)
    return s3d.join(drum, lip)
