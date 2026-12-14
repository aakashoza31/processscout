import math

import sand3d as s3d


def mounting_bracket_alone():
    b0 = mounting_bracket_body()
    return s3d.assembly("mounting_bracket_alone", b0)


def mounting_bracket_body():
    return s3d.group(
        "mounting_bracket_body",
        s3d.transform(mounting_bracket("mounting_bracket"), x=0, y=0, z=3.17, rx=0, ry=0, rz=0),
    )


def mounting_bracket(
    name,
    length=11.43,
    width=6.35,
    height=6.35,
    flange_t=1.14,
    sleeve_d=3.63,
    bore_d=2.18,
    rail_t=1.02,
    lip=0.127,
    pin_d=0.97,
):
    rear = -1.78
    front = rear + flange_t
    end = length / 2
    inner_end = 5.37
    bore_depth = 3.43
    part = s3d.at(s3d.extrude(name, s3d.rect(width, height), flange_t), x=rear, ry=90)
    part = add_rails(part, rear, length, width, height, rail_t, lip)
    pin = axial_cylinder("rear contact", pin_d, length / 2 + rear, -length / 2)
    sleeve = axial_cylinder("outer sleeve", sleeve_d, end - front - lip * 2, front)
    tip = s3d.at(s3d.cone("nose", sleeve_d, lip * 2, d2=sleeve_d - lip * 2), x=end - lip * 2, ry=90)
    sleeve = s3d.join(sleeve, tip)
    sleeve = s3d.hole(sleeve, 3.05, depth=3.1, on=s3d.Frame((end, 0, 0), normal=(1, 0, 0)))
    inner = axial_cylinder("inner sleeve", 3, inner_end - front, front)
    bevel = s3d.at(s3d.cone("inner bevel", 3, lip, d2=3 - lip * 2), x=inner_end, ry=90)
    sleeve = s3d.join(sleeve, inner, bevel)
    sleeve = s3d.hole(
        sleeve, bore_d, depth=bore_depth, on=s3d.Frame((inner_end + lip, 0, 0), normal=(1, 0, 0))
    )
    contact_d = 0.51
    contact_start = 2.285
    contact_length = 2.03
    floor = inner_end + lip - bore_depth
    shoulder = axial_cylinder("contact shoulder", pin_d, contact_start - floor + lip, floor - lip)
    contact = axial_cylinder("contact", contact_d, contact_length, contact_start)
    contact_tip = s3d.at(
        s3d.cone("contact tip", contact_d, contact_d, d2=contact_d / 2),
        x=contact_start + contact_length,
        ry=90,
    )
    return s3d.join(part, pin, sleeve, shoulder, contact, contact_tip)


def axial_cylinder(name, diameter, length, start):
    return s3d.at(s3d.cylinder(name, diameter, length), x=start, ry=90)


def add_rails(part, rear, length, width, height, thickness, lip):
    rail_length = length / 2 + rear
    frames = s3d.grid(
        2,
        2,
        width - 2 * lip - thickness,
        height - 2 * lip - thickness,
        on=s3d.Frame((rear, 0, 0), normal=(-1, 0, 0)),
    )
    rails = s3d.at(s3d.box("rails", thickness, thickness, rail_length), on=frames)
    return s3d.join(part, rails)
