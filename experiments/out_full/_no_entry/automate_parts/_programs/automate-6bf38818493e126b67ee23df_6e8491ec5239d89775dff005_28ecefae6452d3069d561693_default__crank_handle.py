import math

import sand3d as s3d


def crank_handle_alone():
    b0 = crank_handle_body()
    return s3d.assembly("crank_handle_alone", b0)


def crank_handle_body():
    return s3d.group(
        "crank_handle_body",
        s3d.transform(crank_handle("crank_handle"), x=0, y=0, z=101.41, rx=0, ry=0, rz=0),
    )


def crank_handle(
    name,
    height=202.82,
    width=76.85,
    depth=44,
    stem_d=22,
    stem_length=100,
    hub_x=-15.63,
    hub_z=-77.14,
    hub_d=40,
    rim_d=45,
    bore_d=8,
):
    bend_z = hub_z + 13 + stem_length
    bend_r = width / 2 - hub_x
    stem = s3d.at(s3d.cylinder(name, stem_d, stem_length), x=hub_x, z=bend_z - stem_length)
    bend = s3d.wire(
        "bend", s3d.arc(center=(width / 2, bend_z), r=bend_r, start=180, end=90), stem_d
    )
    bend = s3d.at(bend, rx=90)
    hub = make_hub(hub_d, rim_d, depth, bore_d)
    hub = s3d.at(hub, x=hub_x, z=hub_z)
    return s3d.join(stem, bend, hub)


def make_hub(d, rim_d, depth, bore_d):
    body = s3d.revolve(
        "hub",
        s3d.poly(
            [
                (0, -20),
                (d / 2, -20),
                (d / 2, -15),
                (rim_d / 2, -15),
                (rim_d / 2, -12),
                (d / 2, -12),
                (d / 2, -9),
                (d / 2 - 5, -4),
                (10, -2),
                (10, 10),
                (0, 10),
            ]
        ),
    )
    body = s3d.at(body, rx=-90)
    s3d.hole(body, bore_d, on=s3d.Frame((0, -20, 0), normal=(0, -1, 0)))
    s3d.hole(body, 30, depth=3, on=s3d.Frame((15, -20, -15), normal=(0, -1, 0)))
    return body
