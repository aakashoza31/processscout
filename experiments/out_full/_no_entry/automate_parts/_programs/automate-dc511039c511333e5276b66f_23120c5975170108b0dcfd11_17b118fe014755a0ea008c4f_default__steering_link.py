import math

import sand3d as s3d


def steering_link_alone():
    b0 = steering_link_body()
    return s3d.assembly("steering_link_alone", b0)


def steering_link_body():
    return s3d.group(
        "steering_link_body",
        s3d.transform(steering_link("steering_link"), x=0, y=0, z=1.5, rx=0, ry=0, rz=0),
    )


def steering_link(
    name,
    w=73,
    d=64.34,
    t=3,
    hole_d=3.2,
    hub_d=20,
    bore_d=10,
    hub_x=-5.1,
    hub_y=1.07,
    rim_r=31.4,
    tip_r=4,
    rail_x=26.5,
    notch_y=-14.93,
    ledge_y=-25.95,
    window_y=-7.93,
):
    tip_x = -21.09
    tip_y = d / 2 - tip_r
    outer = s3d.poly(
        [
            (-w / 2, hub_y),
            s3d.arc(center=(hub_x, hub_y), r=rim_r, start=180, end=150),
            (tip_x - tip_r * math.cos(math.radians(30)), tip_y + tip_r / 2),
            s3d.arc(center=(tip_x, tip_y), r=tip_r, start=150, end=60),
            (21.5, 8.2),
            (w / 2, -6.8),
            (w / 2, -24),
            (30.5, -d / 2),
            (30.5, ledge_y),
            (rail_x, ledge_y),
            (rail_x, notch_y),
            (-rail_x, notch_y),
            (-rail_x, ledge_y),
            (-30.5, ledge_y),
            (-30.5, -d / 2),
            (-w / 2, -24),
        ]
    )
    plate = s3d.extrude(name, outer, t, both=True)
    lightening_windows(plate, t, rail_x, window_y)
    hub = s3d.at(s3d.extrude("hub", s3d.circle(hub_d), t, both=True), x=hub_x, y=hub_y)
    s3d.join(plate, hub)
    link_bores(plate, hole_d, bore_d, hub_x, hub_y)
    return plate


def lightening_windows(ob, t, rail_x, base_y):
    s3d.pocket(
        ob,
        s3d.poly([(-rail_x, base_y), (-rail_x, 6.53), (-19, 19.52), (-4.23, 11), (-4.23, base_y)]),
        on=ob.face("top"),
    )
    s3d.pocket(
        ob,
        s3d.poly([(3.3, 6.64), (14.7, 0.06), (22.5, base_y), (-0.74, base_y), (-0.74, 6.64)]),
        on=ob.face("top"),
    )


def link_bores(ob, d, bore_d, x, y):
    s3d.hole(
        ob, d, on=[(7, 13.06), (-15.5, 26.06), (31.5, -21.94), (27.48, -2.51), (-31.5, -21.94)]
    )
    s3d.hole(ob, bore_d, on=(x, y))
