import math
import sand3d as s3d


def conical_roller_pair():
    fixed_roller = fixed_roller_body()
    adjustable_roller = roller(fixed_roller, "adjustable_roller", x=-0.22, y=0.05, z=29.74, ry=-90)
    return s3d.assembly("conical_roller_pair", fixed_roller, adjustable_roller, adjustable_roller=adjustable_roller)


def roller(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    adjustable_roller = s3d.at(adjustable_roller_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", adjustable_roller, frame, kind="prismatic", range=(-21.1, 0))
    frame_2 = frame
    s3d.joint(f"{name}_spin", adjustable_roller, frame_2, kind="continuous")
    return adjustable_roller


def fixed_roller_body():
    conical_roller_1 = conical_roller("conical_roller_1")
    conical_roller_1 = s3d.transform(conical_roller_1, x=10.53, y=0.05, z=29.74, rz=180)
    return s3d.group("fixed_roller", conical_roller_1)


def adjustable_roller_body(name):
    adjustable_roller_piece = conical_roller(f"{name}_piece")
    adjustable_roller_piece = s3d.transform(adjustable_roller_piece, x=0, y=0, z=10.34, rx=0, ry=90, rz=0)
    return s3d.group(name, adjustable_roller_piece)


def conical_roller(name, length=21.5, diameter=55, bore_d=3.51):
    roller = roller_section(name, length, diameter, bore_d)
    return s3d.at(roller, ry=90)


def roller_section(name, length, diameter, bore_d):
    profile = s3d.poly(
        [
            (diameter / 2 - 1, -length / 2),
            s3d.arc(center=(diameter / 2 - 1, -length / 2 + 1), r=1, start=270, end=360),
            (diameter / 2, -8.65),
            (25.86, 0.18),
            s3d.spline([(25.86, 0.18), (25.72, 0.56), (25.44, 0.83)]),
            (21.05, 3.77),
            (11.22, 8.38),
            (10.72, 8.98),
            (10.72, 9.17),
            (9.65, 9.17),
            (9.65, 8.17),
            (7.15, 8.17),
            (7.15, 8.87),
            (6.49, 8.87),
            (6.49, 9.17),
            (4, 9.17),
            (4, 9.86),
            (3.19, 9.86),
            (3.19, length / 2),
            (bore_d / 2, length / 2),
            (bore_d / 2, 7.55),
            (3.3, 6.5),
            (5.8, 6.5),
            s3d.spline([(5.8, 6.5), (6.5, 5.95), (7.2, 5.05), (8.5, 4.67), (10.5, 4.8), (11.6, 6.1), (12.08, 6.31)]),
            (19.26, 2.95),
            s3d.arc(center=(18.41, 1.14), r=2, start=64.89, end=0),
            (20.41, -4.07),
            s3d.arc(center=(21.41, -4.07), r=1, start=180, end=270),
            (24.16, -5.07),
            (24.86, -8.03),
            (25.4, -length / 2),
        ]
    )
    return s3d.revolve(name, profile)
