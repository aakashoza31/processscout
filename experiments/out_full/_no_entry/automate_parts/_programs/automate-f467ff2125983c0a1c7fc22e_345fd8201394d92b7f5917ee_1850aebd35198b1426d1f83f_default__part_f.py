import math

import sand3d as s3d


def part_f_alone():
    b0 = part_f_body()
    return s3d.assembly("part_f_alone", b0)


def part_f_body():
    return s3d.group(
        "part_f_body",
        s3d.transform(part_f("part_f"), x=0, y=0, z=5.64, rx=0, ry=0, rz=0),
    )


def part_f(name, thickness=5, outer_d=10.51, bore_d=3, axis_z=-0.38, crown_radius=0.5):
    r = outer_d / 2
    outline = crown_outline(r, axis_z, crown_radius)
    wheel = s3d.extrude(name, outline, thickness, both=True)
    wheel = s3d.hole(wheel, bore_d, on=(0, axis_z))
    return s3d.at(wheel, rx=90, rz=90)


def crown_outline(r, z, blend):
    # The broad circular rim ends at the two relief flanks.
    a = 130
    b = 40
    left = (r * math.cos(math.radians(a)), z + r * math.sin(math.radians(a)))
    right = (r * math.cos(math.radians(b)), z + r * math.sin(math.radians(b)))
    return s3d.poly(
        [
            left,
            s3d.arc(center=(0, z), r=r, start=a, end=360 + b),
            (r * 0.71, z + r * 0.64),
            (r * 0.56, z + r * 0.77),
            (r * 0.55, z + r * 0.97),
            s3d.arc(center=(2.39, 4.57), r=blend, start=0, end=70),
            (2.04 + blend * math.cos(math.radians(70)), 4.73 + blend * math.sin(math.radians(70))),
            s3d.arc(center=(2.04, 4.73), r=blend, start=70, end=140),
            (1.02, 4.51),
            (0, 4.59),
            (-1.36 + blend * math.cos(math.radians(40)), 4.95 + blend * math.sin(math.radians(40))),
            s3d.arc(center=(-1.36, 4.95), r=blend, start=40, end=110),
            (-1.84, 5.06),
            (-2.10, 4.16),
            (-3, 3.64),
        ]
    )
