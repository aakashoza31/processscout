import math

import sand3d as s3d


def rod_support_bracket_alone():
    b0 = rod_support_bracket_body()
    return s3d.assembly("rod_support_bracket_alone", b0)


def rod_support_bracket_body():
    return s3d.group(
        "rod_support_bracket_body",
        s3d.transform(rod_support_bracket("rod_support_bracket"), x=0, y=0, z=11, rx=0, ry=0, rz=0),
    )


def rod_support_bracket(
    name,
    length=42,
    depth=12,
    height=22,
    rail=7,
    upright_width=10,
    edge=1,
    roof_radius=2,
    bore=3.35,
    pitch=31,
    seat_d=8.2,
    seat_x=-6,
    seat_y=-2.4,
    tongue_width=4.4,
):
    base = s3d.at(
        s3d.extrude(name, s3d.rect(length, depth - edge), rail, both=True),
        y=-edge / 2,
        z=-height / 2 + rail / 2,
    )
    upright = rounded_upright("upright", upright_width, depth - edge, height - rail, roof_radius)
    upright = s3d.transform(
        upright, x=length / 2 - upright_width / 2, y=-edge / 2, z=-height / 2 + rail
    )
    bracket = s3d.join(base, upright)
    tongue = s3d.at(
        s3d.extrude("tongue", s3d.rect(tongue_width, edge), rail, both=True),
        x=tongue_width / 2,
        y=depth / 2 - edge / 2,
        z=-height / 2 + rail / 2,
    )
    bracket = s3d.join(bracket, tongue)
    s3d.hole(
        bracket,
        bore,
        on=s3d.grid(
            2, 1, pitch, on=s3d.Frame((0, -depth / 2, -height / 2 + rail / 2), normal=(0, -1, 0))
        ),
    )
    s3d.hole(
        bracket,
        3,
        on=s3d.Frame((length / 2, -edge / 2, height / 2 - roof_radius - 0.5), normal=(1, 0, 0)),
    )
    rod_seat(bracket, seat_d, seat_x, seat_y, depth / 2, -height / 2 + rail, rail)
    return bracket


def rounded_upright(name, width, depth, height, radius):
    p = s3d.poly(
        [
            (-depth / 2, 0),
            (depth / 2, 0),
            (depth / 2, height - radius),
            s3d.arc(center=(depth / 2 - radius, height - radius), r=radius, start=0, end=90),
            (-depth / 2 + radius, height),
            s3d.arc(center=(-depth / 2 + radius, height - radius), r=radius, start=90, end=180),
        ]
    )
    ob = s3d.extrude(name, p, width, both=True)
    return s3d.transform(ob, rx=90, rz=90)


def rod_seat(ob, diameter, x, y, half_depth, top, thickness):
    r = diameter / 2
    angle = 20
    dx = r * math.cos(math.radians(angle))
    dy = -r * math.sin(math.radians(angle))
    spread = (half_depth + y + dy) * 0.59 / 0.81
    profile = s3d.poly(
        [
            (x + dx + spread, -half_depth),
            (x + dx, y + dy),
            s3d.arc(center=(x, y), r=r, start=-angle, end=180 + angle),
            (x - dx - spread, -half_depth),
        ]
    )
    tool = s3d.at(s3d.extrude("seat", profile, thickness), z=top - thickness)
    return s3d.cut(ob, tool)
