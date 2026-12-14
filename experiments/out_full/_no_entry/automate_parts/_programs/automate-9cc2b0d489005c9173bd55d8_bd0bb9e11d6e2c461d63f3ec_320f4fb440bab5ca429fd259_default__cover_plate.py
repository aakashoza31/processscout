import math

import sand3d as s3d


def cover_plate_alone():
    b0 = cover_plate_body()
    return s3d.assembly("cover_plate_alone", b0)


def cover_plate_body():
    return s3d.group(
        "cover_plate_body",
        s3d.transform(cover_plate("cover_plate"), x=0, y=0, z=4.5, rx=0, ry=0, rz=0),
    )


def cover_plate(
    name,
    width=85,
    depth=45,
    thick=9,
    hinge_length=65,
    bore=3.3,
    wing_start=-12,
    front=17.5,
    tab_width=15,
    slot_pitch=61,
    kerf=0.76,
    groove_radius=3,
    slot_length=17,
):
    radius = thick / 2
    hinge_y = -depth / 2 + radius
    outline = s3d.poly(
        [
            (hinge_y, -radius),
            (front, -radius),
            (front, radius),
            (hinge_y, radius),
            s3d.arc(center=(hinge_y, 0), r=radius, start=90, end=270),
        ]
    )
    plate = s3d.extrude(name, outline, hinge_length, both=True)
    plate = s3d.at(plate, rx=90, rz=90)
    wing = s3d.extrude(
        "wing", s3d.rect((width - hinge_length) / 2, front - wing_start), thick, both=True
    )
    wing = s3d.at(wing, x=(width + hinge_length) / 4, y=(front + wing_start) / 2)
    s3d.join(plate, wing, s3d.transform(s3d.copy(wing), mirror="x"))
    add_bore(plate, bore, hinge_length, hinge_y)
    tab = s3d.extrude("tab", s3d.rect(tab_width, depth / 2 - front, r=1), groove_radius)
    s3d.join(plate, s3d.at(tab, y=(front + depth / 2) / 2, z=-radius))
    saw_slots(plate, slot_pitch, kerf, groove_radius, slot_length, front, thick)
    engrave(plate, "60 mm", 12, 0, 6, radius)
    engrave(plate, "BEAD CUTTING GUIDE", 4, 0, -8, radius)
    return plate


def add_bore(plate, diameter, length, y):
    s3d.hole(plate, diameter, on=s3d.Frame((-length / 2, y, 0), normal=(-1, 0, 0)), depth=length)


def saw_slots(plate, pitch, kerf, radius, length, front, thick):
    half = kerf / 2
    top = thick / 2
    shoulder = top - radius
    profile = s3d.poly(
        [
            (-half - radius, top),
            s3d.arc(center=(-half - radius, shoulder), r=radius, start=90, end=0),
            (-half, -top),
            (half, -top),
            (half, shoulder),
            s3d.arc(center=(half + radius, shoulder), r=radius, start=180, end=90),
        ]
    )
    tool = s3d.extrude("saw_slot", profile, length)
    tool = s3d.at(tool, rx=90, y=front)
    s3d.cut(plate, s3d.at(tool, on=s3d.grid(2, 1, pitch)))


def engrave(plate, words, size, x, y, top):
    tool = s3d.extrude("engraving", s3d.text(words, size), 1)
    s3d.cut(plate, s3d.at(tool, x=x, y=y, z=top - 1))
