import math
import sand3d as s3d


def rotary_knob_assembly():
    ring_support = ring_support_body()
    knob_carriage = knob(ring_support, "knob_carriage", x=0.67, y=0.03, z=25.83, ry=-90)
    return s3d.assembly("rotary_knob_assembly", ring_support, knob_carriage)


def knob(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    knob_carriage = s3d.at(knob_carriage_body(f"{name}"), on=frame)
    frame_2 = frame
    s3d.joint(f"{name}_slide", knob_carriage, frame, kind="prismatic", range=(-1.2, 1.2))
    s3d.joint(f"{name}_spin", knob_carriage, frame_2, kind="continuous")
    return knob_carriage


def ring_support_body():
    retaining_ring_piece = retaining_ring("retaining_ring_piece")
    retaining_ring_piece = s3d.transform(retaining_ring_piece, x=0.67, y=0.03, z=25.83, rx=0, ry=0, rz=0)
    return s3d.group("ring_support", retaining_ring_piece)


def knob_carriage_body(name):
    rotary_knob_piece = rotary_knob(f"{name}_piece")
    rotary_knob_piece = s3d.transform(rotary_knob_piece, x=0, y=0, z=0.64, rx=0, ry=90, rz=0)
    return s3d.group(name, rotary_knob_piece)


def retaining_ring(name):
    ob = s3d.extrude(name, s3d.circle(51.6), 6.23, both=True)
    s3d.hole(ob, 44.6)
    return s3d.at(ob, ry=90)


def rotary_knob(
    name,
    width=12.23,
    diameter=44.1,
    bore=10,
    hub=14,
    rim_thickness=0.75,
    rim_start=-3.115,
    rim_end=4.615,
    inner_back=1.39,
    hub_end=3.445,
    recess=3.865,
    shoulder=18.4,
    crown_radius=22.14,
    inner_radius=19.86,
    crown_ring=15.44,
):
    half = width / 2
    r = diameter / 2
    center = half - crown_radius
    base = crown_ring / 2
    outer_end = center + math.sqrt(crown_radius**2 - (shoulder - base) ** 2)
    inner_end = center + math.sqrt(inner_radius**2 - (bore - base) ** 2)
    profile = s3d.poly(
        [
            (bore / 2, -half),
            (hub / 2, -half),
            (hub / 2, hub_end),
            (bore, hub_end),
            (bore, inner_end),
            s3d.arc(
                center=(base, center),
                r=inner_radius,
                start=math.degrees(math.acos((bore - base) / inner_radius)),
                end=math.degrees(math.acos((shoulder - base) / inner_radius)),
            ),
            (shoulder, inner_back),
            (r - rim_thickness, inner_back),
            (r - rim_thickness, rim_start),
            (r, rim_start),
            (r, rim_end),
            (r - rim_thickness, rim_end),
            (r - rim_thickness, recess),
            (shoulder, recess),
            (shoulder, outer_end),
            s3d.arc(
                center=(base, center),
                r=crown_radius,
                start=math.degrees(math.acos((shoulder - base) / crown_radius)),
                end=90,
            ),
            (bore / 2, half),
        ]
    )
    return s3d.at(s3d.revolve(name, profile), ry=90)
