import math

import sand3d as s3d


def headed_pivot_pin_alone():
    b0 = headed_pivot_pin_body()
    return s3d.assembly("headed_pivot_pin_alone", b0)


def headed_pivot_pin_body():
    return s3d.group(
        "headed_pivot_pin_body",
        s3d.transform(headed_pivot_pin("headed_pivot_pin"), x=0, y=0, z=21.57, rx=0, ry=0, rz=0),
    )


def headed_pivot_pin(name, shaft_d=10, shaft_l=40, head_d=35.06):
    shaft_z = -1.57
    head_z = 4.03
    sphere_r = head_d / 2
    shaft_top = shaft_z + shaft_l / 2
    head_top = head_z + sphere_r
    head_h = head_top - shaft_top
    shaft = s3d.at(s3d.extrude(name, s3d.circle(shaft_d), shaft_l, both=True), z=shaft_z)
    sphere = s3d.at(s3d.sphere(name, head_d), z=head_z - sphere_r)
    clip = s3d.at(
        s3d.extrude(name, s3d.rect(head_d * 2, head_d * 2), head_h, both=True),
        z=(head_top + shaft_top) / 2,
    )
    head = s3d.intersect(sphere, clip)
    return s3d.join(shaft, head)
