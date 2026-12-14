import math

import sand3d as s3d


def connecting_link_alone():
    b0 = connecting_link_body()
    return s3d.assembly("connecting_link_alone", b0)


def connecting_link_body():
    return s3d.group(
        "connecting_link_body",
        s3d.transform(connecting_link("connecting_link"), x=0, y=0, z=19.78, rx=0, ry=0, rz=0),
    )


def connecting_link(
    name,
    length=150,
    width=25,
    height=25,
    end_x=75.51,
    shoulder_x=-44.49,
    left_eye_x=-61.99,
    lower_eye_x=-12.83,
    bore_d=20,
    edge_r=1,
    eye_width=20,
):
    bottom = -height / 4
    eye_z = height / 4
    bar_length = end_x - shoulder_x
    body = s3d.at(
        s3d.extrude(name, s3d.rect(bar_length, width), height, both=True),
        x=(end_x + shoulder_x) / 2,
        z=eye_z,
    )
    pad = s3d.at(
        s3d.extrude("eye_pad", s3d.rect(shoulder_x - left_eye_x, eye_width), height, both=True),
        x=(shoulder_x + left_eye_x) / 2,
        z=eye_z,
    )
    end_eye = s3d.at(
        s3d.extrude("end_eye", s3d.circle(height), eye_width, both=True),
        x=left_eye_x,
        z=eye_z,
        rx=90,
    )
    lower_eye = s3d.at(
        s3d.extrude("lower_eye", s3d.circle(height), width, both=True),
        x=lower_eye_x,
        z=bottom,
        rx=90,
    )
    body = s3d.join(body, pad, end_eye, lower_eye)
    body = round_link(body, edge_r)
    body = bore_eye(body, bore_d, left_eye_x, eye_z)
    body = bore_eye(body, bore_d, lower_eye_x, bottom)
    return body


def round_link(body, radius):
    return s3d.fillet(body, radius)


def bore_eye(body, diameter, x, z):
    return s3d.hole(body, diameter, on=s3d.Frame((x, 0, z), (0, 1, 0)))
