import math

import sand3d as s3d


def handle_panel_alone():
    b0 = handle_panel_body()
    return s3d.assembly("handle_panel_alone", b0)


def handle_panel_body():
    return s3d.group(
        "handle_panel_body",
        s3d.transform(handle_panel("handle_panel"), x=0, y=0, z=171.45, rx=0, ry=0, rz=0),
    )


def handle_panel(
    name,
    width=342.9,
    thickness=39.77,
    height=342.9,
    panel_t=12.7,
    opening_w=101.6,
    opening_h=38.1,
    wall=6.35,
    inner_radius=19.05,
):
    back = -thickness / 2
    front = back + panel_t
    bottom = height / 2 - opening_w
    aperture_bottom = bottom + wall
    aperture_top = aperture_bottom + opening_h
    roof = aperture_top + panel_t
    panel = s3d.at(
        s3d.extrude(name, s3d.rect(width, height), panel_t, both=True), rx=90, y=back + panel_t / 2
    )
    s3d.pocket(
        panel,
        s3d.rect(opening_w, opening_h),
        on=s3d.bbox(panel, "+Y").move(y=(aperture_bottom + aperture_top) / 2),
    )
    scoop = scoop_shell(opening_w, front, bottom, roof, wall, inner_radius)
    return s3d.join(panel, scoop)


def scoop_shell(opening_w, front, bottom, roof, wall, radius):
    outer_r = radius + wall / 5
    outer_y = front + wall - wall / 5
    outer_z = bottom + outer_r
    outer = s3d.poly(
        [
            (front, bottom),
            (outer_y, bottom),
            s3d.arc(center=(outer_y, outer_z), r=outer_r, start=270, end=360),
            (outer_y + outer_r, roof),
            (front, roof),
        ]
    )
    frame = s3d.Frame(normal=(1, 0, 0), up=(0, 0, 1))
    scoop = s3d.extrude("scoop", outer, opening_w + 2 * wall, both=True, on=frame)
    inner_bottom = bottom + wall
    inner = s3d.poly(
        [
            (front - wall, inner_bottom),
            (front, inner_bottom),
            s3d.arc(center=(front, inner_bottom + radius), r=radius, start=270, end=360),
            (front + radius, roof - wall),
            (front - wall, roof - wall),
        ]
    )
    tool = s3d.extrude("cavity", inner, opening_w, both=True, on=frame)
    return s3d.cut(scoop, tool)
