import math

import sand3d as s3d


def locking_pin_alone():
    b0 = locking_pin_body()
    return s3d.assembly("locking_pin_alone", b0)


def locking_pin_body():
    return s3d.group(
        "locking_pin_body",
        s3d.transform(locking_pin("locking_pin"), x=0, y=0, z=1.8, rx=0, ry=0, rz=0),
    )


def locking_pin(
    name,
    shaft_d=2.5,
    shaft_l=4,
    head_d=3.6,
    head_l=1,
    fillet_r=1.45,
    ring_d=0.71,
    recess_d=1.5,
    recess_depth=0.4,
):
    shaft = s3d.transform(
        s3d.extrude(name, s3d.circle(shaft_d), shaft_l, both=True), rx=90, y=head_l / 2
    )
    radial_center = ring_d / 2
    axial_center = math.sqrt(fillet_r**2 - (shaft_d / 2 - radial_center) ** 2)
    start_angle = math.degrees(math.atan2(-axial_center, shaft_d / 2 - radial_center))
    end_angle = math.degrees(math.asin((head_l - axial_center) / fillet_r))
    outline = s3d.poly(
        [
            (0, 0),
            (shaft_d / 2, 0),
            s3d.arc(
                center=(radial_center, axial_center), r=fillet_r, start=start_angle, end=end_angle
            ),
            (0, head_l),
        ]
    )
    head = s3d.revolve(name + "_head", outline)
    s3d.hole(head, recess_d, depth=recess_depth, on=head.face("+Z"))
    head = s3d.transform(head, rx=90, y=-(shaft_l - head_l) / 2)
    return s3d.join(shaft, head)
