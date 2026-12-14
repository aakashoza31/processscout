import math

import sand3d as s3d


def pump_handle_alone():
    b0 = pump_handle_body()
    return s3d.assembly("pump_handle_alone", b0)


def pump_handle_body():
    return s3d.group(
        "pump_handle_body",
        s3d.transform(pump_handle("pump_handle"), x=0, y=0, z=9.53, rx=0, ry=0, rz=0),
    )


def pump_handle(
    name, large_d=25.4, small_d=15.88, spacing=42.86, thick=19.05, wall=3.175, edge_r=0.51
):
    large_y = -18.85
    small_y = large_y + spacing
    a = math.degrees(math.asin((large_d - small_d) / (2 * spacing)))
    ca = math.cos(math.radians(a))
    sa = math.sin(math.radians(a))
    outline = s3d.poly(
        [
            (large_d / 2 * ca, large_y + large_d / 2 * sa),
            (small_d / 2 * ca, small_y + small_d / 2 * sa),
            s3d.arc(center=(0, small_y), r=small_d / 2, start=a, end=180 - a),
            (-large_d / 2 * ca, large_y + large_d / 2 * sa),
            s3d.arc(center=(0, large_y), r=large_d / 2, start=180 - a, end=360 + a),
        ]
    )
    body = s3d.extrude(name, outline, thick, both=True)
    body = s3d.fillet(body, edge_r, edges="top")
    body = end_bores(body, large_d - 2 * wall, small_d - 2 * wall, large_y, small_y)
    body = underside_relief(body, large_d / 2, small_d / 2, large_y, small_y, thick, wall, a)
    return body


def end_bores(body, large_bore, small_bore, large_y, small_y):
    body = s3d.hole(body, large_bore, on=(0, large_y))
    return s3d.hole(body, small_bore, on=(0, small_y))


def underside_relief(body, lower_r, upper_r, large_y, small_y, thick, wall, side_angle):
    low_angle = side_angle + math.degrees(math.acos((lower_r - wall) / lower_r))
    high_angle = side_angle - math.degrees(math.acos((upper_r - wall) / upper_r))
    lx = lower_r * math.cos(math.radians(low_angle))
    ly = large_y + lower_r * math.sin(math.radians(low_angle))
    ux = upper_r * math.cos(math.radians(high_angle))
    uy = small_y + upper_r * math.sin(math.radians(high_angle))
    profile = s3d.poly(
        [
            (lx, ly),
            (ux, uy),
            s3d.arc(center=(0, small_y), r=upper_r, start=high_angle, end=-180 - high_angle),
            (-lx, ly),
            s3d.arc(center=(0, large_y), r=lower_r, start=180 - low_angle, end=low_angle),
        ],
        fillet=wall / 2,
    )
    tool = s3d.at(s3d.extrude("relief", profile, thick - wall), z=-thick / 2)
    tool = s3d.fillet(tool, wall / 2, edges="top")
    return s3d.cut(body, tool)
