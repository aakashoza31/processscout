import math
import sand3d as s3d


def spring_loaded_bowl():
    bowl = bowl_body()
    southwest_knob_carriage = knob_carriage(bowl, "southwest_knob_carriage", x=-150.01, y=-0.01, z=287.45)
    northeast_knob_carriage = knob_carriage(bowl, "northeast_knob_carriage", x=149.99, y=0.01, z=287.45)
    northwest_knob_carriage = knob_carriage(bowl, "northwest_knob_carriage", x=-0.02, y=150, z=287.45)
    southeast_knob_carriage = knob_carriage(bowl, "southeast_knob_carriage", y=-150, z=287.45)
    return s3d.assembly(
        "spring_loaded_bowl",
        bowl,
        southwest_knob_carriage,
        northeast_knob_carriage,
        northwest_knob_carriage,
        southeast_knob_carriage,
    )


def knob_carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    carriage = s3d.at(knob_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", carriage, frame, kind="prismatic", range=(-287.3, 505.3))
    s3d.joint(f"{name}_spin", carriage, frame, kind="continuous")
    return carriage


def bowl_body():
    spring_guide_1 = s3d.transform(spring_guide("spring_guide_1"), x=-0.02, y=150, z=273.95)
    washer_m10_1 = s3d.transform(washer_m10("washer_m10_1"), x=149.99, y=0.01, z=286.45)
    washer_m10_2 = s3d.transform(washer_m10("washer_m10_2"), x=-150.01, y=-0.01, z=286.45)
    compression_spring_1 = s3d.transform(compression_spring("compression_spring_1"), x=-0.02, y=150, z=227.45)
    spring_guide_2 = s3d.transform(spring_guide("spring_guide_2"), x=0, y=-150, z=273.95)
    spring_guide_3 = s3d.transform(spring_guide("spring_guide_3"), x=149.99, y=0.01, z=273.95)
    compression_spring_2 = s3d.transform(compression_spring("compression_spring_2"), x=0, y=-150, z=227.45)
    compression_spring_3 = s3d.transform(compression_spring("compression_spring_3"), x=-150.01, y=-0.01, z=227.45)
    bowl_piece = s3d.transform(mixing_bowl("mixing_bowl"), x=-0.01, y=0, z=404.45)
    compression_spring_4 = s3d.transform(compression_spring("compression_spring_4"), x=149.99, y=0.01, z=227.45)
    washer_m10_3 = s3d.transform(washer_m10("washer_m10_3"), x=-0.02, y=150, z=286.45)
    washer_m10_4 = s3d.transform(washer_m10("washer_m10_4"), y=-150, z=286.45)
    spring_guide_4 = s3d.transform(spring_guide("spring_guide_4"), x=-150.01, y=-0.01, z=273.95)
    return s3d.group(
        "bowl_body",
        spring_guide_1,
        washer_m10_1,
        washer_m10_2,
        compression_spring_1,
        spring_guide_2,
        spring_guide_3,
        compression_spring_2,
        compression_spring_3,
        bowl_piece,
        compression_spring_4,
        washer_m10_3,
        washer_m10_4,
        spring_guide_4,
    )


def knob_carriage_body(name):
    piece = s3d.transform(adjustment_knob(f"{name}_piece"), z=8)
    return s3d.group(name, piece)


def spring_guide(name, body_d=22, body_l=23, collar_d=29.96, collar_l=10, stem_d=10, stem_l=18):
    body = s3d.at(s3d.extrude("body", s3d.circle(body_d), body_l, both=True), z=-13)
    collar = s3d.at(s3d.extrude("collar", s3d.circle(collar_d), collar_l, both=True), z=3.5)
    stem = s3d.at(s3d.extrude("stem", s3d.circle(stem_d), stem_l, both=True), z=17.5)
    taper = s3d.at(s3d.cone("taper", 18, 2, d2=body_d), z=-26.5)
    return s3d.join(body, collar, stem, taper)


def washer_m10(name):
    ob = s3d.extrude(name, s3d.circle(22.0), 2.0, both=True)
    s3d.hole(ob, 10.5)
    return s3d.at(ob)


def adjustment_knob(name, flats=17, height=16, crown_d=16, bore_d=10, bore_depth=13, bevel=0.75):
    radius = flats / math.sqrt(3)
    base_h = height / 2
    base = s3d.at(s3d.extrude(name, s3d.polygon(6, radius * 2), base_h), z=-base_h)
    base = bevel_hex(base, flats / 2, radius, base_h, bevel)
    crown = s3d.at(s3d.sphere(name + "_crown", crown_d), z=-crown_d / 2)
    part = s3d.join(base, crown)
    return underside_bore(part, bore_d, bore_depth, base_h)


def bevel_hex(part, flat_radius, corner_radius, height, bevel):
    envelope = s3d.revolve(
        "end_bevels",
        s3d.poly(
            [
                (0, -height),
                (flat_radius, -height),
                (corner_radius, -height + bevel),
                (corner_radius, -bevel),
                (flat_radius, 0),
                (0, 0),
            ]
        ),
    )
    return s3d.intersect(part, envelope)


def underside_bore(part, diameter, depth, base_h):
    return s3d.hole(part, diameter, depth=depth, on=s3d.Frame((0, 0, -base_h), normal=(0, 0, -1)))


def compression_spring(name, diameter=25.98, wire_d=3.5, rise=90, turns=8):
    spring = s3d.wire(name, s3d.helix(diameter, rise / turns, rise), wire_d)
    spring = s3d.transform(spring, z=-rise / 2 - wire_d / 4)
    seat = upper_seat(diameter, wire_d, rise / 2 - wire_d / 4)
    spring = s3d.join(spring, seat)
    return s3d.split(spring, s3d.Frame((0, 0, rise / 2 - wire_d / 4)), keep="below")


def upper_seat(diameter, wire_d, z):
    seat = s3d.wire("seat", s3d.arc(r=diameter / 2, start=0, end=180), wire_d)
    return s3d.at(seat, z=z)


def mixing_bowl(
    name,
    diameter=400,
    height=200,
    wall=3,
    boss_d=36,
    boss_h=44.99,
    bore_d=30,
    pitch_radius=150,
    rim_z=3,
    chimney_radius=568.91,
    chimney_ring=1173.83,
):
    r = diameter / 2
    bottom = rim_z - height
    outer = s3d.spline(
        [
            (r, rim_z),
            (r - wall * 2, rim_z - height * 0.25),
            (r * 0.85, rim_z - height * 0.60),
            (r * 0.675, rim_z - height * 0.84),
            (r / 2, bottom),
        ]
    )
    inner = s3d.spline(
        [
            (r / 2, bottom + wall),
            (r * 0.675 - wall, rim_z - height * 0.84 + wall),
            (r * 0.85 - wall, rim_z - height * 0.60 + wall),
            (r - wall * 3, rim_z - height * 0.25),
            (r - wall, rim_z),
        ]
    )
    ring_r = chimney_ring / 2
    top_r = ring_r - chimney_radius
    low_r = ring_r - math.sqrt(chimney_radius**2 - height**2)
    chimney_outer = s3d.arc(
        center=(ring_r, rim_z),
        r=chimney_radius,
        start=180,
        end=180 + math.degrees(math.asin((height - wall) / chimney_radius)),
    )
    chimney_inner = s3d.arc(
        center=(ring_r, rim_z),
        r=chimney_radius + wall,
        start=180 + math.degrees(math.asin(height / (chimney_radius + wall))),
        end=180,
    )
    profile = s3d.poly(
        [
            (r, rim_z),
            outer,
            (low_r, bottom),
            chimney_inner,
            (top_r, rim_z),
            chimney_outer,
            (r / 2, bottom + wall),
            inner,
        ]
    )
    bowl = s3d.revolve(name, profile)
    return add_mounts(bowl, boss_d, boss_h, bore_d, pitch_radius, rim_z - height * 0.61)


def add_mounts(bowl, diameter, height, bore, pitch, top):
    bosses = s3d.at(s3d.cylinder("mount", diameter, height), on=s3d.ring(4, pitch), z=top - height)
    bowl = s3d.join(bowl, bosses)
    return s3d.hole(bowl, bore, on=s3d.ring(4, pitch, on=s3d.Frame((0, 0, top))), depth=height + diameter)
