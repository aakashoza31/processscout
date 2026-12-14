import math

import sand3d as s3d


def socket_head_bolt_alone():
    b0 = socket_head_bolt_body()
    return s3d.assembly("socket_head_bolt_alone", b0)


def socket_head_bolt_body():
    return s3d.group(
        "socket_head_bolt_body",
        s3d.transform(socket_head_bolt("socket_head_bolt"), x=0, y=0, z=24.25, rx=0, ry=0, rz=0),
    )


def socket_head_bolt(
    name,
    head_d=25,
    head_base=2.25,
    head_top=24.25,
    shank_d=15,
    shank_l=23.62,
    bore_d=6.35,
    flute_d=19.83,
    flute_r=20.91,
    pitch=3,
    cap_d=19.59,
    shoulder_d=19,
):
    bevel = (head_d - shoulder_d) / 2
    head = s3d.revolve(
        name,
        s3d.poly(
            [
                (0, head_base),
                (shoulder_d / 2, head_base),
                (head_d / 2, head_base + bevel),
                (head_d / 2, head_top - (head_d - cap_d) / 2),
                (cap_d / 2, head_top),
                (0, head_top),
            ]
        ),
    )
    head = flute_head(head, flute_d, flute_r, head_top - head_base, head_base)
    core = s3d.at(s3d.cylinder(name + "_core", shank_d - 2, shank_l + 2), z=head_base - shank_l - 2)
    thread = s3d.at(
        s3d.thread(name + "_thread", shank_d, shank_l, pitch), z=head_base - shank_l - 2
    )
    head = s3d.join(head, core, thread)
    return axial_bore(head, bore_d, head_top - 2)


def flute_head(ob, diameter, radius, length, base):
    tool = s3d.at(s3d.cylinder("flute", diameter, length), z=base)
    return s3d.cut(ob, s3d.at(tool, on=s3d.ring(6, radius, start=90)))


def axial_bore(ob, diameter, top):
    return s3d.hole(ob, diameter, on=s3d.Frame((0, 0, top), normal=(0, 0, -1)))
