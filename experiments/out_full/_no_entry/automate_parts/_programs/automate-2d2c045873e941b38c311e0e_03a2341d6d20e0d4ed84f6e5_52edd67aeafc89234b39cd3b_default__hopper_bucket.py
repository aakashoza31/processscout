import math

import sand3d as s3d


def hopper_bucket_alone():
    b0 = hopper_bucket_body()
    return s3d.assembly("hopper_bucket_alone", b0)


def hopper_bucket_body():
    return s3d.group(
        "hopper_bucket_body",
        s3d.transform(hopper_bucket("hopper_bucket"), x=0, y=0, z=120, rx=0, ry=0, rz=0),
    )


def hopper_bucket(name, w=260, d=260, h=240, wall=15, base_lift=10, bore_d=25, roof_drop=80):
    outline = s3d.poly(
        [
            (-w / 2, -h / 2),
            (w / 2, -h / 2),
            (w / 2, h / 2 - roof_drop),
            (0, h / 2),
            (-w / 2, h / 2 - roof_drop),
        ]
    )
    bucket = s3d.extrude(name, outline, d, both=True)
    bucket = s3d.at(bucket, rx=90)
    hollow_bucket(bucket, w, d, h, wall, base_lift)
    s3d.hole(bucket, bore_d)
    return bucket


def hollow_bucket(bucket, w, d, h, wall, base_lift):
    opening = s3d.rect(w - 2 * wall, d - 2 * wall)
    s3d.pocket(
        bucket, opening, depth=h, on=s3d.Frame((0, 0, -h / 2 + base_lift + wall), normal=(0, 0, -1))
    )
    s3d.pocket(bucket, opening, depth=base_lift, on=s3d.Frame((0, 0, -h / 2), normal=(0, 0, -1)))
    return bucket
