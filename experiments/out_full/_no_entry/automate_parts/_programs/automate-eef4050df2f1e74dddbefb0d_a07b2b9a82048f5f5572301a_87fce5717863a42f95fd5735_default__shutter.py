import math

import sand3d as s3d


def shutter_alone():
    b0 = shutter_body()
    return s3d.assembly("shutter_alone", b0)


def shutter_body():
    return s3d.group(
        "shutter_body",
        s3d.transform(shutter("shutter"), x=0, y=0, z=1.65, rx=0, ry=0, rz=0),
    )


def shutter(
    name,
    d=50,
    t=3.25,
    rim_r=3.25,
    pitch_r=19.2,
    bore_d=3.2,
    counter_d=6,
    counter_depth=0.5,
    channel_w=22.4,
    channel_depth=1.25,
    throat_d=6,
    mouth_d=19,
):
    bottom = -t / 2
    top = t / 2
    ledge = bottom + channel_depth
    profile = s3d.poly(
        [
            (throat_d / 2, bottom),
            (d / 2, bottom),
            s3d.arc(center=(d / 2 - rim_r, bottom), r=rim_r, start=0, end=90),
            (mouth_d / 2, top),
            (throat_d / 2, ledge),
        ]
    )
    body = s3d.revolve(name, profile)
    body = mount_holes(body, bore_d, counter_d, counter_depth, pitch_r, top)
    body = underside_channel(body, d, channel_w, channel_depth, bottom)
    return body


def mount_holes(body, bore_d, counter_d, counter_depth, pitch_r, top):
    frames = s3d.ring(3, pitch_r, start=90).move(z=top)
    return s3d.hole(body, bore_d, on=frames, cbore=(counter_d, counter_depth))


def underside_channel(body, d, width, depth, bottom):
    return s3d.pocket(
        body, s3d.rect(d * 2, width), depth=depth, on=s3d.Frame((0, 0, bottom), normal=(0, 0, -1))
    )
