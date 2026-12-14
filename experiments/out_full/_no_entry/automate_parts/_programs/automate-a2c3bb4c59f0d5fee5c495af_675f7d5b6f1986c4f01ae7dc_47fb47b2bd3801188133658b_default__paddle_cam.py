import math

import sand3d as s3d


def paddle_cam_alone():
    b0 = paddle_cam_body()
    return s3d.assembly("paddle_cam_alone", b0)


def paddle_cam_body():
    return s3d.group(
        "paddle_cam_body",
        s3d.transform(paddle_cam("paddle_cam"), x=0, y=0, z=37.79, rx=0, ry=0, rz=0),
    )


def paddle_cam(name, w=48.82, t=3.18, h=75.58):
    r = w / 2
    head_z = h - r
    neck_w = w * 0.43
    neck_top = head_z - r * 0.72
    head = s3d.at(s3d.extrude("head", s3d.circle(w), t, both=True), y=head_z)
    neck_profile = s3d.poly(
        [
            (-neck_w / 2, 0),
            (neck_w / 2, 0),
            (neck_w / 2, neck_top),
            (r, head_z - r * 0.42),
            (-r, head_z - r * 0.42),
            (-neck_w / 2, neck_top),
        ]
    )
    neck = s3d.extrude("neck", neck_profile, t, both=True)
    s3d.join(head, neck)
    s3d.transform(head, rx=90, z=-h / 2)
    slot = s3d.at(s3d.box("fork_slot", t, h * 0.20, t * 2), z=-h / 2 + h * 0.10)
    s3d.cut(head, slot)
    return head
