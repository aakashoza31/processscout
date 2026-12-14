import math

import sand3d as s3d


def switch_block_alone():
    b0 = switch_block_body()
    return s3d.assembly("switch_block_alone", b0)


def switch_block_body():
    return s3d.group(
        "switch_block_body",
        s3d.transform(switch_block("switch_block"), x=0, y=0, z=8.4, rx=0, ry=0, rz=0),
    )


def switch_block(
    name,
    w=47.75,
    d=25.9,
    h=16.8,
    edge_r=2,
    neck=3.45,
    socket_length=2.9,
    small_d=5.7,
    small_bore=4.5,
    socket_y=6.4,
    large_y=-5.91,
    large_width=8.2,
    large_r=3,
    lip=0.5,
):
    length = w - neck
    body = s3d.extrude(name, s3d.rect(length, d), h, both=True)
    body = s3d.fillet(body, edge_r)
    body = s3d.at(body, x=-neck / 2)
    end = w / 2 - neck
    small = socket("small_socket", s3d.circle(small_d), small_bore, socket_length, lip)
    large = socket(
        "large_socket", s3d.rect(large_width, large_width, r=large_r), small_d, socket_length, lip
    )
    small = s3d.at(small, ry=90, x=end, y=socket_y)
    large = s3d.at(large, ry=90, x=end, y=large_y)
    return s3d.join(body, small, large)


def socket(name, outline, bore_d, length, lip):
    collar = s3d.extrude(name, outline, length)
    collar = s3d.hole(collar, bore_d)
    collar = s3d.fillet(collar, lip, edges="top")
    return collar
