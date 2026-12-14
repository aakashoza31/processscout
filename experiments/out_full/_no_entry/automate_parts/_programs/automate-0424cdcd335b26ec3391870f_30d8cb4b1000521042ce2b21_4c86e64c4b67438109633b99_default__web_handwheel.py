import math

import sand3d as s3d


def web_handwheel_alone():
    b0 = web_handwheel_body()
    return s3d.assembly("web_handwheel_alone", b0)


def web_handwheel_body():
    return s3d.group(
        "web_handwheel_body",
        s3d.transform(web_handwheel("web_handwheel"), x=0, y=0, z=18.45, rx=0, ry=0, rz=0),
    )


def web_handwheel(
    name,
    d=34.1,
    width=8,
    web_t=2.5,
    bore=6,
    rim_inner=29.58,
    hub_d=10.4,
    hole_d=2.5,
    hole_r=6.7,
    scallop_d=5,
    scallop_r=14.39,
    slot_l=3.2,
    slot_w=1.1,
    slot_r=10,
):
    rim = s3d.revolve(
        name,
        s3d.poly(
            [
                (rim_inner / 2, width / 2),
                (d / 2, width / 2),
                (d / 2, -width / 2),
                (rim_inner / 2 + 0.35, -width / 2),
            ]
        ),
    )
    web = s3d.extrude("web", s3d.circle(rim_inner), web_t)
    web = s3d.at(web, z=width / 2 - web_t)
    web = web_pattern(web, hole_d, hole_r, scallop_d, scallop_r, slot_l, slot_w, slot_r, width)
    hub = s3d.extrude("hub", s3d.circle(hub_d), width - web_t)
    hub = s3d.at(hub, z=-width / 2)
    wheel = s3d.join(rim, web, hub)
    s3d.hole(wheel, bore)
    return s3d.at(wheel, rx=90)


def web_pattern(web, hole_d, hole_r, scallop_d, scallop_r, slot_l, slot_w, slot_r, width):
    count = 10
    phase = 180 / count
    spread = phase / 4
    s3d.hole(web, hole_d, on=s3d.ring(count, hole_r, start=phase))
    s3d.hole(web, scallop_d, on=s3d.ring(count, scallop_r, start=phase))
    tool = s3d.extrude("slot", s3d.slot(slot_l, slot_w), width, both=True)
    tool = s3d.at(tool, x=slot_r)
    other = s3d.copy(tool)
    s3d.cut(web, s3d.at(tool, on=s3d.ring(count, 0, start=phase - spread)))
    return s3d.cut(web, s3d.at(other, on=s3d.ring(count, 0, start=phase + spread)))
