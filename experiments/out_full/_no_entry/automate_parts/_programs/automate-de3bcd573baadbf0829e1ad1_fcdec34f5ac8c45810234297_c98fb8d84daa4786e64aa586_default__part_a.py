import math

import sand3d as s3d


def part_a_alone():
    b0 = part_a_body()
    return s3d.assembly("part_a_alone", b0)


def part_a_body():
    return s3d.group(
        "part_a_body",
        s3d.transform(part_a("part_a"), x=0, y=0, z=454.02, rx=0, ry=0, rz=0),
    )


def part_a(
    name,
    w=1851.03,
    d=622.3,
    h=908.05,
    t=50.8,
    stile_w=101.6,
    end_w=304.8,
    first_x=-417.515,
    stile_pitch=558.8,
):
    half_t = t / 2
    top = s3d.at(s3d.extrude(name, s3d.rect(w, d), t), z=h / 2 - t)
    inset_top = panel("under_top", w, d - t, half_t, 0, -half_t, h / 2 - t - half_t / 2)
    floor = panel("floor", w, d - t, t, 0, -half_t, -h / 2 + t / 2)
    wall_h = h - 2 * t
    back = panel("back", w, t, wall_h, 0, -d / 2 + t / 2, 0)
    left = panel("left", half_t, d - t, wall_h, -w / 2 + half_t / 2, -half_t, 0)
    end = panel("end", end_w, d - t, wall_h, w / 2 - end_w / 2, -half_t, 0)
    lip = panel(
        "end_lip", end_w - half_t, t, wall_h, w / 2 - (end_w - half_t) / 2, d / 2 - t / 2, 0
    )
    stiles = s3d.at(
        s3d.extrude("stile", s3d.rect(stile_w, half_t), wall_h, both=True),
        on=s3d.grid(2, 1, stile_pitch),
        x=first_x + stile_pitch / 2,
        y=d / 2 - t - half_t / 2,
    )
    rib = panel("rib", half_t, t, wall_h, first_x + stile_pitch - half_t / 2, d / 2 - t / 2, 0)
    return s3d.join(top, inset_top, floor, back, left, end, lip, stiles, rib)


def panel(name, w, d, h, x, y, z):
    return s3d.at(s3d.extrude(name, s3d.rect(w, d), h, both=True), x=x, y=y, z=z)
