import math

import sand3d as s3d


def camera_lid_alone():
    b0 = camera_lid_body()
    return s3d.assembly("camera_lid_alone", b0)


def camera_lid_body():
    return s3d.group(
        "camera_lid_body",
        s3d.transform(camera_lid("camera_lid"), x=0, y=0, z=20.02, rx=0, ry=0, rz=0),
    )


def camera_lid(
    name,
    width=44.45,
    thickness=4.445,
    pitch=27.78,
    vent_pitch=3.81,
    vent_width=1.27,
    vent_length=19.05,
    bore=1.78,
    boss=4.32,
    post_length=6.35,
    hinge_d=7.62,
    hinge_length=5.08,
    centre_x=1.796,
    underside=-0.844,
):
    plate = s3d.extrude(name, s3d.rect(width, width), thickness)
    plate = vents(plate, vent_length, vent_width, vent_pitch, thickness)
    plate = mounting(plate, pitch, bore, boss, post_length, thickness)
    plate = rebates(plate, width, post_length / 2, vent_width)
    plate = hinge(plate, width, hinge_d, hinge_length, vent_width)
    plate = s3d.transform(plate, x=centre_x, z=underside)
    return s3d.transform(plate, ry=45)


def vents(plate, length, width, pitch, depth):
    return s3d.pocket(
        plate,
        s3d.rect(length, width),
        depth=depth,
        on=s3d.grid(1, 9, 0, pitch, on=plate.face("top")),
    )


def mounting(plate, pitch, bore, boss, length, thickness):
    frames = s3d.grid(2, 2, pitch, pitch)
    posts = s3d.at(s3d.cylinder("posts", boss, length), on=frames, z=-length * 1.5)
    flares = s3d.at(
        s3d.cone("flares", boss, length / 2, d2=boss + length), on=frames, z=-length / 2
    )
    plate = s3d.join(plate, posts, flares)
    return s3d.hole(
        plate,
        bore,
        on=s3d.grid(2, 2, pitch, pitch, on=plate.face("top")),
        cbore=(boss, thickness + length / 10),
    )


def rebates(plate, width, band, depth):
    tool = s3d.extrude("edge rebate", s3d.rect(width, band), depth)
    tools = s3d.at(tool, on=s3d.grid(1, 2, 0, width - band))
    plate = s3d.cut(plate, tools)
    end_tool = s3d.extrude("end rebate", s3d.rect(band, width), depth)
    return s3d.cut(plate, s3d.at(end_tool, on=s3d.grid(2, 1, width - band)))


def hinge(plate, width, diameter, length, wall):
    profile = s3d.poly(
        [(0, -diameter / 2), s3d.arc(center=(0, 0), r=diameter / 2, start=-90, end=90)]
    )
    pin = s3d.at(s3d.extrude("hinge", profile, length), ry=-90, x=-width / 2)
    plate = s3d.join(plate, pin)
    frame = s3d.Frame(origin=(-width / 2 + diameter, 0, 0), normal=(1, 0, 0))
    return s3d.hole(plate, diameter * 0.6, on=frame, depth=diameter + length - wall / 2)
