import sand3d as s3d
import math


def electronics_enclosure():
    stationary_housing = stationary_housing_body()
    sliding_cover = cover(stationary_housing, "sliding_cover", x=45.98, y=-20.02, z=-0.01)
    return s3d.assembly("electronics_enclosure", stationary_housing, sliding_cover)


def cover(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_cover = s3d.at(sliding_cover_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_cover, frame, kind="prismatic", range=(0, 50))
    return sliding_cover


def stationary_housing_body():
    enclosure_case_piece = enclosure_case("enclosure_case_piece")
    enclosure_case_piece = s3d.transform(enclosure_case_piece, x=0.98, y=-0.02, z=27.49, rx=180, ry=0, rz=0)
    return s3d.group("stationary_housing", enclosure_case_piece)


def sliding_cover_body(name):
    cover_plate_piece = cover_plate(f"{name}_piece")
    cover_plate_piece = s3d.transform(cover_plate_piece, x=-47, y=20, z=2.5, rx=0, ry=0, rz=0)
    return s3d.group(name, cover_plate_piece)


def enclosure_case(name, w=100, d=50, h=55, wall=5, floor=5, hole_d=5, hole_depth=12, base_radius=2):
    outer = s3d.extrude(name, s3d.rect(w, d, r=wall), h - wall, both=True)
    outer = s3d.at(outer, z=wall / 2)
    s3d.fillet(outer, base_radius, edges="bottom")
    cavity = s3d.extrude("cavity", s3d.rect(w - 2 * wall, d - 2 * wall), h - wall - floor, both=True)
    cavity = s3d.at(cavity, z=(wall + floor) / 2)
    case = s3d.cut(outer, cavity)
    case = corner_returns(case, w, d, h, wall, floor)
    s3d.hole(case, hole_d, depth=hole_depth, on=s3d.grid(2, 2, w - 2 * wall, d - 2 * wall).move(z=h / 2))
    return feet(case, w, d, h, wall)


def corner_returns(case, w, d, h, wall, floor):
    rib = s3d.extrude("corner_return", s3d.rect(wall, wall), h - wall - floor, both=True)
    ribs = s3d.at(rib, on=s3d.grid(2, 2, w - 3 * wall, d - 3 * wall), z=(wall + floor) / 2)
    return s3d.join(case, ribs)


def feet(case, w, d, h, wall):
    foot = s3d.at(s3d.sphere("foot", 2 * wall), z=-wall)
    copies = s3d.at(foot, on=s3d.grid(2, 2, w - 4 * wall, d - 4 * wall).move(z=-h / 2 + wall))
    return s3d.join(case, copies)


def cover_plate(name, w=100.82, d=50.82, t=5, hole_d=5):
    plate = s3d.extrude(name, s3d.rect(w, d, r=4), t, both=True)
    s3d.hole(plate, hole_d, on=s3d.grid(2, 2, w - 10.82, d - 10.82))
    return plate
