import math

import sand3d as s3d


def tool_mount_cover_alone():
    b0 = tool_mount_cover_body()
    return s3d.assembly("tool_mount_cover_alone", b0)


def tool_mount_cover_body():
    return s3d.group(
        "tool_mount_cover_body",
        s3d.transform(tool_mount_cover("tool_mount_cover"), x=0, y=0, z=16.25, rx=0, ry=0, rz=0),
    )


def tool_mount_cover(
    name, w=91.89, d=71.77, h=32.51, diameter=70, floor=2.38, bore_d=11, mount_d=5.5
):
    cx = -10.06
    bottom = -h / 2
    body = s3d.at(s3d.extrude(name, s3d.circle(diameter), h, both=True), x=cx)
    lug = s3d.extrude(
        "mounting_lug",
        s3d.poly(
            [
                (cx + 26, 23),
                (25.94, 10),
                (25.94, -10.25),
                (w / 2, -10.25),
                (w / 2, -21.25),
                (25.94, -21.25),
                (cx + 22, -28),
            ]
        ),
        h,
        both=True,
    )
    s3d.join(body, lug)
    cup_cavity(body, cx, bottom + floor, h / 2)
    floor_bores(body, cx, bore_d)
    mount_bores(body, w / 2 - 10, -21.25, mount_d)
    return body


def cup_cavity(ob, cx, floor_z, top_z):
    radius = 2.5
    base_r = 28.675
    profile = s3d.poly(
        [
            (0, floor_z),
            (base_r, floor_z),
            s3d.arc(center=(base_r, floor_z + radius), r=radius, start=-90, end=0),
            (32.775, top_z - 1.5),
            (34.42, top_z),
            (34.42, top_z + 1),
            (0, top_z + 1),
        ]
    )
    tool = s3d.at(s3d.revolve("drafted_inside", profile), x=cx)
    return s3d.cut(ob, tool)


def floor_bores(ob, cx, diameter):
    frame = s3d.bbox(ob, "+Z").move(x=cx)
    s3d.hole(ob, diameter, on=s3d.ring(3, 17.5, start=90, on=frame))
    return s3d.hole(ob, diameter, on=frame)


def mount_bores(ob, x, y, diameter):
    frame = s3d.Frame((x, y, -1.25), normal=(0, -1, 0))
    return s3d.hole(ob, diameter, depth=11, on=s3d.grid(1, 2, 0, 15, on=frame))
