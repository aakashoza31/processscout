import math

import sand3d as s3d


def universal_cuvette_holder_alone():
    b0 = universal_cuvette_holder_body()
    return s3d.assembly("universal_cuvette_holder_alone", b0)


def universal_cuvette_holder_body():
    return s3d.group(
        "universal_cuvette_holder_body",
        s3d.transform(
            universal_cuvette_holder("universal_cuvette_holder"),
            x=0,
            y=0,
            z=15.88,
            rx=0,
            ry=0,
            rz=0,
        ),
    )


def universal_cuvette_holder(
    name,
    width=31.75,
    length=84.38,
    height=31.75,
    wall=3.18,
    floor=6.69,
    web=1.59,
    slit=2.54,
    socket=13.27,
):
    end = length / 2
    front = end - 20.88
    cavity_start = front + web
    cavity_end = cavity_start + socket
    rear_gap = cavity_end + web
    body = s3d.extrude(name, s3d.rect(width, length), height, both=True)
    channel = s3d.extrude("channel", s3d.rect(width - 2 * wall, length), height - floor, both=True)
    s3d.cut(body, s3d.at(channel, y=front - length / 2, z=floor / 2))
    open_socket(body, socket, cavity_start, cavity_end, height, floor)
    window = s3d.extrude("side_window", s3d.rect(width - wall, socket), socket, both=True)
    s3d.cut(body, s3d.at(window, x=-wall / 2, y=(cavity_start + cavity_end) / 2))
    gap = s3d.extrude("rear_gap", s3d.rect(width - 2 * wall, web), height - floor, both=True)
    s3d.cut(body, s3d.at(gap, y=(cavity_end + rear_gap) / 2, z=floor / 2))
    split = s3d.extrude("split", s3d.rect(slit, end - front), height - floor, both=True)
    s3d.cut(body, s3d.at(split, y=(end + front) / 2, z=floor / 2))
    return body


def open_socket(body, size, start, end, height, floor):
    return s3d.pocket(
        body,
        s3d.rect(size, end - start),
        depth=height - floor,
        on=s3d.Frame((0, (start + end) / 2, height / 2)),
    )
