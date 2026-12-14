import math

import sand3d as s3d


def spoked_wheel_alone():
    b0 = spoked_wheel_body()
    return s3d.assembly("spoked_wheel_alone", b0)


def spoked_wheel_body():
    return s3d.group(
        "spoked_wheel_body",
        s3d.transform(spoked_wheel("spoked_wheel"), x=0, y=0, z=21.11, rx=0, ry=0, rz=0),
    )


def spoked_wheel(
    name,
    d=39,
    width=20,
    rim_bore=35,
    inner_d=28.5,
    inner_bore=24.5,
    hub_d=5.5,
    nose_d=6.5,
    bore_d=4,
    spoke_width=2.4,
):
    back = -width / 2
    wall = (d - rim_bore) / 2
    web_front = wall / 4
    rim_front = width / 2 - bore_d
    profile = s3d.poly(
        [
            (d / 2, rim_front),
            (d / 2, back + wall / 2),
            s3d.arc(center=(d / 2 - wall / 2, back + wall / 2), r=wall / 2, start=0, end=-90),
            (inner_d / 2, back),
            s3d.arc(center=(inner_d / 2, back + wall), r=wall, start=-90, end=-180),
            (inner_bore / 2, web_front),
            (inner_d / 2, web_front),
            (inner_d / 2, back + wall),
            (rim_bore / 2, back + wall),
            (rim_bore / 2, rim_front),
        ]
    )
    wheel = s3d.revolve(name, profile)
    wheel = add_spokes(wheel, inner_bore / 2, spoke_width, wall / 2)
    rear_start = back + wall + wall / 4
    hub = s3d.at(s3d.cylinder("hub", hub_d, web_front - rear_start), z=rear_start)
    collar = s3d.at(s3d.cylinder("collar", nose_d + wall * 1.5, wall / 4), z=web_front)
    nose = s3d.at(s3d.cylinder("nose", nose_d, width / 2 - wall / 2), z=wall / 2)
    wheel = s3d.join(wheel, hub, collar, nose)
    wheel = blind_bore(wheel, bore_d, width / 2, 7.7)
    return s3d.at(wheel, rx=-90)


def add_spokes(ob, radius, w, thickness):
    spoke = s3d.at(s3d.extrude("spoke", s3d.rect(w, radius), thickness, both=True), y=radius / 2)
    return s3d.join(ob, s3d.at(spoke, on=s3d.ring(6, 0)))


def blind_bore(ob, d, front, depth):
    return s3d.hole(ob, d, depth=depth, on=s3d.Frame((0, 0, front)))
