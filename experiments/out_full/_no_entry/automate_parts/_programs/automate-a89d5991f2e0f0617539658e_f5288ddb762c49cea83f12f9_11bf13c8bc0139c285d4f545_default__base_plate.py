import math

import sand3d as s3d


def base_plate_alone():
    b0 = base_plate_body()
    return s3d.assembly("base_plate_alone", b0)


def base_plate_body():
    return s3d.group(
        "base_plate_body",
        s3d.transform(base_plate("base_plate"), x=0, y=0, z=12.5, rx=0, ry=0, rz=0),
    )


def base_plate(
    name,
    diameter=250,
    thickness=25,
    recess_d=246,
    web_t=2,
    web_z=0.5,
    hub_d=30,
    hub_bore=25,
    hub_depth=4,
    pilot_d=5,
    slot_length=28,
    slot_width=3.5,
    inner_radius=40,
    outer_radius=85,
):
    plate = s3d.extrude(name, s3d.circle(diameter), thickness, both=True)
    s3d.hole(plate, recess_d)
    web = s3d.at(s3d.extrude("web", s3d.circle(recess_d), web_t), z=web_z)
    s3d.hole(web, pilot_d)
    slots(web, slot_length, slot_width, inner_radius)
    slots(web, slot_length, slot_width, outer_radius)
    hub = s3d.at(s3d.extrude("hub", s3d.circle(hub_d), hub_depth), z=web_z - hub_depth)
    s3d.hole(hub, hub_bore)
    s3d.join(plate, web, hub)
    return plate


def slots(ob, length, width, radius):
    s3d.pocket(ob, s3d.slot(length, width), on=s3d.ring(4, radius, on=ob.face("top")))
