import math

import sand3d as s3d


def hex_pipe_cap_alone():
    b0 = hex_pipe_cap_body()
    return s3d.assembly("hex_pipe_cap_alone", b0)


def hex_pipe_cap_body():
    return s3d.group(
        "hex_pipe_cap_body",
        s3d.transform(hex_pipe_cap("hex_pipe_cap"), x=0, y=0, z=9.56, rx=0, ry=0, rz=0),
    )


def hex_pipe_cap(
    name,
    across=23.76,
    height=18.8,
    bore_d=14.29,
    socket_d=16.5,
    mouth_d=17.85,
    socket_depth=10.36,
    drill_land=1.61,
    pitch=1.411,
    taper=1.78,
):
    body = s3d.at(s3d.extrude(name, s3d.polygon(6, across), height), rz=90)
    body = turn_ends(body, across, height)
    body = drill_socket(
        body, bore_d, socket_d, mouth_d, height - socket_depth, height, drill_land, pitch, taper
    )
    return s3d.transform(body, z=-height / 2)


def turn_ends(body, across, height):
    flat = across * math.cos(math.radians(30))
    rise = (across - flat) / 2 / math.tan(math.radians(60))
    limit = s3d.revolve(
        "turned_ends",
        s3d.poly(
            [
                (0, 0),
                (flat / 2, 0),
                (across / 2, rise),
                (across / 2, height - rise),
                (flat / 2, height),
                (0, height),
            ]
        ),
    )
    return s3d.intersect(body, limit)


def drill_socket(body, bore_d, socket_d, mouth_d, floor, height, drill_land, pitch, taper):
    body = s3d.hole(body, bore_d, on=s3d.bbox(body, "+Z"), depth=height - floor + drill_land)
    point_h = bore_d / 2 / math.tan(math.radians(118 / 2))
    point = s3d.at(s3d.cone("drill_point", 0, point_h, d2=bore_d), z=floor - drill_land - point_h)
    body = s3d.cut(body, point)
    depth = height - floor
    growth = 2 * depth * math.tan(math.radians(taper))
    thread_tool = s3d.at(s3d.thread("female_thread", socket_d + growth / 2, depth, pitch), z=floor)
    body = s3d.cut(body, thread_tool)
    crest_flat = pitch / 8
    minor_d = socket_d - pitch + crest_flat
    core = s3d.at(s3d.cone("minor_taper", minor_d, depth, d2=minor_d + growth), z=floor)
    body = s3d.cut(body, core)
    entry_d = mouth_d - 2
    entry_h = (mouth_d - entry_d) / 2
    entry = s3d.at(s3d.cone("entry", entry_d, entry_h, d2=mouth_d), z=height - entry_h)
    return s3d.cut(body, entry)
