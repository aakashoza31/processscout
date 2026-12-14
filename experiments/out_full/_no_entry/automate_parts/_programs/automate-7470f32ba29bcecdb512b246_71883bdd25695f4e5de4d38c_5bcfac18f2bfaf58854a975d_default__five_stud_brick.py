import math

import sand3d as s3d


def five_stud_brick_alone():
    b0 = five_stud_brick_body()
    return s3d.assembly("five_stud_brick_alone", b0)


def five_stud_brick_body():
    return s3d.group(
        "five_stud_brick_body",
        s3d.transform(five_stud_brick("five_stud_brick"), x=0, y=0, z=5.7, rx=0, ry=0, rz=0),
    )


def five_stud_brick(
    name, w=15.6, length=39, h=9.6, stud_d=4.8, stud_h=1.8, wall=1.4, pitch=7.8, bore_d=5, tube_d=6
):
    body = s3d.extrude(name, s3d.rect(w, length), h, both=True)
    body = s3d.at(body, z=-0.9)
    cavity = s3d.extrude(
        "underside cavity", s3d.rect(w - 2 * wall, length - 2 * wall), 8.2, both=True
    )
    cavity = s3d.at(cavity, z=-1.6)
    s3d.cut(body, cavity)
    studs = s3d.at(s3d.cylinder("top stud", stud_d, stud_h), z=3.9)
    studs = s3d.at(studs, on=s3d.grid(2, 5, pitch, pitch))
    s3d.join(body, studs)
    add_tubes(body, tube_d, bore_d, pitch)
    return body


def add_tubes(body, tube_d, bore_d, pitch):
    tube = s3d.extrude("tube", s3d.circle(tube_d), 8.2, both=True)
    tube = s3d.cut(tube, s3d.extrude("tube bore", s3d.circle(bore_d), 8.2, both=True))
    tube = s3d.at(tube, z=-1.6)
    tubes = s3d.at(tube, on=s3d.grid(1, 4, 0, pitch))
    s3d.join(body, tubes)
    return body
