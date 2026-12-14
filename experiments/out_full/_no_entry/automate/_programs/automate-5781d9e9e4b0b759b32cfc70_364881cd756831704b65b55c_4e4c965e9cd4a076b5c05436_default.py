import math
import sand3d as s3d


def mousetrap():
    base = base_body()
    striker = spinning_striker(base, "striker", x=17.5, y=-8.02, z=9, rx=90, ry=-60.42, rz=-90)
    return s3d.assembly("mousetrap", base, striker)


def spinning_striker(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    striker = s3d.at(striker_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", striker, frame, kind="continuous")
    return striker


def base_body():
    torsion_spring_piece = s3d.transform(
        torsion_spring("base_torsion_spring_piece"), x=0.27, y=-19.18, z=21.27, rx=0, ry=0, rz=0
    )
    wooden_base_piece = s3d.transform(wooden_base("base_wooden_base_piece"), x=0, y=-0.02, z=3, rx=0, ry=0, rz=0)
    return s3d.group("base", torsion_spring_piece, wooden_base_piece)


def striker_body(name):
    striker_piece = s3d.transform(striking_bar(f"{name}_piece"), x=20, y=0, z=17.5, rx=0, ry=90, rz=90)
    return s3d.group(name, striker_piece)


def striking_bar(name, w=37, d=42, t=2):
    side_y = s3d.at(
        s3d.extrude("side_y", s3d.circle(t), d - t, both=True),
        rx=90,
        x=(w - t) / 2,
    )
    other_y = s3d.transform(s3d.copy(side_y), mirror="x")
    side_x = s3d.at(
        s3d.extrude("side_x", s3d.circle(t), w - t, both=True),
        ry=90,
        y=(d - t) / 2,
    )
    other_x = s3d.transform(s3d.copy(side_x), mirror="y")
    return s3d.join(side_y, other_y, side_x, other_x)


def torsion_spring(
    name,
    width=32.17,
    depth=27.54,
    height=29.8,
    wire_d=1.25,
    coil_d=4,
    turns=18,
    leg_length=25,
    leg_slope=0.11,
):
    radius = coil_d / 2
    coil_y = depth / 2 - radius - wire_d / 2
    coil_z = -height / 2 + radius + wire_d / 2
    phase = 120
    start_x = -width / 2 + wire_d / 2 + leg_length * leg_slope
    length = -2 * start_x
    pitch = length / (turns + phase / 360)
    coil = s3d.wire(name, s3d.helix(coil_d, pitch, length), wire_d)
    coil = s3d.at(coil, ry=90, x=start_x, y=coil_y, z=coil_z)
    start = (start_x, coil_y, coil_z - radius)
    low = (
        start_x - leg_length * leg_slope,
        coil_y - leg_length * math.sqrt(1 - leg_slope**2),
        coil_z - radius,
    )
    end = (
        start_x + length,
        coil_y + radius * math.sin(math.radians(phase)),
        coil_z - radius * math.cos(math.radians(phase)),
    )
    high_z = height / 2 - wire_d / 4
    high = (width / 2 - wire_d / 2, end[1] - (high_z - end[2]) / math.sqrt(3), high_z)
    return s3d.join(coil, spring_leg("low_leg", low, start, wire_d), spring_leg("high_leg", end, high, wire_d))


def spring_leg(name, start, end, diameter):
    return s3d.wire(name, [start, end], diameter)


def wooden_base(name):
    return s3d.extrude(name, s3d.rect(45.0, 100.0), 6.0, both=True)
