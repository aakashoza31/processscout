import math

import sand3d as s3d


def tool_rest_alone():
    b0 = tool_rest_body()
    return s3d.assembly("tool_rest_alone", b0)


def tool_rest_body():
    return s3d.group(
        "tool_rest_body",
        s3d.transform(tool_rest("tool_rest"), x=0, y=0, z=38.1, rx=0, ry=0, rz=0),
    )


def tool_rest(name, length=558.8, width=101.6, height=76.2):
    thickness = height - width / 4
    bottom = -height / 2 + width / 4
    bar = s3d.at(s3d.extrude(name, s3d.rect(length, width), thickness), z=bottom)
    end_notches(bar, length, width / 2, thickness, bottom)
    point = s3d.at(s3d.cone("point", 0, width / 4, d2=width / 2), z=-height / 2)
    return s3d.join(bar, point)


def end_notches(bar, length, size, thickness, bottom):
    tool = s3d.at(s3d.box("end notch", size, size, thickness), x=(length - size) / 2, z=bottom)
    opposite = s3d.transform(s3d.copy(tool), mirror="x")
    return s3d.cut(bar, tool, opposite)
