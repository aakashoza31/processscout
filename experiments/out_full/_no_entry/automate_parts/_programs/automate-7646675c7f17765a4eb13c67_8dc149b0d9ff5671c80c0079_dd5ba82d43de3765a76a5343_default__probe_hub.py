import math

import sand3d as s3d


def probe_hub_alone():
    b0 = probe_hub_body()
    return s3d.assembly("probe_hub_alone", b0)


def probe_hub_body():
    return s3d.group(
        "probe_hub_body",
        s3d.transform(probe_hub("probe_hub"), x=0, y=0, z=7.66, rx=0, ry=0, rz=0),
    )


def probe_hub(name, size=15.32, bore_d=2.26):
    body = s3d.extrude(name, s3d.rect(size, size), size, both=True)
    point_h = bore_d / (2 * math.tan(math.radians(59)))
    straight = size - 2 * point_h
    drill_x = s3d.at(s3d.extrude("x_drill", s3d.circle(bore_d), straight, both=True), ry=90)
    drill_y = s3d.at(s3d.extrude("y_drill", s3d.circle(bore_d), straight, both=True), rx=90)
    drill_z = s3d.extrude("z_drill", s3d.circle(bore_d), straight, both=True)
    x_tip = s3d.at(s3d.cone("x_point", bore_d, point_h), ry=90)
    y_tip = s3d.at(s3d.cone("y_point", bore_d, point_h), rx=90)
    z_tip = s3d.cone("z_point", bore_d, point_h)
    tools = [drill_x, drill_y, drill_z]
    for tool in (x_tip, y_tip, z_tip):
        tools.extend(
            (
                s3d.at(s3d.copy(tool), z=size / 2 - point_h),
                s3d.at(s3d.copy(tool), z=-size / 2, rx=180),
            )
        )
    s3d.cut(body, *tools)
    return body
