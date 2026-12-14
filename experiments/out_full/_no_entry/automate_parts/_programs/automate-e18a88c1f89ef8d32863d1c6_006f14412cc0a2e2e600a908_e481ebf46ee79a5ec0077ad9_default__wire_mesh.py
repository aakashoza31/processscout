import math

import sand3d as s3d


def wire_mesh_alone():
    b0 = wire_mesh_body()
    return s3d.assembly("wire_mesh_alone", b0)


def wire_mesh_body():
    return s3d.group(
        "wire_mesh_body",
        s3d.transform(wire_mesh("wire_mesh"), x=0, y=0, z=2.58, rx=0, ry=0, rz=0),
    )


def wire_mesh(name, width=3660.19, depth=3657.6, thickness=5.15, wire_d=2.59, pitch=152.4):
    rows = mesh_rows(name + "_x", depth, wire_d, pitch, thickness, 24, False)
    columns = mesh_rows(name + "_y", depth, wire_d, pitch, thickness, 25, True)
    return s3d.join(rows, columns)


def mesh_rows(name, span, diameter, pitch, thickness, count, vertical):
    strands = []
    for index in range(count):
        coordinate = (index - (count - 1) / 2) * pitch
        steps = max(0, 7 - min(index, count - 1 - index))
        length = span - 2 * steps * pitch
        strand = s3d.extrude(name, s3d.circle(diameter), length, both=True)
        if vertical:
            strand = s3d.at(strand, rx=90, x=coordinate, z=(thickness - diameter) / 2)
        else:
            strand = s3d.at(
                strand,
                ry=90,
                y=coordinate + pitch / 2 - diameter / 2,
                z=-(thickness - diameter) / 2,
            )
        strands.append(strand)
    return s3d.join(strands[0], *strands[1:])
