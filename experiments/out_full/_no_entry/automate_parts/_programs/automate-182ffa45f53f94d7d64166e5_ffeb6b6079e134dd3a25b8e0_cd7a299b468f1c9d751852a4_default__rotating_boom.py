import math

import sand3d as s3d


def rotating_boom_alone():
    b0 = rotating_boom_body()
    return s3d.assembly("rotating_boom_alone", b0)


def rotating_boom_body():
    return s3d.group(
        "rotating_boom_body",
        s3d.transform(rotating_boom("rotating_boom"), x=0, y=0, z=2250, rx=0, ry=0, rz=0),
    )


def rotating_boom(
    name,
    width=3000,
    length=43200,
    height=4500,
    end_length=4000,
    relief=100,
    bore_d=2000,
    bore_y=8400,
):
    beam_depth = height * 2 / 3
    drop = height - beam_depth
    beam = s3d.at(s3d.extrude(name, s3d.rect(width, length), beam_depth, both=True), z=drop / 2)
    heel = s3d.at(
        s3d.extrude("end_drop", s3d.rect(width, end_length), drop, both=True),
        y=(length - end_length) / 2,
        z=-(height - drop) / 2,
    )
    beam = s3d.join(beam, heel)
    beam = underside_relief(
        beam, length - end_length, relief, -end_length / 2, height / 2 - beam_depth
    )
    return pivot_bore(beam, bore_d, bore_y, height / 2, beam_depth)


def underside_relief(beam, length, size, y, bottom):
    tool = s3d.at(s3d.extrude("relief", s3d.rect(size, length), size), y=y, z=bottom)
    return s3d.cut(beam, tool)


def pivot_bore(beam, diameter, y, top, depth):
    return s3d.hole(beam, diameter, depth=depth, on=s3d.Frame((0, y, top)))
