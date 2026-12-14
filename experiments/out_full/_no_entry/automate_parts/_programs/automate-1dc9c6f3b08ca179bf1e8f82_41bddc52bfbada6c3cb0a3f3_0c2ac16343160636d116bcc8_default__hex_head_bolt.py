import math

import sand3d as s3d


def hex_head_bolt_alone():
    b0 = hex_head_bolt_body()
    return s3d.assembly("hex_head_bolt_alone", b0)


def hex_head_bolt_body():
    return s3d.group(
        "hex_head_bolt_body",
        s3d.transform(hex_head_bolt("hex_head_bolt"), x=0, y=0, z=37.5, rx=0, ry=0, rz=0),
    )


def hex_head_bolt(
    name,
    head_w=78.87,
    head_h=75,
    length=100,
    head_t=25,
    shaft_d=37,
    shaft_l=25,
    thread_d=36.5,
    neck_l=4.2,
    head_y=38.41,
    pitch=3,
):
    slope = 2 * head_h / head_w - math.sqrt(3)
    angle = math.degrees(math.atan(slope))
    diameter = head_w * math.sqrt(1 + slope * slope)
    head = s3d.extrude(name, s3d.polygon(6, diameter), head_t, both=True)
    head = s3d.at(head, rz=-angle)
    head = s3d.transform(head, rx=90, y=head_y)
    base = head_y - head_t / 2
    shoulder = s3d.at(s3d.cylinder("shoulder", shaft_d, shaft_l), rx=90, y=base)
    neck = s3d.at(s3d.cylinder("neck", thread_d, neck_l), rx=90, y=base - shaft_l)
    threaded = threaded_shank(
        thread_d, length - head_t - shaft_l - neck_l, pitch, base - shaft_l - neck_l
    )
    return s3d.join(head, shoulder, neck, threaded)


def threaded_shank(diameter, length, pitch, end_y):
    shank = s3d.thread("threaded", diameter, length, pitch)
    return s3d.at(shank, rx=90, y=end_y)
