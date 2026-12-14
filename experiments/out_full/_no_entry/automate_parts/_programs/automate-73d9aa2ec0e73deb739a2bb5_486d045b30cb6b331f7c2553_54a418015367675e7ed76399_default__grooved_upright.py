import math

import sand3d as s3d


def grooved_upright_alone():
    b0 = grooved_upright_body()
    return s3d.assembly("grooved_upright_alone", b0)


def grooved_upright_body():
    return s3d.group(
        "grooved_upright_body",
        s3d.transform(grooved_upright("grooved_upright"), x=0, y=0, z=1525, rx=0, ry=0, rz=0),
    )


def grooved_upright(name, width=24, depth=350, height=3050):
    plate = s3d.extrude(name, s3d.rect(width, depth), height, both=True)
    band_h = height / 100
    tool = s3d.extrude("groove", s3d.rect(width / 2, depth), band_h, both=True)
    for_tool_1 = s3d.at(s3d.copy(tool), x=width / 4, z=-height * 0.34)
    for_tool_2 = s3d.at(s3d.copy(tool), x=width / 4, z=-height * 0.28)
    for_tool_3 = s3d.at(s3d.copy(tool), x=width / 4, z=-height * 0.22)
    for_tool_4 = s3d.at(s3d.copy(tool), x=width / 4, z=-height * 0.16)
    s3d.cut(plate, for_tool_1, for_tool_2, for_tool_3, for_tool_4)
    return plate
