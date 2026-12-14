import math

import sand3d as s3d


def swivel_base_alone():
    b0 = swivel_base_body()
    return s3d.assembly("swivel_base_alone", b0)


def swivel_base_body():
    return s3d.group(
        "swivel_base_body",
        s3d.transform(swivel_base("swivel_base"), x=0, y=0, z=6.35, rx=0, ry=0, rz=0),
    )


def swivel_base(
    name,
    diameter=88.9,
    thickness=12.7,
    corner=3.175,
    root=28.575,
    top_slot=17.45,
    left_slot=23.8,
    bottom_slot=14.27,
    right_slot=20.62,
    bore=6.35,
    cx=-0.29,
    cy=0.22,
):
    outline = []
    widths = (right_slot, top_slot, left_slot, bottom_slot)
    for index, width in enumerate(widths):
        notch_outline(
            outline,
            diameter / 2,
            corner,
            root,
            width,
            index * 90,
            widths[(index + 1) % len(widths)],
        )
    plate = s3d.extrude(name, s3d.poly(outline), thickness, both=True)
    s3d.hole(plate, bore)
    return s3d.at(plate, x=cx, y=cy)


def notch_outline(outline, radius, corner, root, width, angle, next_width):
    half = width / 2
    along = math.sqrt((radius - corner) ** 2 - (half + corner) ** 2)
    phi = math.degrees(math.atan2(half + corner, along))
    a = math.radians(angle)

    def point(x, y):
        return (x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a))

    outline.append(
        s3d.arc(center=point(along, -half - corner), r=corner, start=angle - phi, end=angle + 90)
    )
    outline.append(point(root, -half))
    outline.append(s3d.arc(center=point(root, 0), r=half, start=angle - 90, end=angle - 270))
    outline.append(point(along, half))
    outline.append(
        s3d.arc(center=point(along, half + corner), r=corner, start=angle - 90, end=angle + phi)
    )
    next_phi = math.degrees(math.asin((next_width / 2 + corner) / (radius - corner)))
    outline.append(s3d.arc(center=(0, 0), r=radius, start=angle + phi, end=angle + 90 - next_phi))
