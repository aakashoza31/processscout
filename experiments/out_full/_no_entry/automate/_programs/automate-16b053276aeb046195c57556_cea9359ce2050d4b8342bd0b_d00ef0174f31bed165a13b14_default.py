import math
import sand3d as s3d


def arc_linkage():
    fixed_links = fixed_links_body()
    rotating_link = link(fixed_links, "rotating_link", x=23.41, y=14.05, z=11.85, rx=-90)
    return s3d.assembly("arc_linkage", fixed_links, rotating_link)


def link(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rotating_link = s3d.at(rotating_link_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", rotating_link, frame, kind="continuous")
    return rotating_link


def fixed_links_body():
    curved_link_1 = s3d.transform(curved_link("curved_link_1"), x=-37.51, y=-14.14, z=31.98)
    curved_link_2 = s3d.transform(curved_link("curved_link_2"), x=-0.95, y=8.25, z=33.91)
    curved_link_3 = s3d.transform(curved_link("curved_link_3"), x=14.31, y=14.05, z=11.82)
    return s3d.group("fixed_links", curved_link_1, curved_link_2, curved_link_3)


def rotating_link_body(name):
    piece = s3d.transform(curved_link(f"{name}_piece"), x=14.09, y=-0.07, z=0, rx=90, ry=0, rz=-0.4)
    return s3d.group(name, piece)


def curved_link(
    name,
    length=40.88,
    thickness=6.35,
    outer_d=23.55,
    bore_d=12.7,
    center_x=9.1,
    center_z=0.03,
    lip_angle=110,
    cut_angle=10,
):
    radius = outer_d / 2
    inner_r = bore_d / 2
    end_x = -length / 2 + inner_r
    body = s3d.extrude(name, s3d.circle(outer_d), thickness, both=True)
    body = s3d.at(body, x=center_x)
    body = jaw_opening(body, center_x, radius, inner_r, thickness, lip_angle, cut_angle)
    end = s3d.at(s3d.extrude("end", s3d.circle(bore_d), thickness, both=True), x=end_x)
    bridge_end = center_x - math.sqrt(radius**2 - (thickness / 2) ** 2)
    bridge = s3d.at(
        s3d.extrude("bridge", s3d.rect(bridge_end - end_x, thickness), thickness, both=True), x=(bridge_end + end_x) / 2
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
