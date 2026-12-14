import math

import sand3d as s3d


def rail_carriage_alone():
    b0 = rail_carriage_body()
    return s3d.assembly("rail_carriage_alone", b0)


def rail_carriage_body():
    return s3d.group(
        "rail_carriage_body",
        s3d.transform(rail_carriage("rail_carriage"), x=0, y=0, z=7.58, rx=0, ry=0, rz=0),
    )


def rail_carriage(
    name,
    length=70,
    width=22,
    height=15,
    web_t=5,
    end_l=10,
    end_w=10,
    groove_d=6.3,
    relieved_d=7.6,
    groove_pitch=16,
    groove_z=-2,
    screw_d=1.78,
    screw_pitch=20,
    bore_d=5.41,
    end_bore=6.76,
):
    base = s3d.at(s3d.box(name, length - end_l, width, web_t), x=-end_l / 2, z=-height / 2)
    end = s3d.at(s3d.box("end", end_l, end_w, height), x=(length - end_l) / 2, z=-height / 2)
    base = s3d.join(base, end)
    base = rail_grooves(base, length, end_l, groove_pitch, groove_z, groove_d, relieved_d)
    base = mounting_holes(base, screw_d, screw_pitch, groove_pitch, length, end_l)
    s3d.hole(base, bore_d, on=s3d.Frame((-end_l / 2, 0, -height / 2 + web_t)), depth=web_t)
    s3d.hole(
        base,
        end_bore,
        on=s3d.Frame((length / 2, 0, height / 2 - web_t), normal=(1, 0, 0)),
        depth=end_l,
    )
    return base


def rail_grooves(ob, length, end_l, pitch, z, diameter, relief):
    start = s3d.Frame((length / 2 - 2 * end_l, 0, z), normal=(1, 0, 0))
    s3d.hole(ob, diameter, on=s3d.grid(2, 1, pitch, on=start), depth=length - 2 * end_l)
    finish = s3d.Frame((length / 2, 0, z), normal=(1, 0, 0))
    s3d.hole(ob, relief, on=s3d.grid(2, 1, pitch, on=finish), depth=2 * end_l)
    return ob


def mounting_holes(ob, diameter, pitch, rail_pitch, length, end_l):
    outer = s3d.Frame((-length / 2 + pitch + end_l * 0.6, 0, 0))
    s3d.hole(ob, diameter, on=s3d.grid(3, 2, pitch, rail_pitch, on=outer))
    middle = s3d.Frame((end_l * 0.3, 0, 0))
    s3d.hole(ob, diameter, on=s3d.grid(3, 1, pitch, on=middle))
    return ob
