import math
import sand3d as s3d


def folding_knife():
    blade_root = blade_root_body()
    left_handle_carrier = carrier(blade_root, "left_handle_carrier", x=-99.4, y=0.75, z=21.2, rx=-90)
    first_pivot_pin = sliding_spinning_pivot_pin(blade_root, "first_pivot_pin", x=-49.4, y=-0.75, z=21.2, rx=90)
    second_pivot_pin = sliding_spinning_pivot_pin(blade_root, "second_pivot_pin", x=-99.4, y=0.75, z=21.2, rx=-90)
    right_handle_carrier = spinning_carrier(first_pivot_pin, "right_handle_carrier", z=7)
    return s3d.assembly(
        "folding_knife", blade_root, left_handle_carrier, first_pivot_pin, second_pivot_pin, right_handle_carrier
    )


def carrier(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    left_handle_carrier = s3d.at(left_handle_carrier_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", left_handle_carrier, frame, kind="continuous")
    return left_handle_carrier


def sliding_spinning_pivot_pin(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    pivot_pin = s3d.at(pivot_pin_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", pivot_pin, frame, kind="prismatic", range=(-1.8, 1.8))
    s3d.joint(f"{name}_spin", pivot_pin, frame, kind="continuous")
    return pivot_pin


def spinning_carrier(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    right_handle_carrier = s3d.at(right_handle_carrier_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", right_handle_carrier, frame, kind="continuous")
    return right_handle_carrier


def blade_root_body():
    blade_piece = s3d.transform(blade("blade_root_piece"), x=0.6, y=0, z=21.2)
    return s3d.group("blade_root", blade_piece)


def left_handle_carrier_body(name):
    piece = s3d.transform(left_handle_scale(f"{name}_piece"), x=27, y=0.39, z=2.11, rx=90)
    return s3d.group(name, piece)


def pivot_pin_body(name):
    piece = s3d.transform(pivot_pin(f"{name}_piece"), x=0, y=0, z=-0.75, rx=90)
    return s3d.group(name, piece)


def right_handle_carrier_body(name):
    piece = s3d.transform(right_handle_scale(f"{name}_piece"), x=-23, y=-0.39, z=-4.89, rx=-90)
    return s3d.group(name, piece)


def blade(name, length=250, thickness=1.5, height=40):
    profile = s3d.poly(
        [
            (-length / 2, -height / 2),
            (-length / 2, height * 0.10),
            (-length / 2 + 8, height / 2),
            (length * 0.28, height / 2),
            (length / 2, height * 0.20),
            (length * 0.26, -height / 2),
            (length * 0.04, -height / 2),
            (length * 0.02, -height * 0.38),
            (length * 0.00, -height / 2),
            (-length * 0.36, -height / 2),
        ]
    )
    plate = s3d.at(s3d.extrude(name, profile, thickness, both=True), rx=90)
    s3d.hole(plate, 4.5, on=s3d.grid(2, 1, length * 0.20).move(y=0))
    return plate


def pivot_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(5.0), 15.5, both=True), rx=90)


def left_handle_scale(
    name, w=104.7, d=7, h=40, corner=4, heel=15, sweep=75, hole_d=5, pitch=50, slot_d=3, scallop_d=35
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


def right_handle_scale(name, w=104.7, t=7, h=40):
    plate = s3d.extrude(name, s3d.rect(w, h, r=16), t, both=True)
    plate = s3d.at(plate, rx=90, x=0.3679, y=-1.39, z=0.39)
    face = s3d.bbox(plate, "-Y")
    s3d.hole(plate, 5, on=face.move(x=23, y=0.39))
    s3d.hole(plate, 5, on=face.move(x=-27, y=0.39))
    s3d.pocket(plate, s3d.slot(13.1, 3), depth=t, on=face.move(x=-44.5, y=12.9).turn(rz=45))
    return plate
