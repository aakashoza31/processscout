import math

import sand3d as s3d


def lever_arm_alone():
    b0 = lever_arm_body()
    return s3d.assembly("lever_arm_alone", b0)


def lever_arm_body():
    return s3d.group(
        "lever_arm_body",
        s3d.transform(lever_arm("lever_arm"), x=0, y=0, z=4.72, rx=0, ry=0, rz=0),
    )


def lever_arm(name, w=12.7, length=306.59, t=9.45):
    arm = s3d.extrude(name, s3d.rect(w, length), t, both=True)
    holes = [
        (-12.52, 0.65, 5.33),
        (-57.1, 0.65, 5.41),
        (-41.98, 0.91, 5.46),
        (-76.74, 0.65, 5.72),
        (-27.11, 0.65, 5.93),
        (-0.84, 0.38, 6.05),
    ]
    for y, x, diameter in holes:
        s3d.hole(arm, diameter, on=(x, y))
    return arm
