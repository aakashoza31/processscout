import math

import sand3d as s3d


def sink_basin_alone():
    b0 = sink_basin_body()
    return s3d.assembly("sink_basin_alone", b0)


def sink_basin_body():
    return s3d.group(
        "sink_basin_body",
        s3d.transform(sink_basin("sink_basin"), x=0, y=0, z=28.57, rx=0, ry=0, rz=0),
    )


def sink_basin(
    name, w=113.12, d=65.11, h=57.15, wall=5.08, floor=6.35, radius=19.05, straight=7.81
):
    front_depth = 2 * radius + straight
    center_y = -d / 2 + front_depth / 2
    front = s3d.extrude(name, s3d.rect(w, front_depth, r=radius), h, both=True)
    front = s3d.at(front, y=center_y)
    back_depth = d - front_depth / 2
    back = s3d.extrude("back", s3d.rect(w - 2 * radius, back_depth), h, both=True)
    back = s3d.at(back, y=d / 2 - back_depth / 2)
    basin = s3d.join(front, back)
    return basin_pocket(
        basin,
        w - 2 * wall,
        front_depth - 2 * wall,
        radius - wall,
        h - floor,
        center_y,
        -h / 2 + floor,
        wall,
    )


def basin_pocket(ob, width, depth, radius, height, y, z, floor_radius):
    tool = s3d.extrude("cavity", s3d.rect(width, depth, r=radius), height)
    tool = s3d.fillet(tool, floor_radius, edges="bottom")
    tool = s3d.at(tool, y=y, z=z)
    return s3d.cut(ob, tool)
