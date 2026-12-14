import math

import sand3d as s3d


def threaded_container_alone():
    b0 = threaded_container_body()
    return s3d.assembly("threaded_container_alone", b0)


def threaded_container_body():
    return s3d.group(
        "threaded_container_body",
        s3d.transform(threaded_container("threaded_container"), x=0, y=0, z=10.3, rx=0, ry=0, rz=0),
    )


def threaded_container(
    name,
    outer_d=27.9,
    height=20,
    bore_d=22.9,
    bore_depth=9.8,
    throat_d=15.5,
    floor_h=6.5,
    lip_d=23.3,
    lip_depth=2.7,
    relief_d=24.7,
    relief_h=1,
    slot_w=3.2,
    slot_h=4,
    slot_r=10.84,
    z_shift=-0.28,
):
    body = s3d.at(s3d.extrude(name, s3d.circle(outer_d), height, both=True), z=z_shift)
    top = z_shift + height / 2
    stepped_bore(
        body, throat_d, bore_d, height - floor_h, lip_d, lip_depth, relief_d, relief_h, top
    )
    bottom_slots(body, slot_w, slot_h, slot_r, outer_d, z_shift - height / 2)
    return body


def stepped_bore(body, throat_d, bore_d, depth, lip_d, lip_depth, relief_d, relief_h, top):
    s3d.hole(body, throat_d)
    s3d.hole(body, bore_d, depth=depth, on=s3d.Frame((0, 0, top)))
    s3d.hole(body, lip_d, depth=lip_depth, on=s3d.Frame((0, 0, top)))
    s3d.hole(body, relief_d, depth=relief_h, on=s3d.Frame((0, 0, top - lip_depth)))


def bottom_slots(body, width, height, radius, outer_d, bottom):
    tool = s3d.box("bottom_slot", outer_d / 2 - radius + width, width, height)
    s3d.cut(body, s3d.at(tool, on=s3d.ring(4, radius).move(z=bottom)))
