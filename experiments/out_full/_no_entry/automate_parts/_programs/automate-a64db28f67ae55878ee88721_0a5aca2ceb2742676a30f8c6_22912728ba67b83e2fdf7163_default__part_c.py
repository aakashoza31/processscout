import math

import sand3d as s3d


def part_c_alone():
    b0 = part_c_body()
    return s3d.assembly("part_c_alone", b0)


def part_c_body():
    return s3d.group(
        "part_c_body",
        s3d.transform(part_c("part_c"), x=0, y=0, z=13.51, rx=0, ry=0, rz=0),
    )


def part_c(
    name,
    diameter=47,
    h=27,
    t=8.5,
    web=1.5,
    window_w=24.2,
    window_h=16.2,
    corner=3,
    side_w=9,
    side_h=13,
    side_pitch=17,
    recess_r=5,
    recess_d=12,
    lip=1,
    lip_y=0.95,
    groove_w=0.6,
    groove_depth=0.2,
    pilot_d=3,
):
    plate = s3d.at(s3d.extrude(name, s3d.circle(diameter), t, both=True), rx=90, y=-web)
    clip = s3d.at(s3d.extrude("clip", s3d.rect(diameter, t), h, both=True), y=-web)
    plate = s3d.intersect(plate, clip)
    plate = rear_window(plate, window_w, window_h, corner, t, web, h)
    plate = side_windows(plate, side_w, side_h, corner, t, web, side_pitch)
    plate = s3d.hole(plate, 8.05, on=s3d.Frame((0, t / 2 - web, 0), (0, 1, 0)))
    plate = s3d.hole(
        plate,
        pilot_d,
        on=s3d.Frame((side_pitch - side_w / 2 + pilot_d / 2, -web - t / 2, 0), (0, -1, 0)),
        depth=lip,
    )
    plate = front_recess(plate, recess_d, recess_r, web / 2)
    plate = edge_steps(plate, diameter, h, t, web, lip, lip_y, groove_w, groove_depth)
    return plate


def rear_window(ob, w, h, r, t, web, total_h):
    depth = t / 2 + web / 2
    tool = s3d.at(s3d.extrude("rear_window", s3d.rect(w, h, r=r), depth), rx=-90, y=-web - t / 2)
    relief = s3d.at(s3d.extrude("rear_relief", s3d.rect(w, total_h), 2), rx=-90, y=-web - t / 2)
    return s3d.cut(ob, tool, relief)


def side_windows(ob, w, h, r, t, web, pitch):
    tool = s3d.extrude("side_window", s3d.rect(w, h, r=r), t - 1, both=True)
    tool = s3d.at(tool, rx=90, x=-pitch, y=-web + 0.5)
    twin = s3d.transform(s3d.copy(tool), mirror="x")
    ob = s3d.cut(ob, tool, twin)
    notch = s3d.at(
        s3d.extrude("opening", s3d.rect(w, 4), t - 1, both=True),
        rx=90,
        x=-pitch - w / 2,
        y=-web + 0.5,
    )
    return s3d.cut(ob, notch)


def front_recess(ob, d, r, web_face):
    profile = s3d.poly(
        [
            (0, web_face),
            (d / 2, web_face),
            s3d.arc(center=(d / 2, web_face + r), r=r, start=270, end=360),
            (0, web_face + r),
        ]
    )
    tool = s3d.at(s3d.revolve("recess", profile), rx=-90)
    return s3d.cut(ob, tool)


def edge_steps(ob, w, h, t, web, lip, lip_y, groove_w, groove_depth):
    back = -web - t / 2
    tool = s3d.at(
        s3d.extrude("lip_step", s3d.rect(w, lip_y - back), lip), y=(lip_y + back) / 2, z=h / 2 - lip
    )
    twin = s3d.transform(s3d.copy(tool), mirror="z")
    groove = s3d.at(
        s3d.extrude("groove", s3d.rect(w, groove_w), groove_depth),
        y=-web,
        z=h / 2 - lip - groove_depth,
    )
    image = s3d.transform(s3d.copy(groove), mirror="z")
    return s3d.cut(ob, tool, twin, groove, image)
