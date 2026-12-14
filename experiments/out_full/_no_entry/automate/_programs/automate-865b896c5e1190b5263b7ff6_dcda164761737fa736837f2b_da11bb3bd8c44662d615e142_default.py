import math
import sand3d as s3d


def pivoting_hand_tool():
    upper_handle = upper_handle_body()
    lower_handle = handle(upper_handle, "lower_handle", x=3.17, y=-0.02, z=37.13, rx=90)
    return s3d.assembly("pivoting_hand_tool", upper_handle, lower_handle)


def handle(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    lower_handle = s3d.at(lower_handle_body(name), on=frame)
    s3d.joint(f"{name}_spin", lower_handle, frame, kind="continuous")
    return lower_handle


def upper_handle_body():
    ring_handle_piece = ring_handle("upper_handle_piece")
    ring_handle_piece = s3d.transform(ring_handle_piece, x=0.03, y=1.75, z=19.76, rx=180, ry=0, rz=0)
    return s3d.group("upper_handle", ring_handle_piece)


def lower_handle_body(name):
    lower_handle_piece = ring_handle(f"{name}_piece")
    lower_handle_piece = s3d.transform(lower_handle_piece, x=-3.14, y=17.37, z=1.78, rx=-90, ry=0, rz=0)
    return s3d.group(name, lower_handle_piece)


def ring_handle(
    name,
    width=134.54,
    depth=7.62,
    height=39.58,
    ring_d=38.1,
    bore_d=25.4,
    edge_r=1.52,
    shank_d=5.59,
    shank_t=3.56,
    hole_d=3.43,
):
    cx = -46.65
    cz = -0.83
    shoulder_x = -11.74
    base_z = -height / 2 + 1.18
    profile = s3d.poly(
        [
            (cx - ring_d / 2, base_z),
            (cx - ring_d / 2, cz),
            s3d.arc(center=(cx, cz), r=ring_d / 2, start=180, end=0),
            s3d.arc(center=(shoulder_x, 3.77), r=16.51, start=196, end=270),
            (shoulder_x, -14.2),
            (shoulder_x, base_z),
        ]
    )
    head = s3d.extrude(name, profile, depth, both=True)
    head = s3d.hole(head, bore_d, on=(cx, cz))
    head = round_head(head, edge_r)
    head = s3d.at(head, rx=90)
    shank = make_shank(
        end_x=width / 2 - shank_d / 2,
        start_x=shoulder_x,
        d=shank_d,
        t=shank_t,
        z=-17,
        step_x=-7.41,
        step_z=-16.49,
    )
    head = s3d.join(head, shank)
    return drill_pin(head, hole_d, x=3.14, z=-17.37)


def round_head(ob, r):
    return s3d.fillet(ob, r, edges="top bottom")


def make_shank(end_x, start_x, d, t, z, step_x, step_z):
    outline = s3d.poly(
        [
            (start_x, z + d / 2),
            (end_x, z + d / 2),
            s3d.arc(center=(end_x, z), r=d / 2, start=90, end=-90),
            (step_x, z - d / 2),
            (step_x, step_z),
            (start_x, step_z),
        ]
    )
    return s3d.at(s3d.extrude("shank", outline, t, both=True), rx=90)


def drill_pin(ob, d, x, z):
    return s3d.hole(ob, d, on=s3d.Frame((x, 0, z), (0, 1, 0)))
