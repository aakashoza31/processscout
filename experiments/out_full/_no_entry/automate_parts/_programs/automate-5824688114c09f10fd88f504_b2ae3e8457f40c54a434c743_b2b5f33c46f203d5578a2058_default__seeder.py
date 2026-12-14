import math

import sand3d as s3d


def seeder_alone():
    b0 = seeder_body()
    return s3d.assembly("seeder_alone", b0)


def seeder_body():
    return s3d.group(
        "seeder_body",
        s3d.transform(seeder("seeder"), x=0, y=0, z=35.38, rx=0, ry=0, rz=0),
    )


def seeder(
    name,
    diameter=70,
    thickness=15,
    height=70.7,
    stem_d=16,
    tip_d=5.5,
    wall=1.75,
    hole_d=3.5,
    pitch_r=27.5,
    feed_r=17.5,
):
    top = height / 2
    bottom = top - thickness
    bevel = 2.5
    disk = s3d.revolve(
        name,
        s3d.poly(
            [
                (0, bottom),
                (diameter / 2, bottom),
                (diameter / 2, top - bevel),
                ((diameter - 3) / 2, top),
                (0, top),
            ]
        ),
    )
    face = s3d.Frame((0, 0, top))
    disk = drill_patterns(disk, face, hole_d, pitch_r, feed_r, thickness)
    stem = s3d.at(s3d.cone("stem", tip_d, height - thickness, d2=stem_d), z=-top)
    inner = s3d.at(
        s3d.cone("stem cavity", tip_d - 2 * wall, height - thickness, d2=stem_d - 2 * wall), z=-top
    )
    stem = s3d.cut(stem, inner)
    disk = s3d.join(disk, stem)
    return feed_branch(disk, feed_r, bottom, stem_d)


def drill_patterns(ob, face, hole_d, pitch_r, feed_r, depth):
    s3d.hole(ob, hole_d, depth=depth, on=s3d.ring(12, pitch_r, start=15, on=face))
    s3d.hole(ob, 5.5, depth=depth, on=s3d.ring(3, 12.5, start=90, on=face))
    s3d.hole(ob, 5.5, depth=depth, csk=(8.5, 43.6), on=s3d.ring(3, feed_r, start=270, on=face))
    return ob


def feed_branch(ob, r, z, d):
    path = s3d.spline(
        [
            (0, -r, z + 1),
            (0, -r, z - 5),
            (0, -r / 2, z - 8),
            (0, -d / 2, z - 14),
            (0, -d / 2 + 2, z - 20),
        ],
        tangents=((0, 0, -1), (0, 0, -1)),
    )
    branch = s3d.wire("feed branch", path, 10)
    channel = s3d.wire("feed channel", path, 5)
    branch = s3d.cut(branch, channel)
    return s3d.join(ob, branch)
