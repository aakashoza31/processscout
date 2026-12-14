import math

import sand3d as s3d


def part_b_alone():
    b0 = part_b_body()
    return s3d.assembly("part_b_alone", b0)


def part_b_body():
    return s3d.group(
        "part_b_body",
        s3d.transform(part_b("part_b"), x=0, y=0, z=15, rx=0, ry=0, rz=0),
    )


def part_b(
    name,
    w=95,
    d=49.91,
    t=30,
    bore_d=40.5,
    hole_d=5.4,
    arc_d=150.02,
    hole_pitch=60,
    hole_depth=20,
    end_r=5,
    end_z=7.43,
    slope=0.7848,
):
    body = lens_blank(name, w, d, t, arc_d)
    body = underside(body, w, d, t, end_r, end_z, slope)
    s3d.hole(body, bore_d)
    s3d.hole(body, hole_d, on=s3d.grid(2, 1, hole_pitch, on=body.face("top")), depth=hole_depth)
    return body


def lens_blank(name, w, d, t, arc_d):
    shift = (arc_d - d) / 2
    body = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    circle_tool = s3d.at(s3d.extrude("arc", s3d.circle(arc_d), t, both=True), y=shift)
    s3d.intersect(body, circle_tool)
    circle_tool = s3d.at(s3d.extrude("arc", s3d.circle(arc_d), t, both=True), y=-shift)
    return s3d.intersect(body, circle_tool)


def underside(body, w, d, t, r, cz, slope):
    angle = math.degrees(math.atan(1 / slope))
    cx = w / 2 - r
    tx = cx + r * math.cos(math.radians(angle))
    tz = cz - r * math.sin(math.radians(angle))
    foot = tx - (tz + t / 2) / slope
    outline = s3d.poly(
        [
            (-w / 2, t / 2),
            (w / 2, t / 2),
            (w / 2, cz),
            s3d.arc(center=(cx, cz), r=r, start=0, end=-angle),
            (foot, -t / 2),
            (-foot, -t / 2),
            (-tx, tz),
            s3d.arc(center=(-cx, cz), r=r, start=180 + angle, end=180),
        ]
    )
    tool = s3d.at(s3d.extrude("underside", outline, d, both=True), rx=90)
    return s3d.intersect(body, tool)
