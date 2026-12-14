import math
import sand3d as s3d


def sink_faucet_assembly():
    sink_basin = sink_basin_body()
    left_handle = faucet_handles(sink_basin, "left_handle", side=-1)
    right_handle = faucet_handles(sink_basin, "right_handle")
    faucet_body = spinning_body(sink_basin, "faucet_body", x=-0.01, y=24.41, z=167.67)
    return s3d.assembly("sink_faucet_assembly", sink_basin, left_handle, right_handle, faucet_body)


def faucet_handles(parent, name, side=1):
    frame = s3d.local(parent, 25.41 * side, 24.41, 85.05, 0, 0, 0)
    handle = s3d.at(handle_body(name), on=frame)
    s3d.joint(f"{name}_spin", handle, frame, kind="continuous")
    return handle


def spinning_body(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    faucet = s3d.at(faucet_body(name), on=frame)
    s3d.joint(f"{name}_spin", faucet, frame, kind="continuous")
    return faucet


def sink_basin_body():
    piece = s3d.transform(sink_basin("sink_basin_piece"), x=-0.01, y=1.46, z=28.54)
    return s3d.group("sink_basin_body", piece)


def handle_body(name):
    piece = s3d.transform(faucet_handle(f"{name}_piece"), x=0, y=0, z=-13.97, rx=0, ry=0, rz=0)
    return s3d.group(name, piece)


def faucet_body(name):
    piece = s3d.transform(faucet(f"{name}_piece"), x=0, y=-25.4, z=-55.28, rx=0, ry=0, rz=90)
    return s3d.group(name, piece)


def sink_basin(name, w=113.12, d=65.11, h=57.15, wall=5.08, floor=6.35, radius=19.05, straight=7.81):
    front_depth = 2 * radius + straight
    center_y = -d / 2 + front_depth / 2
    front = s3d.extrude(name, s3d.rect(w, front_depth, r=radius), h, both=True)
    front = s3d.at(front, y=center_y)
    back_depth = d - front_depth / 2
    back = s3d.extrude("back", s3d.rect(w - 2 * radius, back_depth), h, both=True)
    back = s3d.at(back, y=d / 2 - back_depth / 2)
    basin = s3d.join(front, back)
    return basin_pocket(
        basin, w - 2 * wall, front_depth - 2 * wall, radius - wall, h - floor, center_y, -h / 2 + floor, wall
    )


def basin_pocket(ob, width, depth, radius, height, y, z, floor_radius):
    tool = s3d.extrude("cavity", s3d.rect(width, depth, r=radius), height)
    tool = s3d.fillet(tool, floor_radius, edges="bottom")
    tool = s3d.at(tool, y=y, z=z)
    return s3d.cut(ob, tool)


def faucet_handle(name, diameter=17.78, height=27.94, top_d=12.7, width=22.07, collar=2.54, twist=20):
    bottom = -height / 2
    body = s3d.revolve(
        name,
        s3d.poly(
            [
                (0, bottom),
                (diameter / 2, bottom),
                (diameter / 2, bottom + collar),
                s3d.spline(
                    [(diameter / 2, bottom + collar), (top_d / 2 + collar / 2, 0), (top_d / 2, height / 2 - collar)]
                ),
                (top_d / 2, height / 2),
                (0, height / 2),
            ]
        ),
    )
    return add_ribs(body, diameter, width, height, collar, top_d, twist)


def add_ribs(body, diameter, width, height, collar, top_d, twist):
    root = diameter / 2 - collar / 4
    profile = s3d.poly([(root, -collar), (width / 2, 0), (root, collar)])
    rib = s3d.sweep(
        "rib", profile, [(0, 0, -height / 2 + collar), (0, 0, height / 2 - collar)], scale=top_d / width, twist=twist
    )
    foot = s3d.at(s3d.extrude("rib_foot", profile, collar), z=-height / 2)
    rib = s3d.join(rib, foot)
    ribs = s3d.at(rib, on=s3d.ring(4, 0))
    return s3d.join(body, ribs)


def faucet(name, shaft_d=12.7, shaft_len=76.2, bend_d=50.8):
    radius = bend_d / 2
    bottom = -(shaft_len + radius + shaft_d / 2) / 2
    shoulder = bottom + shaft_len
    stem = s3d.at(s3d.cylinder(name, shaft_d, shaft_len), x=radius, z=bottom)
    bend = round_bend(shaft_d, radius, shoulder)
    return s3d.join(stem, bend)


def round_bend(diameter, radius, height):
    path = s3d.arc(r=radius, start=0, end=180)
    bend = s3d.wire("bend", path, diameter)
    return s3d.at(bend, rx=90, z=height)
