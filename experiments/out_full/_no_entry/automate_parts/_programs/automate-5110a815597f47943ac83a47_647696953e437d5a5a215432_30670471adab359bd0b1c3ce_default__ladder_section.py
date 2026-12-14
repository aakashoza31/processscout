import math

import sand3d as s3d


def ladder_section_alone():
    b0 = ladder_section_body()
    return s3d.assembly("ladder_section_alone", b0)


def ladder_section_body():
    return s3d.group(
        "ladder_section_body",
        s3d.transform(ladder_section("ladder_section"), x=0, y=0, z=7.5, rx=0, ry=0, rz=0),
    )


def ladder_section(
    name,
    w=80,
    d=85,
    h=15,
    rail_r=10,
    end_t=5.5,
    opening_w=50,
    opening_d=30,
    web=10,
    scoop_d=200,
    bore_d=3.5,
):
    zc = h / 2 - rail_r
    yc = d / 2 - rail_r
    profile = s3d.poly(
        [
            (-d / 2, -h / 2),
            (d / 2, -h / 2),
            (d / 2, zc),
            s3d.arc(center=(yc, zc), r=rail_r, start=0, end=90),
            (-yc, h / 2),
            s3d.arc(center=(-yc, zc), r=rail_r, start=90, end=180),
        ]
    )
    base = s3d.extrude(name, profile, w, both=True)
    base = s3d.at(base, rx=90, rz=90)
    base = windows(base, opening_w, opening_d, web, h)
    base = scoop(base, scoop_d, w - 2 * end_t, zc)
    base = end_bores(base, w, d, zc, bore_d, web / 2)
    return base


def windows(ob, w, d, web, h):
    return s3d.pocket(
        ob, s3d.rect(w, d), on=s3d.grid(1, 2, 0, d + web, on=s3d.Frame((0, 0, h / 2))), depth=h
    )


def scoop(ob, d, length, zc):
    return s3d.hole(
        ob, d, on=s3d.Frame((length / 2, 0, zc + d / 2), normal=(1, 0, 0)), depth=length
    )


def end_bores(ob, w, d, z, diam, depth):
    frames = s3d.grid(2, 1, d - 2 * depth)
    s3d.hole(
        ob,
        diam,
        on=s3d.grid(2, 1, d - 2 * depth, on=s3d.Frame((w / 2, 0, z), normal=(1, 0, 0))),
        depth=depth,
    )
    return s3d.hole(
        ob,
        diam,
        on=s3d.grid(2, 1, d - 2 * depth, on=s3d.Frame((-w / 2, 0, z), normal=(-1, 0, 0))),
        depth=depth,
    )
