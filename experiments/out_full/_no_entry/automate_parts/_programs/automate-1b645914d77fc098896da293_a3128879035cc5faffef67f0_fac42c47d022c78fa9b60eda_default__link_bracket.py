import math

import sand3d as s3d


def link_bracket_alone():
    b0 = link_bracket_body()
    return s3d.assembly("link_bracket_alone", b0)


def link_bracket_body():
    return s3d.group(
        "link_bracket_body",
        s3d.transform(link_bracket("link_bracket"), x=0, y=0, z=17.04, rx=0, ry=0, rz=0),
    )


def link_bracket(
    name, w=101.6, d=110.04, t=25.4, eye_y=-27.53, shoulder_y=10.57, rail_length=44.45, rim=5.08
):
    r = t / 2
    x = w / 2 - r
    back = d / 2
    profile = s3d.poly(
        [
            (-w / 2, shoulder_y + r),
            (w / 2, shoulder_y + r),
            (w / 2, shoulder_y),
            s3d.arc(center=(x, shoulder_y), r=r, start=0, end=-90),
            s3d.arc(center=(x, shoulder_y - t), r=r, start=90, end=180),
            (t, eye_y),
            s3d.arc(center=(0, eye_y), r=t, start=0, end=-180),
            (-t, shoulder_y - t),
            s3d.arc(center=(-x, shoulder_y - t), r=r, start=0, end=90),
            s3d.arc(center=(-x, shoulder_y), r=r, start=270, end=180),
        ]
    )
    web = s3d.extrude(name, profile, t, both=True)
    web = round_web(web, r)
    web = eye_bore(web, t, eye_y, rim)
    rail = s3d.at(side_rail(t, rail_length), x=-x, y=back, rx=90)
    twin = s3d.transform(s3d.copy(rail), mirror="x")
    bridge = s3d.at(s3d.extrude("bridge", s3d.circle(t), w - t * 2, both=True), y=back - r, ry=90)
    return s3d.join(web, rail, twin, bridge)


def round_web(ob, r):
    return s3d.fillet(ob, r * 0.999, edges="top bottom")


def eye_bore(ob, d, y, r):
    ob = s3d.hole(ob, d, on=(0, y))
    half = d / 2
    section = s3d.poly(
        [
            (0, -d),
            (half + r, -d),
            (half + r, -half),
            s3d.arc(center=(half + r, -half + r), r=r, start=270, end=180),
            (half, half - r),
            s3d.arc(center=(half + r, half - r), r=r, start=180, end=90),
            (half + r, d),
            (0, d),
        ]
    )
    tool = s3d.at(s3d.revolve("rounded_entrances", section), y=y)
    return s3d.cut(ob, tool)


def side_rail(d, length):
    r = d / 2
    section = s3d.poly(
        [(0, -r), (r, -r), (r, r), (0, r), s3d.arc(center=(0, 0), r=r, start=90, end=270)]
    )
    return s3d.extrude("rail", section, length)
