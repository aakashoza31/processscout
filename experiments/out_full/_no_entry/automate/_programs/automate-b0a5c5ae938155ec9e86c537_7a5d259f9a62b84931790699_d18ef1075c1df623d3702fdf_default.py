import math
import sand3d as s3d


def adjustable_mounting_bracket():
    fixed_base = fixed_base_body()
    moving_carriage = carriage(fixed_base, "moving_carriage", x=22.54, y=99.13, z=9.21)
    return s3d.assembly("adjustable_mounting_bracket", fixed_base, moving_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    moving_carriage = s3d.at(moving_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", moving_carriage, frame, kind="prismatic", range=(-9.2, 0))
    return moving_carriage


def fixed_base_body():
    mounting_rail_piece = mounting_rail("mounting_rail_piece")
    mounting_rail_piece = s3d.transform(mounting_rail_piece, x=-0.04, y=-0.02, z=3.18, rx=0, ry=0, rz=0)
    return s3d.group("fixed_base", mounting_rail_piece)


def moving_carriage_body(name):
    piece = triangular_slide_plate(f"{name}_piece")
    piece = s3d.transform(piece, x=-12.5, y=-8, z=1.59, rx=0, ry=0, rz=0)
    return s3d.group(name, piece)


def mounting_rail(name, w=60.16, length=210.3, t=6.35):
    plate = s3d.extrude(name, s3d.rect(w, length, r=8), t, both=True)
    s3d.hole(
        plate,
        5.2,
        on=[
            (-19.92, 99.15),
            (22.58, 99.15),
            (17.98, 81.65),
            (-22.02, 81.65),
            (-2.42, 99.15),
            (17.98, 16.65),
            (-22.02, 16.65),
        ],
    )
    s3d.hole(
        plate,
        8.2,
        on=[
            (-4.37, -48),
            (-9.37, -9.9),
            (-4.37, -9.9),
            (-9.37, -48),
            (-19.93, -86.1),
            (19.74, -86.1),
        ],
    )
    s3d.hole(plate, 36, on=[(30.09, -12.09), (29.93, -49.13)])
    return plate


def triangular_slide_plate(
    name,
    w=36.75,
    d=27.75,
    t=3.18,
    hole_d=5.2,
    boss_d=11.75,
    slot_w=11,
    slot_h=4,
    slot_pitch=8,
    window_y=3,
):
    radius = boss_d / 2
    pitch = w - boss_d
    half_pitch = pitch / 2
    row_y = (d - boss_d) / 2
    tangent = math.degrees(math.atan2(-half_pitch, 2 * row_y))
    outline = s3d.poly(
        [
            (-half_pitch, d / 2),
            (half_pitch, d / 2),
            s3d.arc(center=(half_pitch, row_y), r=radius, start=90, end=tangent),
            s3d.arc(center=(0, -row_y), r=radius, start=tangent, end=-180 - tangent),
            s3d.arc(center=(-half_pitch, row_y), r=radius, start=-180 - tangent, end=-270),
        ]
    )
    plate = s3d.extrude(name, outline, t, both=True)
    drill_mounts(plate, hole_d, pitch, row_y)
    slide_windows(plate, slot_w, slot_h, slot_pitch, window_y)
    return plate


def drill_mounts(plate, diameter, pitch, row_y):
    s3d.hole(plate, diameter, on=s3d.grid(2, 1, pitch).move(y=row_y))
    s3d.hole(plate, diameter, on=(0, -row_y))


def slide_windows(plate, width, height, pitch, centre_y):
    frames = s3d.grid(1, 2, 0, pitch, on=plate.face("top")).move(y=centre_y)
    s3d.pocket(plate, s3d.rect(width, height), on=frames)
