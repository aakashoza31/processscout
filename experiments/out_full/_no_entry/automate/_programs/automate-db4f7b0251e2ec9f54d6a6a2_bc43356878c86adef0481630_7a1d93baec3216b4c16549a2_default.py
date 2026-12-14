import math
import sand3d as s3d


def mechanical_enclosure():
    main_housing = main_housing_body()
    rotating_cover = lid(main_housing, "rotating_cover", x=0.12, y=17.46, z=44.97, ry=90)
    rotating_latch = closure_latch(main_housing, "rotating_latch", x=0.19, y=15.48, z=24.86, ry=-90)
    return s3d.assembly("mechanical_enclosure", main_housing, rotating_cover, rotating_latch)


def lid(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    cover = s3d.at(rotating_cover_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", cover, frame, kind="continuous")
    return cover


def closure_latch(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    latch = s3d.at(rotating_latch_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", latch, frame, kind="continuous")
    return latch


def main_housing_body():
    housing_1 = s3d.transform(housing("housing_1"), x=0.12, y=-0.04, z=23.32)
    housing_2 = s3d.transform(housing("housing_2"), x=-0.13, y=0.12, z=29.01)
    cover_1 = s3d.transform(cover("cover_1"), x=-0.14, y=0.12, z=55.64)
    latch_2 = s3d.transform(latch("latch_2"), x=-0.02, y=16.62, z=18.43)
    return s3d.group("main_housing", housing_1, housing_2, cover_1, latch_2)


def rotating_cover_body(name):
    piece = s3d.transform(cover(f"{name}_piece"), x=-4.25, y=-17.5, rz=0, ry=90)
    return s3d.group(name, piece)


def rotating_latch_body(name):
    piece = s3d.transform(latch(f"{name}_piece"), x=-11.84, y=1, ry=90)
    return s3d.group(name, piece)


def housing(name, w=49, d=35, h=46.71, corner=5, side_wall=3, skin=2, web=5.02, floor=4.23, notch=8.04, notch_h=25):
    case = s3d.extrude(name, s3d.rect(w, d, r=corner), h, both=True)
    case = channels(case, w - 2 * side_wall, (d - 2 * skin - web) / 2, (d - 2 * skin + web) / 2, h - floor)
    case = reliefs(case, 40.99, 41.06, -42.57, 43.41, 10.19, d)
    case = wall_notch(case, notch, skin, notch_h, d, h)
    return case


def channels(ob, length, width, pitch, depth):
    return s3d.pocket(ob, s3d.rect(length, width), depth=depth, on=s3d.grid(1, 2, 0, pitch, on=ob.face("top")))


def reliefs(ob, left_d, right_d, left_x, right_x, height, depth):
    s3d.hole(ob, left_d, on=s3d.Frame((left_x, depth / 2, height), (0, 1, 0)))
    s3d.hole(ob, right_d, on=s3d.Frame((right_x, depth / 2, height), (0, 1, 0)))
    return ob


def wall_notch(ob, width, thickness, height, depth, total_h):
    tool = s3d.extrude("wall opening", s3d.rect(width, thickness * 2), height)
    tool = s3d.at(tool, y=-depth / 2, z=-total_h / 2)
    return s3d.cut(ob, tool)


def cover(name, w=49.5, d=35, t=8.5):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    s3d.fillet(plate, 1.75, edges="top bottom")
    return plate


def latch(name):
    return s3d.extrude(name, s3d.rect(7.69, 2.0), 23.68, both=True)
