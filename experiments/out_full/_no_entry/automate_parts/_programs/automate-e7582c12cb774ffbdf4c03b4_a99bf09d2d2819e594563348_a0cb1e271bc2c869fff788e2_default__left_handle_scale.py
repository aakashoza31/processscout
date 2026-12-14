import math

import sand3d as s3d


def left_handle_scale_alone():
    b0 = left_handle_scale_body()
    return s3d.assembly("left_handle_scale_alone", b0)


def left_handle_scale_body():
    return s3d.group(
        "left_handle_scale_body",
        s3d.transform(left_handle_scale("left_handle_scale"), x=0, y=0, z=20.85, rx=0, ry=0, rz=0),
    )


def left_handle_scale(
    name,
    w=104.7,
    d=7,
    h=40,
    corner=4,
    heel=15,
    sweep=75,
    hole_d=5,
    pitch=50,
    slot_d=3,
    scallop_d=35,
):
    x0 = -52
    z0 = -19.61
    profile = s3d.poly(
        [
            (x0, z0 + heel),
            (x0, 8.28),
            s3d.arc(center=(-48, 8.28), r=corner, start=180, end=135),
            (-42.72, 19.22),
            s3d.arc(center=(-39.89, 16.39), r=corner, start=135, end=90),
            (w + x0 - corner, z0 + h),
            s3d.arc(center=(w + x0 - corner, z0 + h - corner), r=corner, start=90, end=0),
            (w + x0, -11.5),
            s3d.tangent_arc((49, -16)),
            s3d.arc(center=(24.41, 55.39), r=sweep, start=-70.86, end=-90),
            (-37, z0),
            s3d.arc(center=(-37, -4.61), r=heel, start=-90, end=-180),
        ]
    )
    plate = s3d.extrude(name, profile, d, both=True)
    envelope = s3d.extrude("rounded_edges", s3d.rect(w + 2 * h, h), d, both=True)
    envelope = s3d.fillet(envelope, corner, edges="bottom")
    envelope = s3d.at(envelope, y=z0 + h / 2)
    plate = s3d.intersect(plate, envelope)
    ends = s3d.extrude("rounded_ends", s3d.rect(w, h * 2), d, both=True)
    ends = s3d.fillet(ends, corner, edges="bottom")
    ends = s3d.at(ends, x=x0 + w / 2)
    plate = s3d.intersect(plate, ends)
    plate = s3d.at(plate, rx=90, y=1.39)
    plate = fixing_holes(plate, hole_d, pitch, 0.39)
    s3d.hole(plate, scallop_d, on=(35, 21.14))
    tool = s3d.extrude("lanyard", s3d.slot(13 + slot_d, slot_d), d * 2, both=True)
    tool = s3d.transform(tool, rz=45)
    tool = s3d.transform(tool, rx=90, x=(-49.08 - 39.89) / 2, y=1.39, z=(8.28 + 17.48) / 2)
    return s3d.cut(plate, tool)


def fixing_holes(ob, diameter, pitch, height):
    frame = s3d.Frame(origin=(-2, 0, height), normal=(0, 1, 0), up=(0, 0, 1))
    return s3d.hole(ob, diameter, on=s3d.grid(2, 1, pitch, on=frame))
