import math
import sand3d as s3d


def desktop_organizer():
    organizer_base = organizer_base_body()
    left_pivot_rod = spinning_pivot_rod(organizer_base, "left_pivot_rod", side=-1)
    right_pivot_rod = spinning_pivot_rod(organizer_base, "right_pivot_rod")
    return s3d.assembly("desktop_organizer", organizer_base, left_pivot_rod, right_pivot_rod)


def spinning_pivot_rod(parent, name, side=1):
    frame = s3d.local(parent, 37.53, 46.45 * side, 2.92, 0, 90, 0)
    rod = s3d.at(pivot_rod_body(name), on=frame)
    s3d.joint(f"{name}_spin", rod, frame, kind="continuous")
    return rod


def organizer_base_body():
    tray = s3d.transform(organizer_tray("organizer_base_piece"), x=0.53, y=0.05, z=17.42, rx=0, ry=0, rz=0)
    return s3d.group("organizer_base", tray)


def pivot_rod_body(name):
    piece = s3d.transform(pivot_rod(name + "_piece"), x=0, y=0, z=-37.5, rx=90, ry=0, rz=0)
    return s3d.group(name, piece)


def organizer_tray(
    name,
    w=59,
    length=104,
    h=34.6,
    floor_t=5.6,
    rail_t=3,
    back_depth=11,
    back_top=25,
    peg_d=5.5,
    peg_h=4,
    bore_d=3,
):
    low = -h / 2
    floor_z = low + floor_t
    tray = s3d.at(s3d.box(name, w, length, floor_t), z=low)
    tray = add_side_lips(tray, w, length, low, floor_z, rail_t)
    back_z = h / 2 - peg_h
    shoulder = low + 12.6
    profile = s3d.poly(
        [
            (-w / 2, low),
            (w / 2, low),
            (w / 2, shoulder),
            (w / 2 - 5, shoulder),
            (back_top / 2, back_z),
            (-back_top / 2, back_z),
            (-w / 2 + 5, shoulder),
            (-w / 2, shoulder),
        ]
    )
    rear = s3d.at(s3d.extrude("rear", profile, back_depth), rx=90, y=-length / 2 + back_depth)
    tray = s3d.join(tray, rear)
    peg = s3d.at(s3d.cylinder("peg", peg_d, peg_h), y=-length / 2 + back_depth / 2, z=back_z)
    tray = s3d.join(tray, peg)
    tray = add_divider(tray, w, rail_t, floor_z, -4, 3.25, 5)
    tray = add_divider(tray, w, rail_t, floor_z, 17.75, 3.25, 7)
    nose = s3d.poly(
        [
            (length / 2 - 5, low),
            (length / 2, low),
            (length / 2, low + 8.6),
            s3d.arc(center=(length / 2 - 4, low + 8.6), r=4, start=0, end=90),
            (length / 2 - 5, low + 12.6),
        ]
    )
    end = s3d.at(s3d.extrude("nose", nose, w, both=True), rx=90, rz=90)
    tray = s3d.join(tray, end)
    return axle_bores(tray, w, length, bore_d, low + floor_t / 2, back_depth)


def add_side_lips(tray, w, length, low, floor_z, t):
    lip = s3d.poly(
        [
            (w / 2 - t - 2, floor_z),
            (w / 2 - t, floor_z + 2),
            (w / 2 - t, floor_z + 5),
            (w / 2 - t + 0.5, floor_z + 5),
            (w / 2 - t + 0.5, floor_z + 3),
            (w / 2, floor_z + 3),
            (w / 2, low),
            (w / 2 - t - 2, low),
        ]
    )
    rail = s3d.at(s3d.extrude("side_lip", lip, length, both=True), rx=90)
    return s3d.join(tray, rail, s3d.transform(s3d.copy(rail), mirror="x"))


def add_divider(tray, w, t, z, y, depth, height):
    wall = s3d.at(s3d.box("divider", w - 2 * t, depth, height), y=y + depth / 2, z=z)
    return s3d.join(tray, wall)


def axle_bores(tray, w, length, d, z, back_depth):
    frames = s3d.grid(
        2,
        1,
        length - back_depth,
        0,
        on=s3d.Frame((w / 2, 0, z), normal=(1, 0, 0), up=(0, 0, 1)),
    )
    return s3d.hole(tray, d, on=frames)


def pivot_rod(name):
    return s3d.at(s3d.extrude(name, s3d.circle(2.0), 75.0, both=True), rx=90)
