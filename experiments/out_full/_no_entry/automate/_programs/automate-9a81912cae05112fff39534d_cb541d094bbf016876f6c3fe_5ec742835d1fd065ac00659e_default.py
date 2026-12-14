import math
import sand3d as s3d


def cam_mechanism():
    main_carriage = main_carriage_body()
    sliding_plunger = plunger(main_carriage, "sliding_plunger", x=-32.62, y=116.49, z=31.49, rx=-39.51)
    rotating_cam = cam(main_carriage, "rotating_cam", x=64.63, y=-100.05, z=79, rx=164.99, rz=25.99)
    return s3d.assembly("cam_mechanism", main_carriage, sliding_plunger, rotating_cam)


def plunger(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    plunger = s3d.at(sliding_plunger_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", plunger, frame, kind="prismatic", range=(-97.6, 27))
    return plunger


def cam(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    cam = s3d.at(rotating_cam_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", cam, frame, kind="continuous")
    return cam


def main_carriage_body():
    square_block_1 = s3d.transform(square_block("square_block_1"), x=-32.62, y=124.57, z=41.29, rx=-39.51)
    octagonal_knob_1 = s3d.transform(octagonal_knob("octagonal_knob"), x=61.75, y=-94.13, z=103.54, rx=-15.01, rz=25.99)
    round_plunger_2 = s3d.transform(round_plunger("round_plunger_2"), x=-95.5, y=-2.2, z=14.7)
    square_block_2 = s3d.transform(square_block("square_block_2"), x=-95.5, y=-2.2, z=40.1)
    return s3d.group("main_carriage", square_block_1, octagonal_knob_1, round_plunger_2, square_block_2)


def sliding_plunger_body(name):
    sliding_plunger_piece = s3d.transform(round_plunger(f"{name}_piece"), z=-14.27)
    return s3d.group(name, sliding_plunger_piece)


def rotating_cam_body(name):
    rotating_cam_piece = s3d.transform(triangular_cam(f"{name}_piece"), x=2.41, y=-7.46, z=25.4, rx=180, rz=25.99)
    return s3d.group(name, rotating_cam_piece)


def square_block(name):
    return s3d.extrude(name, s3d.rect(36.81, 41.42), 25.4, both=True)


def octagonal_knob(name, width=74.42, height=50.8):
    half = width / 2
    inset = width * (math.sqrt(2) - 1) / 2
    plan = s3d.poly(
        [
            (-inset, -half),
            (inset, -half),
            (half, -inset),
            (half, inset),
            (inset, half),
            (-inset, half),
            (-half, inset),
            (-half, -inset),
        ]
    )
    return s3d.extrude(name, plan, height, both=True)


def round_plunger(name):
    return s3d.at(s3d.extrude(name, s3d.circle(33.48), 25.4, both=True))


def triangular_cam(name, width=60.52, depth=51.47, height=50.8, centre_x=1.1, centre_y=-7.76):
    outline = s3d.poly([(-width / 2, 3 * centre_y), (width / 2, -depth / 2), (3 * centre_x, depth / 2)])
    return s3d.extrude(name, outline, height, both=True)
