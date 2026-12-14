import math

import sand3d as s3d


def handwheel_alone():
    b0 = handwheel_body()
    return s3d.assembly("handwheel_alone", b0)


def handwheel_body():
    return s3d.group(
        "handwheel_body",
        s3d.transform(handwheel("handwheel"), x=0, y=0, z=26.55, rx=0, ry=0, rz=0),
    )


def handwheel(
    name,
    thickness=12.28,
    rim_d=51.98,
    hub_d=19.54,
    bore_d=4.2,
    rear=-13.92,
    web_back=-6.62,
    web_front=-3.09,
    hub_end=2.49,
    stem_end=8.99,
    end=14.07,
    recess_d=43.3,
    back_d=40.68,
    stem_d=11.25,
    drive_w=8.3,
    drive_h=7.58,
    scallop_d=26,
    scallop_radius=37.2,
    edge_r=1,
):
    front = rear + thickness + 2 * edge_r
    profile = s3d.poly(
        [
            (0, web_back),
            (back_d / 2, web_back),
            (recess_d / 2, rear),
            (rim_d / 2, rear),
            (rim_d / 2, front),
            (recess_d / 2, front),
            (recess_d / 2, web_front),
            (hub_d / 2, web_front),
            (hub_d / 2, hub_end),
            (stem_d / 2, hub_end),
            (stem_d / 2, stem_end),
            (0, stem_end),
        ]
    )
    wheel = s3d.revolve(name, profile)
    wheel = turned_rounds(wheel, edge_r)
    wheel = scallops(wheel, scallop_d, scallop_radius)
    drive = s3d.at(s3d.extrude("drive", s3d.rect(drive_h, drive_w), end - stem_end), z=stem_end)
    wheel = s3d.join(wheel, drive)
    wheel = axial_bore(wheel, bore_d)
    return s3d.at(wheel, ry=90)


def turned_rounds(wheel, radius):
    return s3d.fillet(wheel, radius)


def scallops(wheel, diameter, radius):
    return s3d.hole(wheel, diameter, on=s3d.ring(8, radius))


def axial_bore(wheel, diameter):
    return s3d.hole(wheel, diameter)
