import math

import sand3d as s3d


def actuator_rod_alone():
    b0 = actuator_rod_body()
    return s3d.assembly("actuator_rod_alone", b0)


def actuator_rod_body():
    return s3d.group(
        "actuator_rod_body",
        s3d.transform(actuator_rod("actuator_rod"), x=0, y=0, z=38.1, rx=0, ry=0, rz=0),
    )


def actuator_rod(name, width=101.6, length=520.7, height=76.2):
    eye_d = height
    eye_t = height / 3
    bore_d = height / 3
    body_end = length / 2 - 63.5
    body_len = length / 2 + body_end
    body = s3d.extrude("body", s3d.rect(width, body_len), height, both=True)
    body = s3d.at(body, y=-(length / 2 - body_end) / 2)
    eye = s3d.cylinder("eye", eye_d, eye_t)
    eye = s3d.at(eye, x=-3.4, y=length / 2 - 38.1, z=11 - eye_t / 2)
    part = s3d.join(body, eye)
    s3d.hole(part, bore_d, on=(-3.4, length / 2 - 38.1))
    return part
