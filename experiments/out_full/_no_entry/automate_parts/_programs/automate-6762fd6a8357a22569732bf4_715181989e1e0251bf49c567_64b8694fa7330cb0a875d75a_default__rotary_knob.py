import math

import sand3d as s3d


def rotary_knob_alone():
    b0 = rotary_knob_body()
    return s3d.assembly("rotary_knob_alone", b0)


def rotary_knob_body():
    return s3d.group(
        "rotary_knob_body",
        s3d.transform(rotary_knob("rotary_knob"), x=0, y=0, z=22.05, rx=0, ry=0, rz=0),
    )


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
