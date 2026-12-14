import math

import sand3d as s3d


def insulator_alone():
    b0 = insulator_body()
    return s3d.assembly("insulator_alone", b0)


def insulator_body():
    return s3d.group(
        "insulator_body",
        s3d.transform(insulator("insulator"), x=0, y=0, z=2.25, rx=0, ry=0, rz=0),
    )


def insulator(
    name,
    w=12,
    d=20.85,
    h=4.5,
    wall=0.2,
    recess_length=9,
    terminal_length=2.2,
    terminal_width=0.6,
    terminal_pitch=2,
    outer_pitch=7,
):
    body = s3d.at(
        s3d.extrude(name, s3d.rect(w, d - terminal_length), h, both=True), y=-terminal_length / 2
    )
    body = opening(body, w - 2 * wall, recess_length, h / 2 - wall, -d / 2, -h / 2 + wall)
    body = terminals(
        body,
        terminal_width,
        terminal_length,
        wall,
        terminal_pitch,
        (d / 2 - terminal_length),
        -wall * 2.5,
    )
    body = terminals(
        body, terminal_width, wall, wall, outer_pitch, (d / 2 - terminal_length), -wall * 2.5
    )
    return body


def opening(body, width, length, height, start, bottom):
    tool = s3d.at(
        s3d.extrude("opening", s3d.rect(width, length), height), y=start + length / 2, z=bottom
    )
    return s3d.cut(body, tool)


def terminals(body, width, length, thickness, pitch, start, height):
    tab = s3d.extrude("terminal", s3d.rect(width, length), thickness, both=True)
    tabs = s3d.at(tab, on=s3d.grid(2, 1, pitch), y=start + length / 2, z=height)
    return s3d.join(body, tabs)
