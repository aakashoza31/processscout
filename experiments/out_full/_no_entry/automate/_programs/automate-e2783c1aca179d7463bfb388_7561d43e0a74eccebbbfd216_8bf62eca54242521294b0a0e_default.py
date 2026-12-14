import sand3d as s3d
import math


def opposed_slide_fixture():
    stationary_guide = stationary_guide_body()
    left_carriage = carriage(stationary_guide, "left_carriage", x=-39.82, y=-0.04, z=33.76, rx=90, ry=-45, rz=90)
    right_carriage = sliding_carriage(
        stationary_guide, "right_carriage", x=43, y=-0.04, z=33.76, rx=-90, ry=-45, rz=-90
    )
    return s3d.assembly("opposed_slide_fixture", stationary_guide, left_carriage, right_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    left_carriage = s3d.at(left_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", left_carriage, frame, kind="prismatic", range=(0, 28.4))
    return left_carriage


def sliding_carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    right_carriage = s3d.at(right_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", right_carriage, frame, kind="prismatic", range=(-41.7, 0))
    return right_carriage


def stationary_guide_body():
    piece = guide_plate("guide_plate")
    piece = s3d.transform(piece, x=-6.66, y=-0.04, z=71.86)
    return s3d.group("stationary_guide", piece)


def left_carriage_body(name):
    piece = left_slide_plate(f"{name}_piece")
    piece = s3d.transform(piece, x=26.94, y=26.94, z=1.59)
    return s3d.group(name, piece)


def right_carriage_body(name):
    piece = right_slide_plate(f"{name}_piece")
    piece = s3d.transform(piece, x=26.94, y=-26.94, z=-4.76, rx=180)
    return s3d.group(name, piece)


def guide_plate(name, half_side=44.45, thickness=3.175, bore_d=9.53, pitch_radius=38.1):
    side = half_side * 2
    plate = s3d.extrude(name, s3d.rect(side, side), thickness, both=True)
    s3d.hole(plate, bore_d, on=s3d.ring(4, pitch_radius, on=plate.face("+Z")))
    plate = s3d.transform(plate, rz=45)
    return s3d.transform(plate, ry=90)


def left_slide_plate(name, w=101.6, d=101.6, t=9.53):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    s3d.pocket(plate, s3d.rect(w - 12.7, d - 12.7), depth=3.18, on=plate.face("top"))
    s3d.hole(plate, 25.4, depth=t, on=(0, 0))
    s3d.hole(
        plate,
        6.35,
        depth=6.35,
        on=[(-38.1, 38.1, -1.59), (38.1, -38.1, -1.59), (38.1, 38.1, -1.59), (-38.1, -38.1, -1.59)],
    )
    s3d.hole(
        plate,
        9.53,
        depth=6.35,
        on=[(-26.94, 26.94, -1.59), (26.94, 26.94, -1.59), (26.94, -26.94, -1.59), (-26.94, -26.94, -1.59)],
    )
    return plate


def right_slide_plate(name, w=101.6, d=101.6, t=9.53, small=6.35, large=9.53, center=25.4, offset=38.1, diag=26.94):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    s3d.hole(plate, small, on=[(-offset, -offset), (-offset, offset), (offset, -offset), (offset, offset)])
    s3d.hole(plate, large, on=[(-diag, -diag), (-diag, diag), (diag, -diag), (diag, diag)])
    s3d.hole(plate, center, on=(0, 0))
    return plate
