import math

import sand3d as s3d


def rack_guide_alone():
    b0 = rack_guide_body()
    return s3d.assembly("rack_guide_alone", b0)


def rack_guide_body():
    return s3d.group(
        "rack_guide_body",
        s3d.transform(rack_guide("rack_guide"), x=0, y=0, z=7.5, rx=0, ry=0, rz=0),
    )


def rack_guide(
    name,
    length=100,
    width=35,
    height=15,
    wall=2.5,
    floor=4.5,
    track_width=4,
    track_pitch=18,
    track_depth=2,
    pin_d=3,
    pin_height=4,
):
    body = s3d.extrude(name, s3d.rect(length, width), height, both=True)
    s3d.pocket(
        body,
        s3d.rect(length - 2 * wall, width - 2 * wall),
        depth=height - floor,
        on=body.face("top"),
    )
    recessed_tracks(
        body, length - 2 * wall, track_width, track_pitch, track_depth, -height / 2 + floor
    )
    pin = s3d.at(s3d.cylinder("pin", pin_d, pin_height), z=-height / 2 + floor)
    return s3d.join(body, pin)


def recessed_tracks(body, length, width, pitch, depth, floor_z):
    frames = s3d.grid(1, 2, py=pitch, on=s3d.Frame((0, 0, floor_z)))
    s3d.pocket(body, s3d.rect(length, width), depth=depth, on=frames)
