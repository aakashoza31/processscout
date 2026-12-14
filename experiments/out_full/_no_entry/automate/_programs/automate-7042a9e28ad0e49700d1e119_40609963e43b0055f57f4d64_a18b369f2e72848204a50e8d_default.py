import sand3d as s3d
import math


def folding_propeller():
    fixed_blade = fixed_blade_body()
    left_blade = blade(fixed_blade, "left_blade", x=-36.11, y=-45.1, z=25.4)
    right_blade = blade(
        fixed_blade, "right_blade", x=-20.79, y=41.77, z=25.4, piece_rz=80.16, piece_x=37.13, piece_y=-28.82
    )
    return s3d.assembly("folding_propeller", fixed_blade, left_blade, right_blade)


def blade(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, piece_x=45.5, piece_y=21.78, piece_rz=89.66):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    blade_body_part = s3d.at(blade_body(name, x=piece_x, y=piece_y, rz=piece_rz), on=frame)
    s3d.joint(f"{name}_spin", blade_body_part, frame, kind="continuous")
    return blade_body_part


def fixed_blade_body():
    propeller_blade_1 = s3d.transform(propeller_blade("fixed_blade_piece"), x=-42.85, y=0.27, z=12.7, rx=0, ry=0, rz=0)
    return s3d.group("fixed_blade", propeller_blade_1)


def blade_body(name, x=45.5, y=21.78, rz=89.66):
    piece = s3d.transform(propeller_blade(f"{name}_piece"), x=x, y=y, z=-12.7, rx=0, ry=0, rz=rz)
    return s3d.group(name, piece)


def propeller_blade(name, w=44.11, length=90.73, thickness=25.4, root_width=28.9, tip_drop=3.8):
    left = -w / 2
    bottom = -length / 2
    root = left + root_width
    tip_y = length / 2 - tip_drop
    edge = s3d.spline([(root, bottom), (root + 3.8, 0), (w / 2, tip_y)], tangents=((0, 1), (0.34, 1)))
    end = s3d.spline(
        [(w / 2, tip_y), (0, length / 2 - tip_drop / 4), (left, length / 2)],
        tangents=((-1, 0.17), (-1, 0)),
    )
    plan = s3d.poly([(left, bottom), (root, bottom), edge, end, (left, bottom)])
    return s3d.extrude(name, plan, thickness, both=True)
