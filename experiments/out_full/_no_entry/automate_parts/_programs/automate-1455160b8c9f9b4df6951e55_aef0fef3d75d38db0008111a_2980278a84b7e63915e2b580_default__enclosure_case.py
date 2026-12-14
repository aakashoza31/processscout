import math

import sand3d as s3d


def enclosure_case_alone():
    b0 = enclosure_case_body()
    return s3d.assembly("enclosure_case_alone", b0)


def enclosure_case_body():
    return s3d.group(
        "enclosure_case_body",
        s3d.transform(enclosure_case("enclosure_case"), x=0, y=0, z=27.5, rx=0, ry=0, rz=0),
    )


def enclosure_case(
    name, w=100, d=50, h=55, wall=5, floor=5, hole_d=5, hole_depth=12, base_radius=2
):
    outer = s3d.extrude(name, s3d.rect(w, d, r=wall), h - wall, both=True)
    outer = s3d.at(outer, z=wall / 2)
    s3d.fillet(outer, base_radius, edges="bottom")
    cavity = s3d.extrude(
        "cavity", s3d.rect(w - 2 * wall, d - 2 * wall), h - wall - floor, both=True
    )
    cavity = s3d.at(cavity, z=(wall + floor) / 2)
    case = s3d.cut(outer, cavity)
    case = corner_returns(case, w, d, h, wall, floor)
    s3d.hole(
        case, hole_d, depth=hole_depth, on=s3d.grid(2, 2, w - 2 * wall, d - 2 * wall).move(z=h / 2)
    )
    return feet(case, w, d, h, wall)


def corner_returns(case, w, d, h, wall, floor):
    rib = s3d.extrude("corner_return", s3d.rect(wall, wall), h - wall - floor, both=True)
    ribs = s3d.at(rib, on=s3d.grid(2, 2, w - 3 * wall, d - 3 * wall), z=(wall + floor) / 2)
    return s3d.join(case, ribs)


def feet(case, w, d, h, wall):
    foot = s3d.at(s3d.sphere("foot", 2 * wall), z=-wall)
    copies = s3d.at(foot, on=s3d.grid(2, 2, w - 4 * wall, d - 4 * wall).move(z=-h / 2 + wall))
    return s3d.join(case, copies)
