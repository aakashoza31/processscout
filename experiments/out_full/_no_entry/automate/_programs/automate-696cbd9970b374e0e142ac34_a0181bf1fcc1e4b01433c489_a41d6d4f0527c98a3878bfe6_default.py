import math
import sand3d as s3d


def electronics_enclosure():
    part_b = part_b_body()
    cover = sliding_cover(part_b, "cover", x=21.48, y=-16.54, z=19.98)
    return s3d.assembly("electronics_enclosure", part_b, cover)


def sliding_cover(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    cover = s3d.at(cover_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", cover, frame, kind="prismatic", range=(-20, 0))
    return cover


def part_b_body():
    enclosure_case_piece = enclosure_case("part_b_body_piece")
    enclosure_case_piece = s3d.transform(enclosure_case_piece, x=-0.02, y=-0.04, z=9.98)
    return s3d.group("part_b_body", enclosure_case_piece)


def cover_body(name):
    enclosure_cover_piece = enclosure_cover(f"{name}_piece")
    enclosure_cover_piece = s3d.transform(enclosure_cover_piece, x=-21.5, y=16.5, z=1)
    return s3d.group(name, enclosure_cover_piece)


def enclosure_cover(name, w=50, d=40, t=2, hole_d=3):
    plate = s3d.extrude(name, s3d.rect(w, d, r=1.5), t, both=True)
    s3d.hole(plate, hole_d, on=s3d.grid(2, 2, w - 7, d - 7), csk=(5, 90))
    return plate


def enclosure_case(name, w=50, d=40, h=20, wall=1, corner_r=2, screw_d=3, boss_d=10):
    case = s3d.extrude(name, s3d.rect(w, d, r=corner_r), h, both=True)
    cavity = cavity_outline(w / 2 - wall, d / 2 - wall, corner_r)
    tool = s3d.at(s3d.extrude("interior", cavity, h - wall), z=-h / 2 + wall)
    case = s3d.cut(case, tool)
    screw_frame = s3d.Frame((0, 0, h / 2))
    case = s3d.hole(case, screw_d, on=s3d.grid(2, 2, w - 7 * wall, d - 7 * wall, on=screw_frame), depth=h / 2)
    case = mounting_post(case, -4 * wall, -4 * wall, -h / 2 + wall, boss_d, screw_d, wall)
    case = mounting_post(case, 11 * wall, 6 * wall, -h / 2 + wall, boss_d, screw_d, wall)
    return side_window(case, wall, h)


def cavity_outline(x, y, r):
    a = x - 7 * r / 2
    b = y - 7 * r / 2
    return s3d.poly(
        [
            (-a, -y),
            (a, -y),
            s3d.arc(center=(a, -y + r), r=r, start=270, end=360),
            (x - 5 * r / 2, -y + 3 * r / 2),
            s3d.arc(center=(x - 3 * r / 2, -y + 3 * r / 2), r=r, start=180, end=90),
            (x - r, -b - r),
            s3d.arc(center=(x - r, -b), r=r, start=270, end=360),
            (x, b),
            s3d.arc(center=(x - r, b), r=r, start=0, end=90),
            (x - 3 * r / 2, y - 5 * r / 2),
            s3d.arc(center=(x - 3 * r / 2, y - 3 * r / 2), r=r, start=270, end=180),
            (a + r, y - r),
            s3d.arc(center=(a, y - r), r=r, start=0, end=90),
            (-a, y),
            s3d.arc(center=(-a, y - r), r=r, start=90, end=180),
            (-x + 5 * r / 2, y - 3 * r / 2),
            s3d.arc(center=(-x + 3 * r / 2, y - 3 * r / 2), r=r, start=0, end=-90),
            (-x + r, b + r),
            s3d.arc(center=(-x + r, b), r=r, start=90, end=180),
            (-x, -b),
            s3d.arc(center=(-x + r, -b), r=r, start=180, end=270),
            (-x + 3 * r / 2, -y + 5 * r / 2),
            s3d.arc(center=(-x + 3 * r / 2, -y + 3 * r / 2), r=r, start=90, end=0),
            (-a - r, -y + r),
            s3d.arc(center=(-a, -y + r), r=r, start=180, end=270),
        ]
    )


def mounting_post(case, x, y, z, diameter, bore, t):
    foot = s3d.at(s3d.cylinder("foot", diameter, 2 * t), x=x, y=y, z=z)
    neck = s3d.at(s3d.cylinder("post", diameter / 2, 3 * t), x=x, y=y, z=z + 2 * t)
    case = s3d.join(case, foot, neck)
    return s3d.hole(case, bore, on=s3d.Frame((x, y, z + 5 * t)), depth=4 * t)


def side_window(case, t, h):
    return s3d.pocket(case, s3d.rect(4 * t, 5 * t), depth=t, on=s3d.bbox(case, "-Y").move(y=-h / 8))
