import math

import sand3d as s3d


def dragster_chassis_alone():
    b0 = dragster_chassis_body()
    return s3d.assembly("dragster_chassis_alone", b0)


def dragster_chassis_body():
    return s3d.group(
        "dragster_chassis_body",
        s3d.transform(dragster_chassis("dragster_chassis"), x=0, y=0, z=15, rx=0, ry=0, rz=0),
    )


def dragster_chassis(
    name,
    length=240,
    width=40,
    height=30,
    corner=5,
    window_start=-49.28,
    window_end=27.49,
    web_end=35.42,
    small_end=77.5,
    bore_end=-64.69,
    hole_x=89.65,
    hole_d=4.5,
    slope_drop=30,
):
    left = -length / 2 + 0.31
    right = left + length
    back = -width / 2
    front = width / 2
    outline = s3d.poly(
        [
            (left, front),
            (left, back + corner),
            s3d.arc(center=(left + corner, back + corner), r=corner, start=180, end=270),
            (right, back),
            (right, front - slope_drop),
        ]
    )
    body = s3d.extrude(name, outline, height, both=True)
    body = chassis_window(
        body, window_start, window_end, left, front, back, slope_drop / length, corner, height
    )
    body = chassis_window(
        body, web_end, small_end, left, front, back, slope_drop / length, corner, height
    )
    body = s3d.hole(body, hole_d, on=s3d.Frame((hole_x, back + corner, height / 2)), depth=height)
    body = s3d.hole(
        body, corner * 2, on=s3d.Frame((left, 0, 0.26), normal=(-1, 0, 0)), depth=bore_end - left
    )
    cap = s3d.at(s3d.sphere("bore end", corner * 2), x=bore_end, z=0.26 - corner)
    body = s3d.cut(body, cap)
    return body


def chassis_window(body, start, end, left, front, back, slope, wall, height):
    profile = s3d.poly(
        [
            (start, back + wall),
            (end, back + wall),
            (end, front - (end - left) * slope - wall),
            (start, front - (start - left) * slope - wall),
        ]
    )
    return s3d.pocket(body, profile, depth=height, on=s3d.Frame((0, 0, height / 2)))
