import math

import sand3d as s3d


def hinge_link_alone():
    b0 = hinge_link_body()
    return s3d.assembly("hinge_link_alone", b0)


def hinge_link_body():
    return s3d.group(
        "hinge_link_body",
        s3d.transform(hinge_link("hinge_link"), x=0, y=0, z=9.89, rx=0, ry=0, rz=0),
    )


def hinge_link(
    name,
    w=14,
    length=40.18,
    h=19.78,
    edge_r=0.5,
    slope=20,
    bore_d=4.5,
    recess_d=11,
    pitch=26,
    end_offset=7,
    ledge=4,
    step=9,
):
    low = -h / 2
    top = h / 2
    outline = s3d.poly(
        [
            (-length / 2, low),
            (length / 2, low),
            (length / 2, top - length * math.tan(math.radians(slope))),
            (-length / 2, top),
        ]
    )
    body = s3d.at(s3d.extrude(name, outline, w, both=True), rx=90, rz=90)
    body = s3d.fillet(body, edge_r)
    center_y = -length / 2 + end_offset + pitch / 2
    body = drill_link(body, bore_d, recess_d, pitch, center_y, low, top, ledge, step)
    return body


def drill_link(body, bore_d, recess_d, pitch, center_y, low, top, ledge, step):
    frames = s3d.grid(1, 2, 0, pitch, on=s3d.Frame((0, center_y, top)))
    s3d.hole(body, bore_d, on=frames)
    s3d.hole(
        body,
        recess_d,
        depth=top - (low + ledge + step),
        on=s3d.Frame((0, center_y - pitch / 2, top)),
    )
    s3d.hole(
        body, recess_d, depth=top - (low + ledge), on=s3d.Frame((0, center_y + pitch / 2, top))
    )
    return body
