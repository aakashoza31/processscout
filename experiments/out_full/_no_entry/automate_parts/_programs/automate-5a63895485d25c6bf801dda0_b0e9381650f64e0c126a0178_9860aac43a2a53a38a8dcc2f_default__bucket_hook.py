import math

import sand3d as s3d


def bucket_hook_alone():
    b0 = bucket_hook_body()
    return s3d.assembly("bucket_hook_alone", b0)


def bucket_hook_body():
    return s3d.group(
        "bucket_hook_body",
        s3d.transform(bucket_hook("bucket_hook"), x=0, y=0, z=43.44, rx=0, ry=0, rz=0),
    )


def bucket_hook(
    name,
    bucket_d=25.4,
    bucket_h=38.1,
    shaft_d=3.17,
    shaft_l=38.24,
    bottom=-43.22,
    reach=9.7,
    rise=8.45,
    drop=4.5,
):
    bucket = s3d.at(s3d.cylinder(name, bucket_d, bucket_h), z=bottom)
    stem_base = bottom + bucket_h
    stem = s3d.at(s3d.cylinder("stem", shaft_d, shaft_l), z=stem_base)
    hook = bent_tip(stem_base + shaft_l, shaft_d, reach, rise, drop)
    return s3d.join(bucket, stem, hook)


def bent_tip(top, diameter, reach, rise, drop):
    path = s3d.spline(
        [
            (0, 0, top - diameter / 2),
            (0, 0, top),
            (reach * 0.08, 0, top + rise * 0.58),
            (reach * 0.26, 0, top + rise * 0.89),
            (reach * 0.6, 0, top + rise),
            (reach * 0.87, 0, top + rise * 0.9),
            (reach, 0, top + rise - drop / 2),
            (reach, 0, top + rise - drop),
        ],
        tangents=((0, 0, 1), (0, 0, -1)),
    )
    return s3d.wire("hook", path, diameter)
