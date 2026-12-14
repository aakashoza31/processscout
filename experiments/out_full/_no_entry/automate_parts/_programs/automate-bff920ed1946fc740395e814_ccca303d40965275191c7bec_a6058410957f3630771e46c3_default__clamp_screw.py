import math

import sand3d as s3d


def clamp_screw_alone():
    b0 = clamp_screw_body()
    return s3d.assembly("clamp_screw_alone", b0)


def clamp_screw_body():
    return s3d.group(
        "clamp_screw_body",
        s3d.transform(clamp_screw("clamp_screw"), x=0, y=0, z=6, rx=0, ry=0, rz=0),
    )


def clamp_screw(
    name,
    shaft_d=6.5,
    shaft_l=47.84,
    tip_d=4,
    head_d=20,
    head_base=24.16,
    tip_end=-25.84,
    socket_w=5,
    pitch=1,
):
    major_d = shaft_d + pitch
    shaft = s3d.thread(name, major_d, shaft_l, pitch)
    shaft = s3d.at(shaft, rx=-90, y=head_base - shaft_l)
    tip = screw_tip(major_d, tip_d, tip_end)
    head = screw_head(head_d, head_base, socket_w)
    return s3d.join(shaft, tip, head)


def screw_tip(d, small_d, end):
    length = (d - small_d) / 2 / math.tan(math.radians(30))
    return s3d.at(s3d.cone("tip", small_d, length, d2=d), rx=-90, y=end)


def screw_head(d, base, socket):
    radius = d / 2
    center = base - radius * 0.8
    head = s3d.at(s3d.sphere("head", d), z=-radius)
    head = s3d.at(head, y=center)
    clip = s3d.at(s3d.extrude("cap_limit", s3d.rect(d, d), radius, both=True), y=base + radius / 2)
    clip = s3d.at(clip, rx=90)
    head = s3d.intersect(head, clip)
    s3d.pocket(
        head, s3d.rect(socket, socket), depth=radius, on=s3d.Frame((0, base + radius, 0), (0, 1, 0))
    )
    return head
