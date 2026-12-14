import sand3d as s3d
import math


def clock():
    fixed_dial = fixed_dial_body()
    rotating_hand = hand(fixed_dial, "rotating_hand", x=-0.01, y=0.05, z=8.97)
    return s3d.assembly("clock", fixed_dial, rotating_hand)


def hand(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rotating_hand = s3d.at(rotating_hand_body(name), on=frame)
    s3d.joint(f"{name}_spin", rotating_hand, frame, kind="continuous")
    return rotating_hand


def fixed_dial_body():
    clock_face_piece = clock_face("fixed_dial_piece")
    clock_face_piece = s3d.transform(clock_face_piece, x=-0.01, y=0.05, z=4.47, rx=0, ry=0, rz=0)
    return s3d.group("fixed_dial", clock_face_piece)


def rotating_hand_body(name):
    clock_hand_piece = clock_hand(f"{name}_piece")
    clock_hand_piece = s3d.transform(clock_hand_piece, x=0.77, y=-11.33, z=1.5, rx=0, ry=0, rz=-176.13)
    return s3d.group(name, clock_hand_piece)


def clock_hand(name, d=18.31, length=41.02, t=3):
    r = d / 2
    center_y = -11.35
    tip_y = length / 2
    outline = s3d.poly(
        [
            s3d.arc(center=(0, center_y), r=r, start=110, end=430),
            (0, tip_y),
        ]
    )
    return s3d.extrude(name, outline, t, both=True)


def clock_face(name):
    return s3d.at(s3d.extrude(name, s3d.circle(76.17), 9.0, both=True))
