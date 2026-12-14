import math

import sand3d as s3d


def guide_cap_alone():
    b0 = guide_cap_body()
    return s3d.assembly("guide_cap_alone", b0)


def guide_cap_body():
    return s3d.group(
        "guide_cap_body",
        s3d.transform(guide_cap("guide_cap"), x=0, y=0, z=2.5, rx=0, ry=0, rz=0),
    )


def guide_cap(
    name, width=15, depth=15, height=5, bore_d=5, channel_width=4.5, channel_depth=1.5, draft=30
):
    corner = width / (2 + math.sqrt(2))
    cap = s3d.extrude(name, s3d.rect(width, depth, chamfer=corner), height, both=True)
    s3d.hole(cap, bore_d, on=cap.face("top"))
    underside_channel(cap, channel_width, depth, channel_depth, height, draft)
    return cap


def underside_channel(cap, width, length, depth, height, draft):
    spread = 2 * depth * math.tan(math.radians(draft))
    tool = s3d.extrude("channel", s3d.rect(width + spread, length + 2 * spread), depth, taper=draft)
    tool = s3d.at(tool, z=-height / 2)
    s3d.cut(cap, tool)
