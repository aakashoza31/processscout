import math

import sand3d as s3d


def vise_base_alone():
    b0 = vise_base_body()
    return s3d.assembly("vise_base_alone", b0)


def vise_base_body():
    return s3d.group(
        "vise_base_body",
        s3d.transform(vise_base("vise_base"), x=0, y=0, z=51.84, rx=0, ry=0, rz=0),
    )


def vise_base(name, w=304.8, d=203.2, h=103.69, unit=25.4, ear_t=9.53):
    bottom = -h / 2
    rail = s3d.at(s3d.extrude(name, s3d.rect(w, unit * 2), unit * 1.5), y=unit * 1.5, z=bottom)
    rail = rail_rebate(rail, w, unit, bottom)
    other = s3d.transform(s3d.copy(rail), mirror="y")
    s3d.join(rail, other)
    rear = rear_wall(w, unit, bottom)
    front = s3d.at(
        s3d.extrude("crosspiece", s3d.rect(unit * 1.5, unit * 5), unit * 2),
        x=w / 2 - unit * 0.75,
        z=bottom,
    )
    arch = screw_support(w, unit, bottom)
    s3d.join(front, arch)
    front = front_passage(front, w, unit, bottom)
    s3d.join(rail, rear, front)
    rail = screw_bore(rail, w, unit, bottom)
    ear = mounting_ear(w, d, unit, bottom, ear_t)
    s3d.join(rail, ear, s3d.transform(s3d.copy(ear), mirror="y"))
    return rail


def rail_rebate(ob, length, unit, bottom):
    tool = s3d.at(
        s3d.extrude("groove", s3d.rect(length, unit * 0.75), unit * 0.5),
        y=unit * 0.875,
        z=bottom + unit * 0.65,
    )
    return s3d.cut(ob, tool)


def front_passage(ob, w, u, bottom):
    stem = s3d.at(
        s3d.extrude("passage", s3d.rect(u * 1.5, u), u * 1.5), x=w / 2 - u * 0.75, z=bottom
    )
    cross = s3d.at(
        s3d.extrude("undercut", s3d.rect(u * 1.5, u * 2.5), u / 2),
        x=w / 2 - u * 0.75,
        z=bottom + u * 0.65,
    )
    return s3d.cut(ob, stem, cross)


def rear_wall(w, u, bottom):
    profile = s3d.poly(
        [
            (-w / 2, bottom),
            (-w / 2 + u * 1.25, bottom),
            (-w / 2 + u * 1.25, bottom + u * 4),
            (-w / 2 + u * 0.75, bottom + u * 4),
            (-w / 2, bottom + u * 3.25),
        ]
    )
    return s3d.at(s3d.extrude("fixed_jaw", profile, u * 5, both=True), rx=90)


def screw_support(w, u, bottom):
    centre = bottom + u * 3
    side_y = u * math.cos(math.radians(30))
    side_z = centre + u / 2
    profile = s3d.poly(
        [
            (-u * 2, bottom + u * 2),
            (-side_y, side_z),
            s3d.arc(center=(0, centre), r=u, start=150, end=30),
            (u * 2, bottom + u * 2),
        ]
    )
    return s3d.extrude(
        "screw_bracket",
        profile,
        u * 1.4,
        both=True,
        on=s3d.Frame((w / 2 - u * 0.8, 0, 0), normal=(1, 0, 0)),
    )


def screw_bore(ob, w, u, bottom):
    return s3d.hole(
        ob, u, on=s3d.Frame((w / 2, 0, bottom + u * 3), normal=(1, 0, 0)), depth=u * 1.5
    )


def mounting_ear(w, d, u, bottom, t):
    ear = s3d.at(
        s3d.extrude("mounting_lug", s3d.slot(u * 2, u), t),
        x=-w / 2 + u * 2,
        y=d / 2 - u,
        z=bottom,
        rz=90,
    )
    return s3d.pocket(
        ear,
        s3d.slot(u * 0.75, u / 4),
        on=s3d.Frame((-w / 2 + u * 2, d / 2 - u * 0.75, bottom + t)).turn(rz=90),
        depth=t,
    )
