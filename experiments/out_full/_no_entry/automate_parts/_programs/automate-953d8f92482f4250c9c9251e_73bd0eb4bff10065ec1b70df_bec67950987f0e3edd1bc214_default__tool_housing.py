import math

import sand3d as s3d


def tool_housing_alone():
    b0 = tool_housing_body()
    return s3d.assembly("tool_housing_alone", b0)


def tool_housing_body():
    return s3d.group(
        "tool_housing_body",
        s3d.transform(tool_housing("tool_housing"), x=0, y=0, z=60, rx=0, ry=0, rz=0),
    )


def tool_housing(
    name,
    w=60,
    length=350,
    h=120,
    wall=5,
    rear_length=55,
    nose_length=85,
    bore_d=42.85,
    roof=7.13,
    rail_z=-13.16,
):
    body = s3d.extrude(
        name, housing_section(w, h), length, both=True, on=s3d.Frame(normal=(0, 1, 0), up=(0, 0, 1))
    )
    envelope = s3d.extrude(
        "nose envelope",
        nose_profile(length, h, nose_length, 0, wall),
        w * 2,
        both=True,
        on=s3d.Frame(normal=(1, 0, 0), up=(0, 0, 1)),
    )
    body = s3d.intersect(body, envelope)
    cavity = s3d.extrude(
        "open cavity",
        cavity_section(w, h, wall, roof),
        length - rear_length - wall,
        on=s3d.Frame((0, -length / 2 + rear_length, 0), normal=(0, 1, 0), up=(0, 0, 1)),
    )
    limit = s3d.extrude(
        "cavity roof",
        nose_profile(length, h, nose_length, roof, wall),
        w * 2,
        both=True,
        on=s3d.Frame(normal=(1, 0, 0), up=(0, 0, 1)),
    )
    body = s3d.cut(body, s3d.intersect(cavity, limit))
    body = guide_rails(body, w, length, wall, rear_length, rail_z, nose_length)
    rear_ports(body, length, h, rear_length, bore_d)
    body = socket_shoulders(body, w, length, h, wall, rear_length)
    mounting_bores(body, w, length, h, wall)
    return s3d.transform(body, x=0.5, y=-11.73)


def housing_section(w, h):
    r = w / 3
    b = w / 6
    return s3d.poly(
        [
            (-w / 2, -h / 2 + b),
            (-w / 2, h / 2 - r),
            s3d.arc(center=(-w / 2 + r, h / 2 - r), r=r, start=180, end=90),
            (w / 2 - r, h / 2),
            s3d.arc(center=(w / 2 - r, h / 2 - r), r=r, start=90, end=0),
            (w / 2, -h / 2 + b),
            s3d.arc(center=(w / 2 - b, -h / 2 + b), r=b, start=0, end=-90),
            (-w / 2 + b, -h / 2),
            s3d.arc(center=(-w / 2 + b, -h / 2 + b), r=b, start=270, end=180),
        ]
    )


def cavity_section(w, h, t, roof):
    r = w / 2 - t
    spring = h / 2 - roof - r
    return s3d.poly(
        [
            (-w / 2 + 2 * t, -h),
            (-w / 2 + 2 * t, -h / 2 + t),
            s3d.arc(center=(-w / 2 + 2 * t, -h / 2 + 2 * t), r=t, start=270, end=180),
            (-r, spring),
            s3d.arc(center=(0, spring), r=r, start=180, end=0),
            (r, -h / 2 + 2 * t),
            s3d.arc(center=(w / 2 - 2 * t, -h / 2 + 2 * t), r=t, start=0, end=-90),
            (w / 2 - 2 * t, -h),
        ]
    )


def nose_profile(length, h, nose, t, rear_drop):
    end = length / 2
    return s3d.poly(
        [
            (-end, -h / 2 + rear_drop),
            (-end + length / 7, -h / 2),
            (end, -h / 2),
            (end, h / 2 - h / 3 - t),
            s3d.spline(
                [
                    (end, h / 2 - h / 3 - t),
                    (end - nose / 2, h / 2 - h / 12 - t),
                    (end - nose, h / 2 - t),
                ],
                tangents=((-1, 1), (-1, 0)),
            ),
            (-end + length / 7, h / 2 - t),
            (-end, h / 2 - t - rear_drop),
        ]
    )


def rear_ports(body, length, h, depth, d):
    frame = s3d.Frame((0, -length / 2, 0), normal=(0, -1, 0), up=(0, 0, 1))
    s3d.hole(body, d, depth=depth, on=s3d.grid(1, 2, 0, h / 2, on=frame))


def guide_rails(body, w, length, t, rear, z, nose):
    profile = s3d.poly(
        [(w / 2 - t, z - t * 2), (w / 2 - 2 * t, z - t), (w / 2 - 2 * t, z), (w / 2 - t, z)]
    )
    rail = s3d.extrude(
        "guide rail",
        profile,
        length - rear - nose / 2,
        on=s3d.Frame((0, -length / 2 + rear, 0), normal=(0, 1, 0), up=(0, 0, 1)),
    )
    return s3d.join(body, rail, s3d.transform(s3d.copy(rail), mirror="x"))


def socket_shoulders(body, w, length, h, t, rear):
    y = -length / 2 + rear
    block = s3d.extrude(
        "socket shoulders",
        housing_section(w, h),
        2 * t,
        on=s3d.Frame((0, y, 0), normal=(0, 1, 0), up=(0, 0, 1)),
    )
    s3d.hole(block, 31, depth=2 * t, on=s3d.Frame((0, y, h / 4), normal=(0, -1, 0)))
    s3d.hole(block, 37.06, depth=2 * t, on=s3d.Frame((0, y, -h / 4), normal=(0, -1, 0)))
    return s3d.join(body, block)


def mounting_bores(body, w, length, h, t):
    frame = s3d.Frame((0, -length / 2, -h / 2 + 2 * t), normal=(0, -1, 0), up=(0, 0, 1))
    s3d.hole(body, 2 * t, depth=length - 10 * t, on=s3d.grid(2, 1, w - 4 * t, on=frame))
    cross = s3d.Frame((w / 2, length / 7, -h / 2 + 3 * t), normal=(1, 0, 0), up=(0, 0, 1))
    s3d.hole(body, t, on=cross)
