import math

import sand3d as s3d


def control_link_alone():
    b0 = control_link_body()
    return s3d.assembly("control_link_alone", b0)


def control_link_body():
    return s3d.group(
        "control_link_body",
        s3d.transform(control_link("control_link"), x=0, y=0, z=1, rx=0, ry=0, rz=0),
    )


def control_link(name, width=12, length=33, thickness=2):
    shank_width = width * 2 / 3
    eye_d = width
    eye_y = 10.5
    end_y = -12.5
    shoulder_y = 3.76
    shank = s3d.extrude(name, s3d.rect(shank_width, shoulder_y - end_y), thickness, both=True)
    shank = s3d.at(shank, y=(shoulder_y + end_y) / 2)
    eye = s3d.extrude("eye", s3d.circle(eye_d), thickness, both=True)
    eye = s3d.at(eye, y=eye_y)
    cap = s3d.extrude("end", s3d.circle(shank_width), thickness, both=True)
    cap = s3d.at(cap, y=end_y)
    s3d.join(shank, eye, cap)
    s3d.hole(shank, 4, on=(0, eye_y))
    s3d.hole(shank, 2.5, on=(0, -4.5))
    s3d.hole(shank, 2.5, on=(0, end_y))
    return shank
