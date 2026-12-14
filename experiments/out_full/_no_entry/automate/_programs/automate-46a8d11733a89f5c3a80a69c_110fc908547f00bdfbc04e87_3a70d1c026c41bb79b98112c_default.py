import math
import sand3d as s3d


def hinged_access_panel():
    frame_ = frame_body()
    door = door_leaf(frame_, "door", x=174.45, y=-15, z=147.53)
    return s3d.assembly("hinged_access_panel", frame_, door)


def door_leaf(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    door = s3d.at(door_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", door, frame, kind="continuous")
    return door


def frame_body():
    part_a_piece = s3d.transform(part_a("frame_piece"), x=-0.05, y=0, z=152.53, rx=0, ry=0, rz=0)
    return s3d.group("frame", part_a_piece)


def door_body(name):
    access_door_piece = s3d.transform(access_door(f"{name}_piece"), x=-112.5, y=15, z=0, rx=0, ry=0, rz=0)
    return s3d.group(name, access_door_piece)


def part_a(
    name,
    w=397,
    d=30,
    h=305,
    corner=30,
    rail=15,
    window_left=-55.5,
    window_right=175.5,
    recess_left=-168.5,
    recess_right=-69.5,
    recess_bottom=-128.75,
    recess_top=-66.75,
):
    plate = s3d.extrude(name, s3d.rect(w, h, r=corner), d, both=True)
    cut_window(plate, window_left, window_right, h / 2 - rail, d)
    rear = s3d.poly(
        [
            (window_left, -48),
            (-59, -45),
            (-59, -14),
            (-91, -14),
            (-91, 77.5),
            (-59, 77.5),
            (-59, 119),
            (window_left, 122),
        ]
    )
    s3d.cut(plate, s3d.at(s3d.extrude("stepped_notch", rear, d / 2 + 3), z=-d / 2))
    front = s3d.poly([(window_left, 22.5), (-75.5, 22.5), (-75.5, 66.5), (window_left, 66.5)])
    s3d.cut(plate, s3d.extrude("front_notch", front, d, both=True))
    pocket_window(plate, recess_left, recess_right, recess_bottom, recess_top, d, 4)
    s3d.hole(plate, 7, on=(-144.75, -23.25), depth=d + 1)
    s3d.hole(plate, 2, on=s3d.grid(2, 2, 45, 117).move(x=-144.75 + 45 / 2, y=17), depth=d + 1)
    return s3d.at(plate, rx=90)


def cut_window(plate, left, right, half_height, depth):
    outline = s3d.poly(
        [
            (left, -half_height),
            (right, -half_height),
            (right, -110.5),
            (right + 3, -107.5),
            (right + 3, -35.5),
            (right, -32.5),
            (right, 22.5),
            (right + 3, 25.5),
            (right + 3, 97.5),
            (right, 100.5),
            (right, half_height),
            (left, half_height),
        ]
    )
    s3d.cut(plate, s3d.extrude("window", outline, depth + 2, both=True))


def pocket_window(plate, left, right, bottom, top, depth, floor):
    tool = s3d.extrude("recess", s3d.rect(right - left, top - bottom, r=2), depth - floor)
    s3d.cut(plate, s3d.at(tool, x=(left + right) / 2, y=(top + bottom) / 2, z=-depth / 2))


def access_door(name, w=225, d=30, h=270.5, rebate_w=64, rebate_h=145, skin=9, relief=3, lip=5, lip_h=10):
    plate = s3d.extrude(name, s3d.rect(w, h, r=relief / 2), d, both=True)
    plate = s3d.at(plate, rx=90)
    plate = door_rebate(plate, w, d, rebate_w, rebate_h, skin, lip, lip_h)
    plate = edge_reliefs(plate, w, d, relief, h)
    return plate


def door_rebate(ob, w, d, width, height, skin, lip, lip_h):
    tool = s3d.extrude("rebate", s3d.rect(width * 2, height, r=2), d - skin)
    tool = s3d.at(tool, rx=90, x=-w / 2, y=d / 2)
    ob = s3d.cut(ob, tool)
    shelf = s3d.extrude("lip", s3d.rect(width * 2, lip_h), lip)
    shelf = s3d.at(shelf, rx=90, x=-w / 2, y=d / 2, z=height / 2 + lip_h / 2)
    return s3d.cut(ob, shelf)


def edge_reliefs(ob, w, d, relief, h):
    length = 75
    pitch = 135
    frames = s3d.grid(1, 2, 0, pitch, on=s3d.Frame((w / 2 + relief, 0, 0), normal=(0, -1, 0)))
    tool = s3d.extrude("right relief", s3d.rect(relief * 4, length, r=relief), d, both=True)
    tool = s3d.at(tool, on=frames)
    ob = s3d.cut(ob, tool)
    left = s3d.extrude("left relief", s3d.rect(relief * 4, h - 34, r=relief), d, both=True)
    left = s3d.at(left, rx=90, x=-w / 2 - relief)
    return s3d.cut(ob, left)
