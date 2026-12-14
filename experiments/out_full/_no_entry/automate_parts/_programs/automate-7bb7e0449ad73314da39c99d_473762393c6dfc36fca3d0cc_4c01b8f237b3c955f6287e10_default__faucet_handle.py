import math

import sand3d as s3d


def faucet_handle_alone():
    b0 = faucet_handle_body()
    return s3d.assembly("faucet_handle_alone", b0)


def faucet_handle_body():
    return s3d.group(
        "faucet_handle_body",
        s3d.transform(faucet_handle("faucet_handle"), x=0, y=0, z=13.97, rx=0, ry=0, rz=0),
    )


def faucet_handle(
    name, diameter=17.78, height=27.94, top_d=12.7, width=22.07, collar=2.54, twist=20
):
    bottom = -height / 2
    body = s3d.revolve(
        name,
        s3d.poly(
            [
                (0, bottom),
                (diameter / 2, bottom),
                (diameter / 2, bottom + collar),
                s3d.spline(
                    [
                        (diameter / 2, bottom + collar),
                        (top_d / 2 + collar / 2, 0),
                        (top_d / 2, height / 2 - collar),
                    ]
                ),
                (top_d / 2, height / 2),
                (0, height / 2),
            ]
        ),
    )
    return add_ribs(body, diameter, width, height, collar, top_d, twist)


def add_ribs(body, diameter, width, height, collar, top_d, twist):
    root = diameter / 2 - collar / 4
    profile = s3d.poly([(root, -collar), (width / 2, 0), (root, collar)])
    rib = s3d.sweep(
        "rib",
        profile,
        [(0, 0, -height / 2 + collar), (0, 0, height / 2 - collar)],
        scale=top_d / width,
        twist=twist,
    )
    foot = s3d.at(s3d.extrude("rib_foot", profile, collar), z=-height / 2)
    rib = s3d.join(rib, foot)
    ribs = s3d.at(rib, on=s3d.ring(4, 0))
    return s3d.join(body, ribs)
