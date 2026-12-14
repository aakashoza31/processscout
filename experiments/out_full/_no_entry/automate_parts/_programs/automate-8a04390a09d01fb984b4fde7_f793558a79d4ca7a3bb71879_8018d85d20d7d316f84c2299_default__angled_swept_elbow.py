import math

import sand3d as s3d


def angled_swept_elbow_alone():
    b0 = angled_swept_elbow_body()
    return s3d.assembly("angled_swept_elbow_alone", b0)


def angled_swept_elbow_body():
    return s3d.group(
        "angled_swept_elbow_body",
        s3d.transform(angled_swept_elbow("angled_swept_elbow"), x=0, y=0, z=25.4, rx=0, ry=0, rz=0),
    )


def angled_swept_elbow(name, outer_d=25.4, inner_d=20.4, width=55.33, length=79.53, turn=75):
    start_x = -width / 2 + outer_d / 2
    end_x = width / 2 - outer_d / 2 * 0.259
    end_y = -length / 2 + outer_d / 2 * 0.966
    path = s3d.spline(
        [(start_x, length / 2, 0), (start_x + outer_d / 4, 0, 0), (end_x, end_y, 0)],
        tangents=((0, -1, 0), (0.966, -0.259, 0)),
    )
    elbow = s3d.sweep(name, s3d.circle(outer_d), path)
    return s3d.shell(elbow, (outer_d - inner_d) / 2, open="start end")
