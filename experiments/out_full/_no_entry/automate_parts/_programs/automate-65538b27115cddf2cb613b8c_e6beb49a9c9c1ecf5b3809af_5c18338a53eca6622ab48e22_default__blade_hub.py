import math

import sand3d as s3d


def blade_hub_alone():
    b0 = blade_hub_body()
    return s3d.assembly("blade_hub_alone", b0)


def blade_hub_body():
    return s3d.group(
        "blade_hub_body",
        s3d.transform(blade_hub("blade_hub"), x=0, y=0, z=15, rx=0, ry=0, rz=0),
    )


def blade_hub(
    name, across_corners=40, h=30, bore_d=3.75, floor=2, groove_width=10, groove_offset=0.5
):
    flat = across_corners * math.sqrt(3) / 2
    hub = s3d.extrude(name, s3d.polygon(6, across_corners), h, both=True)
    hub = blind_bore(hub, bore_d, h, floor)
    return dovetails(hub, flat, h, floor, groove_width, groove_offset)


def blind_bore(ob, diameter, height, cap):
    return s3d.hole(
        ob, diameter, depth=height - cap, on=s3d.Frame((0, 0, -height / 2), normal=(0, 0, -1))
    )


def dovetails(ob, flat, height, floor, width, offset):
    depth = floor * math.sqrt(3)
    inner = flat / 2 - depth
    outer = flat / 2
    profile = s3d.poly(
        [
            (offset - width / 2, inner),
            (offset + width / 2, inner),
            (offset + width / 2 - floor, outer),
            (offset - width / 2 + floor, outer),
        ]
    )
    tool = s3d.extrude("dovetail", profile, height - floor)
    tool = s3d.at(tool, on=s3d.ring(3, 0), z=-height / 2 + floor)
    return s3d.cut(ob, tool)
