import math
import sand3d as s3d


def three_arm_rotor():
    center_axle = center_axle_body()
    upper_arm = crank_arm(center_axle, "upper_arm", x=2.09, y=29.84, z=254.99)
    middle_arm = crank_arm(
        center_axle, "middle_arm", x=2.09, y=29.84, z=4.99, rx=180, piece_rx=180, piece_rz=0, piece_x=0, piece_y=24.64
    )
    lower_arm = slider_crank(center_axle, "lower_arm", x=2.09, y=29.84, z=129.99)
    return s3d.assembly("three_arm_rotor", center_axle, upper_arm, middle_arm, lower_arm)


def crank_arm(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, piece_x=10.01, piece_y=-22.52, piece_rx=0, piece_rz=23.96):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    role = s3d.at(arm_body(name, x=piece_x, y=piece_y, rx=piece_rx, rz=piece_rz), on=frame)
    s3d.joint(f"{name}_spin", role, frame, kind="continuous")
    return role


def slider_crank(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    role = s3d.at(arm_body(name, rz=-150.92, x=-12.89, y=-35.36, z=19.17), on=frame)
    s3d.joint(f"{name}_slide", role, frame, kind="prismatic", range=(-139.2, 100.8))
    s3d.joint(f"{name}_spin", role, frame, kind="continuous")
    return role


def center_axle_body():
    support_rod_piece = support_rod("center_axle_piece")
    support_rod_piece = s3d.transform(support_rod_piece, x=2.09, y=29.84, z=129.99, rx=0, ry=0, rz=0)
    return s3d.group("center_axle", support_rod_piece)


def arm_body(name, x=10.01, y=-22.52, z=0, rx=0, rz=23.96):
    piece = three_lobed_plate(f"{name}_piece")
    piece = s3d.transform(piece, x=x, y=y, z=z, rx=rx, ry=0, rz=rz)
    return s3d.group(name, piece)


def three_lobed_plate(
    name,
    thickness=10,
    lobe_d=20,
    hole_d=6,
    pitch=32.85,
    relief_pitch=25.94,
    relief_d=40,
    edge_r=2,
    cy=-8.21,
):
    frame = s3d.Frame((0, cy, 0))
    outline = lobed_outline(pitch, lobe_d / 2, relief_pitch, relief_d / 2)
    plate = s3d.at(s3d.extrude(name, outline, thickness, both=True), y=cy)
    plate = s3d.hole(plate, hole_d, on=s3d.ring(3, pitch, start=90, on=frame))
    plate = s3d.fillet(plate, edge_r, edges="top bottom")
    return plate


def lobed_outline(pitch, radius, relief_pitch, relief_radius):
    x = math.sqrt(3) * pitch / 2
    q = math.sqrt(3) * relief_pitch / 2
    a = math.degrees(math.atan2(pitch - relief_pitch / 2, q))
    turn = 360 / 3
    return s3d.poly(
        [
            s3d.arc(center=(0, pitch), r=radius, start=-a, end=180 + a),
            s3d.arc(center=(-q, relief_pitch / 2), r=relief_radius, start=a, end=a - turn),
            s3d.arc(center=(-x, -pitch / 2), r=radius, start=turn - a, end=180 + a + turn),
            s3d.arc(center=(0, -relief_pitch), r=relief_radius, start=a + turn, end=a),
            s3d.arc(center=(x, -pitch / 2), r=radius, start=2 * turn - a, end=180 + a + 2 * turn),
            s3d.arc(center=(q, relief_pitch / 2), r=relief_radius, start=a + 2 * turn, end=a + turn),
        ]
    )


def support_rod(name):
    return s3d.at(s3d.extrude(name, s3d.circle(5.0), 250.0, both=True))
