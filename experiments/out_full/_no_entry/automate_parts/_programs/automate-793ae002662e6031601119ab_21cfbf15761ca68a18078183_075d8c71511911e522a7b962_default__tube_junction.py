import math

import sand3d as s3d


def tube_junction_alone():
    b0 = tube_junction_body()
    return s3d.assembly("tube_junction_alone", b0)


def tube_junction_body():
    return s3d.group(
        "tube_junction_body",
        s3d.transform(tube_junction("tube_junction"), x=0, y=0, z=31.75, rx=0, ry=0, rz=0),
    )


def tube_junction(
    name, w=48.66, d=47.06, h=63.5, bore=22.33, flat=29.94, cx=7.42, cy=8.22, bevel=1.27
):
    radius = flat / math.sqrt(3)
    body = s3d.at(s3d.extrude(name, s3d.polygon(6, radius * 2), h, both=True), x=cx, y=cy)
    xarm = s3d.at(
        s3d.extrude("x_socket", s3d.polygon(6, radius * 2), w / 2 + cx), ry=90, x=-w / 2, y=cy
    )
    yarm = s3d.at(
        s3d.extrude("y_socket", s3d.polygon(6, radius * 2), d / 2 + cy), rx=90, x=cx, y=cy
    )
    body = s3d.join(body, xarm, yarm)
    body = socket_bores(body, bore, cx, cy, h, w, d, bevel)
    return body


def socket_bores(body, diameter, x, y, height, width, depth, bevel):
    s3d.hole(body, diameter, on=s3d.Frame((x, y, height / 2)), csk=(diameter + bevel * 2, 90))
    s3d.hole(
        body,
        diameter,
        on=s3d.Frame((x, y, -height / 2), (0, 0, -1)),
        depth=bevel,
        csk=(diameter + bevel * 2, 90),
    )
    s3d.hole(
        body,
        diameter,
        on=s3d.Frame((-width / 2, y, 0), (-1, 0, 0)),
        depth=width / 2 + x,
        csk=(diameter + bevel * 2, 90),
    )
    s3d.hole(
        body,
        diameter,
        on=s3d.Frame((x, -depth / 2, 0), (0, -1, 0)),
        depth=depth / 2 + y,
        csk=(diameter + bevel * 2, 90),
    )
    return body
