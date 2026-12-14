import math
import sand3d as s3d


def folding_ring_stand():
    ring_support_carrier = ring_support_carrier_body()
    hinged_support = support(ring_support_carrier, "hinged_support", x=20.01, y=39.82, z=2.69, ry=90)
    return s3d.assembly("folding_ring_stand", ring_support_carrier, hinged_support)


def ring_support_carrier_body():
    piece = s3d.transform(ring_support("ring_support_carrier_piece"), x=0.01, y=39.7, z=66.98)
    return s3d.group("ring_support_carrier", piece)


def support(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    hinged_support = s3d.at(hinged_support_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", hinged_support, frame, kind="continuous")
    return hinged_support


def hinged_support_body(name):
    piece = s3d.transform(mounting_plate(f"{name}_piece"), x=-3.49, y=-39.85, z=-20, ry=-90, rz=-5)
    return s3d.group(name, piece)


def ring_support(name, width=40, thickness=2, height=133.58, outer_d=55, inner_d=45, corner=10, barrel_d=5, pin_d=2.5):
    bottom = -height / 2
    ring_z = height / 2 - outer_d / 2
    shoulder = ring_z - outer_d / 2 + thickness / 2
    arch_z = shoulder - 2 * corner
    plate = arched_sheet(name, width, bottom + barrel_d, shoulder, corner, thickness)
    plate = s3d.at(plate, rx=90, y=barrel_d / 2)
    opening = s3d.poly(
        [
            (-corner, bottom + barrel_d),
            (corner, bottom + barrel_d),
            (corner, arch_z),
            s3d.arc(center=(0, arch_z), r=corner, start=0, end=180),
        ]
    )
    plate = s3d.pocket(plate, opening, on=s3d.Frame((0, barrel_d / 2, 0), normal=(0, 1, 0), up=(0, 0, 1)))
    ring = s3d.extrude("head", s3d.circle(outer_d), thickness, both=True)
    ring = s3d.hole(ring, inner_d)
    ring = s3d.at(ring, rx=90, z=ring_z, y=barrel_d / 2 - thickness / 2)
    barrel = hinge_barrel(width, barrel_d, pin_d)
    barrel = s3d.at(barrel, ry=90, z=bottom + barrel_d / 2)
    return s3d.join(plate, ring, barrel)


def arched_sheet(name, width, bottom, top, radius, thickness):
    profile = s3d.poly(
        [
            (-width / 2, bottom),
            (width / 2, bottom),
            (width / 2, top - radius),
            s3d.arc(center=(width / 2 - radius, top - radius), r=radius, start=0, end=90),
            (-width / 2 + radius, top),
            s3d.arc(center=(-width / 2 + radius, top - radius), r=radius, start=90, end=180),
        ]
    )
    return s3d.extrude(name, profile, thickness)


def hinge_barrel(length, diameter, bore):
    barrel = s3d.extrude("hinge", s3d.circle(diameter), length, both=True)
    return s3d.hole(barrel, bore)


def mounting_plate(name, w=120.01, d=85.01, t=1.5, shaft_d=5, bore_d=3.5, shaft_l=10, pitch=50):
    plate = s3d.at(s3d.extrude(name, s3d.rect(w, d, r=5), t), z=-t)
    add_knuckles(plate, d, shaft_d, bore_d, shaft_l, pitch, t)
    return plate


def add_knuckles(plate, d, shaft_d, bore_d, shaft_l, pitch, t):
    for x in (-pitch / 2, pitch / 2):
        barrel = s3d.at(s3d.cylinder("barrel", shaft_d, shaft_l), x=x, y=d / 2 - 2.5, z=0, rx=90)
        bore = s3d.at(s3d.cylinder("bore", bore_d, shaft_l + 2), x=x, y=d / 2 - 2.5, z=0, rx=90)
        s3d.join(plate, s3d.cut(barrel, bore))
