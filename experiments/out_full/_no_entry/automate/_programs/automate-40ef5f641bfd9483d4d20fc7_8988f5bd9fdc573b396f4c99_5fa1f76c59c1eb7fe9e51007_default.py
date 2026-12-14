import sand3d as s3d
import math


def adjustable_linkage():
    fixed_link = fixed_link_body()
    sliding_pin = pin(fixed_link, "sliding_pin", x=57.14, y=-7.1, z=12.67, rx=90)
    moving_link = link(fixed_link, "moving_link", x=-57.16, y=-2.34, z=12.67, rx=-90, rz=-90)
    outer_link = sliding_spinning_link(moving_link, "outer_link", z=4.76, ry=-90, rz=180)
    return s3d.assembly("adjustable_linkage", fixed_link, sliding_pin, moving_link, outer_link)


def pin(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_pin = s3d.at(sliding_pin_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_pin, frame, kind="prismatic", range=(-1.4, 1.4))
    return sliding_pin


def link(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    frame_2 = frame.turn(ry=-90)
    moving_link = s3d.at(moving_link_body(f"{name}"), on=frame_2)
    s3d.joint(f"{name}_slide", moving_link, frame, kind="prismatic", range=(-15.7, 15.7))
    s3d.joint(f"{name}_spin", moving_link, frame_2, kind="continuous")
    return moving_link


def sliding_spinning_link(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    frame_2 = frame.turn(ry=-90)
    outer_link = s3d.at(outer_link_body(f"{name}"), on=frame_2)
    s3d.joint(f"{name}_slide", outer_link, frame, kind="prismatic", range=(-15.7, 15.7))
    s3d.joint(f"{name}_spin", outer_link, frame_2, kind="continuous")
    return outer_link


def fixed_link_body():
    slotted_link_1 = slotted_link("slotted_link_1")
    slotted_link_1 = s3d.transform(slotted_link_1, x=-0.01, y=-4.72, z=11.08)
    guide_pin_1 = guide_pin("guide_pin_1")
    guide_pin_1 = s3d.transform(guide_pin_1, x=-57.16, y=0.05, z=12.67)
    return s3d.group("fixed_link", slotted_link_1, guide_pin_1)


def sliding_pin_body(name):
    sliding_pin_piece = guide_pin(f"{name}_piece")
    sliding_pin_piece = s3d.transform(sliding_pin_piece, z=-7.14, rx=90)
    return s3d.group(name, sliding_pin_piece)


def moving_link_body(name):
    moving_link_piece = pivot_link(f"{name}_piece")
    moving_link_piece = s3d.transform(moving_link_piece, x=57.15, y=-1.59, z=2.38, rx=-90)
    return s3d.group(name, moving_link_piece)


def outer_link_body(name):
    outer_link_piece = slotted_link(f"{name}_piece")
    outer_link_piece = s3d.transform(outer_link_piece, x=57.15, y=-1.59, z=-2.38, rx=-90)
    return s3d.group(name, outer_link_piece)


def slotted_link(name, length=156.55, thickness=4.76, height=22.23):
    half = length / 2
    lower = -height / 2
    shoulder = 1.59
    crown = height / 2
    lobe = 57.15
    profile = s3d.poly(
        [
            (-half, lower),
            (half, lower),
            (half, -6.35),
            (65, 0),
            (61, 6),
            (lobe, crown),
            (53, 6.5),
            (49, shoulder),
            (-49, shoulder),
            (-53, 6.5),
            (-lobe, crown),
            (-61, 6),
            (-65, 0),
            (-half, -6.35),
        ]
    )
    link = s3d.at(s3d.extrude(name, profile, thickness, both=True), rx=90)
    frames = [s3d.bbox(link, "-Y").move(x=-lobe, z=shoulder), s3d.bbox(link, "-Y").move(x=lobe, z=shoulder)]
    s3d.hole(link, 6.35, on=frames)
    return link


def pivot_link(name, length=156.55, thickness=4.76, height=22.23):
    half = length / 2
    top = height / 2
    profile = s3d.poly(
        [
            (-half, -top),
            (half, -top),
            (half, -4),
            (half - 5, 0),
            (half - 10, 5),
            (half - 15, top),
            (half - 21, 7),
            (half - 25, 3),
            (44, 3),
            (39, 5),
            (34, 9),
            (29, top),
            (23, 8),
            (18, 3),
            (-43, 3),
            (-49, 6),
            (-53, top),
            (-60, 8),
            (-66, 0),
            (-half, -4),
        ]
    )
    link = s3d.at(s3d.extrude(name, profile, thickness, both=True), rx=90)
    s3d.hole(link, 6.35, on=[s3d.local(link, x=-57.15, z=1.59), s3d.local(link, x=57.15, z=1.59)])
    return link


def guide_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(6.35), 14.29, both=True), rx=90)
