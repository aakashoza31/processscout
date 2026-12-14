import math

import sand3d as s3d


def torsion_spring_alone():
    b0 = torsion_spring_body()
    return s3d.assembly("torsion_spring_alone", b0)


def torsion_spring_body():
    return s3d.group(
        "torsion_spring_body",
        s3d.transform(torsion_spring("torsion_spring"), x=0, y=0, z=14.9, rx=0, ry=0, rz=0),
    )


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
    return s3d.join(
        coil, spring_leg("low_leg", low, start, wire_d), spring_leg("high_leg", end, high, wire_d)
    )


def spring_leg(name, start, end, diameter):
    return s3d.wire(name, [start, end], diameter)
