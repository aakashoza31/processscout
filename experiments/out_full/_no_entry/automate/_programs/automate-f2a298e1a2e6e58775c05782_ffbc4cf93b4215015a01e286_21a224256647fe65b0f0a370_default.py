import sand3d as s3d


def gear_mechanism():
    fixed_pin = fixed_pin_body()
    gear_carriage = carriage(fixed_pin, "gear_carriage", x=-15.87, y=-1.14, z=9.98, rx=90)
    sliding_pin = pin(gear_carriage, "sliding_pin", x=31.65, y=33.34, rx=180)
    return s3d.assembly("gear_mechanism", fixed_pin, gear_carriage, sliding_pin)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    gear_carriage = s3d.at(gear_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", gear_carriage, frame, kind="prismatic", range=(-0.4, 0.4))
    return gear_carriage


def pin(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_pin = s3d.at(sliding_pin_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_pin, frame, kind="prismatic", range=(-0.6, 0))
    return sliding_pin


def fixed_pin_body():
    dowel_pin_1 = dowel_pin("dowel_pin_1")
    dowel_pin_1 = s3d.transform(dowel_pin_1, x=-15.87, y=0.31, z=9.98)
    return s3d.group("fixed_pin", dowel_pin_1)


def gear_carriage_body(name):
    gear_carriage_piece = spur_gear(f"{name}_piece")
    gear_carriage_piece = s3d.transform(gear_carriage_piece, x=15.92, y=23, z=-1.15, rx=-90)
    return s3d.group(name, gear_carriage_piece)


def sliding_pin_body(name):
    sliding_pin_piece = dowel_pin(f"{name}_piece")
    sliding_pin_piece = s3d.transform(sliding_pin_piece, z=1.45, rx=90)
    return s3d.group(name, sliding_pin_piece)


def dowel_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(6.0), 2.9, both=True), rx=90)


def spur_gear(
    name,
    diameter=53,
    width=3.5,
    bore=37.1,
    centre_z=-6.47,
    flame_height=32.97,
    pitch=6.5,
    skull_d=19,
    bridge=5.66,
    hole_d=6,
):
    outline = flame_outline(diameter / 2, centre_z, pitch, flame_height)
    half = s3d.extrude(name, outline, width, both=True)
    wheel = s3d.join(half, s3d.transform(s3d.copy(half), mirror="x"))
    wheel = s3d.hole(wheel, bore, on=(0, centre_z))
    hub = s3d.at(s3d.extrude("skull", s3d.circle(skull_d), width, both=True), y=centre_z + bridge * 0.75)
    jaw = s3d.at(
        s3d.extrude("jaw", s3d.rect(skull_d, skull_d / 2, r=skull_d / 4), width, both=True), y=centre_z - bridge / 2
    )
    bar = s3d.at(s3d.extrude("bridge", s3d.rect(bore, bridge), width, both=True), y=centre_z)
    wheel = s3d.join(wheel, hub, jaw, bar)
    wheel = skull_teeth(wheel, width, centre_z, skull_d, bore)
    wheel = skull_eyes(wheel, width, centre_z, skull_d)
    wheel = s3d.at(wheel, rx=90)
    return mounting_holes(wheel, hole_d, width)


def flame_outline(r, z, p, h):
    return s3d.poly(
        [
            (0, z - r),
            s3d.arc(center=(0, z), r=r, start=270, end=360),
            s3d.spline(
                [(r, z), (r + p / 8, 0), (r + p / 8, p), (r - p / 4, 2 * p), (r - p / 3, 2.5 * p), (3.75 * p, 2.8 * p)]
            ),
            s3d.spline(
                [
                    (3.75 * p, 2.8 * p),
                    (3.5 * p, 2.5 * p),
                    (3.25 * p, 2 * p),
                    (3.25 * p, 1.5 * p),
                    (3.1 * p, 1.4 * p),
                    (3 * p, 1.5 * p),
                    (3 * p, 2 * p),
                    (3.25 * p, 2.75 * p),
                    (3.15 * p, 3.5 * p),
                ]
            ),
            s3d.spline(
                [
                    (3.15 * p, 3.5 * p),
                    (3 * p, 3 * p),
                    (2.85 * p, 2.4 * p),
                    (2.65 * p, 2.4 * p),
                    (2.7 * p, 3.2 * p),
                    (2.45 * p, 4.3 * p),
                ]
            ),
            s3d.spline(
                [
                    (2.45 * p, 4.3 * p),
                    (2.2 * p, 4 * p),
                    (2 * p, 3.5 * p),
                    (2 * p, 3 * p),
                    (2.1 * p, 2.6 * p),
                    (1.9 * p, 2.5 * p),
                    (1.75 * p, 2.6 * p),
                    (1.8 * p, 3.2 * p),
                    (1.8 * p, 3.8 * p),
                    (1.3 * p, 4.6 * p),
                ]
            ),
            s3d.spline(
                [
                    (1.3 * p, 4.6 * p),
                    (1.1 * p, 4.4 * p),
                    (1.15 * p, 3.8 * p),
                    (p, 3.8 * p),
                    (0.95 * p, 4.5 * p),
                    (0.75 * p, h),
                ]
            ),
            s3d.spline(
                [(0.75 * p, h), (0.5 * p, 4.7 * p), (0.4 * p, 4 * p), (0.5 * p, 3.2 * p), (0.35 * p, 3 * p), (0, 3 * p)]
            ),
            (0, z - r),
        ]
    )


def skull_teeth(ob, width, z, d, bore):
    tooth = s3d.extrude("teeth", s3d.rect(d / 8, d / 2, r=d / 16), width, both=True)
    teeth = s3d.at(tooth, on=s3d.grid(4, 1, d / 6), y=z - d / 2)
    gum = s3d.extrude("gum", s3d.rect(d / 8, d / 4, r=d / 16), width, both=True)
    gums = s3d.at(gum, on=s3d.grid(4, 1, d / 6), y=z - bore / 2)
    return s3d.join(ob, teeth, gums)


def skull_eyes(ob, width, z, d):
    return s3d.pocket(
        ob, s3d.ellipse(d / 3, d / 5), depth=width, on=s3d.grid(2, 1, d / 2, on=s3d.Frame((0, z - d / 8, width / 2)))
    )


def mounting_holes(ob, d, width):
    return s3d.hole(
        ob,
        d,
        on=[
            s3d.Frame((15.73, width / 2, 10.34), normal=(0, 1, 0)),
            s3d.Frame((-15.92, width / 2, -23), normal=(0, 1, 0)),
        ],
        depth=2.9,
    )
