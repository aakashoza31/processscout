import math

import sand3d as s3d


def curved_link_alone():
    b0 = curved_link_body()
    return s3d.assembly("curved_link_alone", b0)


def curved_link_body():
    return s3d.group(
        "curved_link_body",
        s3d.transform(curved_link("curved_link"), x=0, y=0, z=11.75, rx=0, ry=0, rz=0),
    )


def curved_link(
    name,
    length=40.88,
    thickness=6.35,
    height=23.5,
    outer_d=23.55,
    bore_d=12.7,
    center_x=9.1,
    end_x=-14.09,
    center_z=0.03,
    lip_angle=110,
    cut_angle=10,
):
    radius = outer_d / 2
    inner_r = bore_d / 2
    body = s3d.extrude(name, s3d.circle(outer_d), thickness, both=True)
    body = s3d.at(body, x=center_x)
    body = jaw_opening(body, center_x, radius, inner_r, thickness, lip_angle, cut_angle)
    end = s3d.at(s3d.extrude("end", s3d.circle(bore_d), thickness, both=True), x=end_x)
    bridge_end = center_x - math.sqrt(radius**2 - (thickness / 2) ** 2)
    bridge = s3d.at(
        s3d.extrude("bridge", s3d.rect(bridge_end - end_x, thickness), thickness, both=True),
        x=(bridge_end + end_x) / 2,
    )
    body = s3d.join(body, end, bridge)
    return s3d.at(body, rx=90, z=center_z)


def jaw_opening(body, cx, radius, inner_r, thickness, lip_angle, cut_angle):
    body = s3d.hole(body, inner_r * 2, on=(cx, 0))
    a = math.radians(lip_angle)
    slope = math.tan(math.radians(cut_angle))
    ix = cx + inner_r * math.cos(a)
    iz = inner_r * math.sin(a)
    high = radius * 2
    right = cx + radius * 2
    profile = s3d.poly(
        [
            (ix, iz),
            (ix + (high - iz) * slope, high),
            (right, high),
            (right, -thickness / 2),
            (cx, -thickness / 2),
            (cx, 0),
        ]
    )
    tool = s3d.extrude("jaw opening", profile, thickness * 2, both=True)
    return s3d.cut(body, tool)
