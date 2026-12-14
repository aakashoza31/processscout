import math

import sand3d as s3d


def gear_alone():
    b0 = gear_body()
    return s3d.assembly("gear_alone", b0)


def gear_body():
    return s3d.group(
        "gear_body",
        s3d.transform(gear("gear"), x=0, y=0, z=3.17, rx=0, ry=0, rz=0),
    )


def gear(name, teeth=25, module=1.016, width=6.35, bore=6.35, key_depth=4.76, axis_x=0.03):
    part = s3d.gear(name, teeth, module, width, bore=bore)
    part = s3d.at(part, x=axis_x, z=-width / 2, rz=180)
    keyway(part, bore / 2, key_depth, axis_x)
    return part


def keyway(part, key_width, reach, axis_x):
    return s3d.pocket(
        part, s3d.rect(key_width, reach), on=s3d.bbox(part, "+Z").move(x=axis_x, y=reach / 2)
    )
