import sand3d as s3d
import math


def clevis_linkage():
    fixed_link = fixed_link_body()
    rotating_link = link(fixed_link, "rotating_link", x=-0.18, y=8, z=6.87, rx=-90, ry=-4.79, rz=0)
    return s3d.assembly("clevis_linkage", fixed_link, rotating_link)


def link(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rotating_link = s3d.at(rotating_link_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", rotating_link, frame, kind="continuous")
    return rotating_link


def fixed_link_body():
    clevis_link_1 = clevis_link("clevis_link_1")
    return s3d.group("fixed_link", s3d.transform(clevis_link_1, x=-10.18, y=0, z=6.12, rx=0, ry=0, rz=0))


def rotating_link_body(name):
    piece = clevis_link(f"{name}_piece")
    return s3d.group(name, s3d.transform(piece, x=10, y=0.75, z=-8, rx=90, ry=0, rz=0))


def clevis_link(name, width=30, length=20, height=11.5, wall=2, web_t=1.5, end_r=5, bore=6.4, pin=6):
    low = -height / 2
    axle = height / 2 - end_r
    half = width / 2
    cheek = cheek_wall("cheek", width, length, height, wall, end_r, web_t)
    other = s3d.transform(s3d.copy(cheek), mirror="y")
    web = s3d.at(s3d.extrude(name, s3d.rect(half, length - 2 * wall), web_t), x=half / 2, z=low)
    part = s3d.join(web, cheek, other)
    part = cross_bores(part, half - end_r, length / 2 - wall, axle, bore)
    peg = s3d.at(s3d.extrude("pin", s3d.circle(pin), wall), x=-half + end_r, y=length / 2 - wall, z=axle, rx=90)
    return s3d.join(part, peg, s3d.transform(s3d.copy(peg), mirror="y"))


def cheek_wall(name, width, length, height, wall, end_r, web_t):
    half = width / 2
    outer = length / 2
    inner = outer - 2 * wall
    low = -height / 2 + web_t
    axle = height / 2 - end_r
    plan = s3d.poly(
        [
            (-half, outer - wall),
            (-wall, outer - wall),
            s3d.arc(center=(-wall, inner), r=wall, start=90, end=0),
            (half, inner),
            (half, outer - wall),
            (wall, outer - wall),
            s3d.arc(center=(wall, outer), r=wall, start=270, end=180),
            (-half, outer),
        ]
    )
    blank = s3d.at(s3d.extrude(name, plan, height - web_t), z=low)
    elevation = s3d.poly(
        [
            (-half, low),
            (half, low),
            (half, axle),
            s3d.arc(center=(half - end_r, axle), r=end_r, start=0, end=90),
            (-half + end_r, height / 2),
            s3d.arc(center=(-half + end_r, axle), r=end_r, start=90, end=180),
        ]
    )
    roof = s3d.at(s3d.extrude("roof", elevation, length, both=True), rx=90)
    return s3d.intersect(blank, roof)


def cross_bores(part, x, y, z, diameter):
    return s3d.hole(part, diameter, on=s3d.Frame((x, -y, z), (0, 1, 0)))
