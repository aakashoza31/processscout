import math

import sand3d as s3d


def carrier_rack_alone():
    b0 = carrier_rack_body()
    return s3d.assembly("carrier_rack_alone", b0)


def carrier_rack_body():
    return s3d.group(
        "carrier_rack_body",
        s3d.transform(carrier_rack("carrier_rack"), x=0, y=0, z=125.39, rx=0, ry=0, rz=0),
    )


def carrier_rack(
    name,
    w=282.53,
    d=190.08,
    h=250.77,
    t=3.175,
    channel=38.1,
    rail_h=34.875,
    radius=193.675,
    branch_pitch=190.5,
    hole_d=17.4625,
):
    root_y = d / 2 - channel
    zfloor = h / 2 - rail_h
    right_x = w / 2 - channel
    rack = make_channel(name, w, channel, rail_h, t)
    rack = s3d.transform(rack, rz=90, y=d / 2 - channel / 2, z=zfloor)
    branch = make_channel("branch", d - channel + t, channel, rail_h, t)
    frames = s3d.grid(
        2,
        1,
        branch_pitch,
        on=s3d.Frame((right_x + channel / 2 - branch_pitch / 2, (-d / 2 + root_y + t) / 2, zfloor)),
    )
    branches = s3d.at(branch, on=frames)
    rack = s3d.join(rack, branches)
    trim = s3d.at(
        s3d.cylinder("end_radius", radius * 2, rail_h), x=radius - w / 2, y=d / 2 - t, z=zfloor
    )
    rack = s3d.intersect(rack, trim)
    post = s3d.extrude("post", s3d.rect(channel, channel), h - rail_h, both=True)
    post = s3d.pocket(post, s3d.rect(channel - 2 * t, channel - 2 * t), on=post.face("top"))
    post = s3d.at(post, x=right_x + channel / 2, y=d / 2 - channel / 2, z=-rail_h / 2)
    rack = s3d.join(rack, post)
    return drill_branches(rack, hole_d, t * 2, h / 2 - channel / 2 + t)


def make_channel(name, length, width, height, wall):
    beam = s3d.box(name, width, length, wall)
    flank = s3d.box("flank", wall, length, height - wall)
    flanks = s3d.at(flank, on=s3d.grid(2, 1, width - wall), z=wall)
    return s3d.join(beam, flanks)


def drill_branches(ob, diameter, y, z):
    return s3d.hole(ob, diameter, on=s3d.Frame((0, y, z), normal=(1, 0, 0)))
