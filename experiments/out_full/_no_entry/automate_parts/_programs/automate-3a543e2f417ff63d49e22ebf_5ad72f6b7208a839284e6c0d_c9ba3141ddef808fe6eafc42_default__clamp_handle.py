import math

import sand3d as s3d


def clamp_handle_alone():
    b0 = clamp_handle_body()
    return s3d.assembly("clamp_handle_alone", b0)


def clamp_handle_body():
    return s3d.group(
        "clamp_handle_body",
        s3d.transform(clamp_handle("clamp_handle"), x=0, y=0, z=12.7, rx=0, ry=0, rz=0),
    )


def clamp_handle(
    name, w=31.75, total=97.79, h=25.4, radius=2.54, rod_d=3.17, shoulder_d=4.76, rod_length=61.66
):
    front = -total / 2 + 8.5 * radius
    back = -total / 2 + radius
    body = s3d.at(s3d.extrude(name, s3d.rect(w, front - back), h, both=True), y=(front + back) / 2)
    s3d.fillet(body, radius)
    rear_rim(body, w - 4 * radius, h - 4 * radius, rod_d, radius, back)
    stem = turned_stem(rod_d, shoulder_d, radius, front, total / 2, rod_length)
    return s3d.join(body, stem)


def rear_rim(body, width, height, wall, depth, back):
    rim = s3d.extrude("rear_rim", s3d.rect(width, height), depth)
    s3d.hole(rim, wall) if False else None
    s3d.pocket(rim, s3d.rect(width - 2 * wall, height - 2 * wall), on=rim.face("top"))
    s3d.at(rim, y=back, rx=90)
    s3d.join(body, rim)


def turned_stem(rod_d, shoulder_d, radius, front, tip, rod_length):
    rod_r = rod_d / 2
    shoulder_r = shoulder_d / 2
    transition = tip - rod_length
    arc_r = rod_r + radius
    angle = 360 - math.degrees(math.acos((shoulder_r - arc_r) / radius))
    shoulder_end = transition - radius * math.sqrt(1 - ((shoulder_r - arc_r) / radius) ** 2)
    profile = s3d.poly(
        [
            (0, front),
            (shoulder_r + radius, front),
            s3d.arc(center=(shoulder_r + radius, front + radius), r=radius, start=270, end=180),
            (shoulder_r, shoulder_end),
            s3d.arc(center=(arc_r, transition), r=radius, start=angle, end=180),
            (rod_r, tip),
            (0, tip),
        ]
    )
    return s3d.at(s3d.revolve("stem", profile), rx=-90)
