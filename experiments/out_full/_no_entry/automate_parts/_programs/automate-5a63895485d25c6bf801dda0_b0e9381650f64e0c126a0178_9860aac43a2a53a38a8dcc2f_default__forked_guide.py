import math

import sand3d as s3d


def forked_guide_alone():
    b0 = forked_guide_body()
    return s3d.assembly("forked_guide_alone", b0)


def forked_guide_body():
    return s3d.group(
        "forked_guide_body",
        s3d.transform(forked_guide("forked_guide"), x=0, y=0, z=38.1, rx=0, ry=0, rz=0),
    )


def forked_guide(name, w=101.6, length=304.8, h=76.2, rail=25.4, socket_depth=35.31):
    back_length = 2 * rail
    body = s3d.extrude(name, s3d.rect(w, length), h, both=True)
    body = fork_slots(body, w, length, h, rail, back_length)
    body = rear_socket(body, w, length, h, rail / 2, socket_depth)
    return body


def fork_slots(body, w, length, h, rail, back_length):
    run = length - back_length
    upright = s3d.extrude("vertical_slot", s3d.rect(w - 2 * rail, run), h, both=True)
    upright = s3d.at(upright, y=back_length / 2)
    horizontal = s3d.extrude("horizontal_slot", s3d.rect(w, run), h - 2 * rail, both=True)
    horizontal = s3d.at(horizontal, y=back_length / 2)
    return s3d.cut(body, upright, horizontal)


def rear_socket(body, w, length, h, wall, depth):
    tool = s3d.extrude("rear_socket", s3d.rect(w - 2 * wall, depth), h - 2 * wall, both=True)
    tool = s3d.at(tool, y=-(length - depth) / 2)
    return s3d.cut(body, tool)
