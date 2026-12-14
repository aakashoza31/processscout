import sand3d as s3d


def folding_brace():
    lower_link = lower_link_body()
    upper_link = brace_arm(lower_link, "upper_link", x=33.2, y=-4.64, z=24.25, rx=90, ry=29.52)
    return s3d.assembly("folding_brace", lower_link, upper_link)


def brace_arm(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    upper_link = s3d.at(upper_link_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", upper_link, frame, kind="continuous")
    return upper_link


def lower_link_body():
    brace_link_2 = s3d.transform(brace_link("lower_link_piece"), x=-5.3, y=0.52, z=15.88, rx=0, ry=0, rz=0)
    return s3d.group("lower_link", brace_link_2)


def upper_link_body(name):
    upper_link_piece = s3d.transform(brace_link(f"{name}_piece"), x=-38.5, y=7.64, z=-4.04, rx=90, ry=0, rz=180)
    return s3d.group(name, upper_link_piece)


def brace_link(
    name,
    length=92.08,
    width=18.56,
    height=31.81,
    pin=5.4,
    end_d=15,
    span=48,
    floor=-15.14,
    offset=-0.46,
):
    low = floor + end_d / 2
    high = low + height - end_d - 0.8
    rail = rail_section(name, span, end_d, width, offset, low)
    s3d.pocket(rail, s3d.rect(16, 7, r=2), on=s3d.grid(3, 1, 18, 0, on=s3d.Frame((0, offset, 0))))
    left = clevis_end(
        "low fork",
        -length / 2 + end_d / 2,
        low,
        end_d,
        7,
        offset,
        2,
        6.2,
        2.8,
        pin,
        floor,
        span,
        False,
    )
    right = clevis_end(
        "high fork",
        length / 2 - end_d / 2,
        high,
        end_d,
        8,
        offset,
        3,
        6.3,
        3.2,
        pin,
        floor,
        span,
        True,
    )
    return s3d.join(rail, left, right)


def rail_section(name, span, depth, width, offset, z):
    a = s3d.at(s3d.extrude(name, s3d.circle(39), span, both=True), ry=90, y=offset - 12.1, z=z)
    b = s3d.at(
        s3d.extrude("opposite curvature", s3d.circle(39), span, both=True),
        ry=90,
        y=offset + 12.1,
        z=z,
    )
    s3d.intersect(a, b)
    limit = s3d.at(s3d.extrude("limits", s3d.rect(span, width), depth, both=True), y=offset, z=z)
    return s3d.intersect(a, limit)


def clevis_end(name, x, z, d, neck, y, n, pitch, t, pin, floor, span, tall):
    sign = 1 if tall else -1
    shoulder_x = sign * (span / 2 + neck / 2 - 0.5)
    shoulder = s3d.at(
        s3d.extrude(name, s3d.rect(neck, 17.6), d, both=True),
        x=shoulder_x,
        y=y + 0.9,
        z=floor + d / 2,
    )
    if tall:
        profile = s3d.poly(
            [
                (-d / 2, floor - z),
                (0, floor - z),
                (d / 2, floor - z + d / 2),
                (d / 2, 0),
                s3d.arc(center=(0, 0), r=d / 2, start=0, end=180),
                (-d / 2, floor - z),
            ]
        )
        web_profile = s3d.poly(
            [
                (-d / 2, floor),
                (0, floor),
                (d / 2, floor + d / 2),
                (d / 2, floor + d),
                (-d / 2, floor + d),
            ]
        )
        web = s3d.at(s3d.extrude("solid heel", web_profile, (n - 1) * pitch + t, both=True), rx=90, x=x, y=y)
        s3d.join(shoulder, web)
    else:
        profile = s3d.poly(
            [
                (d / 2 + 1, -d / 2),
                (0, -d / 2),
                s3d.arc(center=(0, 0), r=d / 2, start=270, end=90),
                (d / 2 + 1, d / 2),
            ]
        )
    ear = s3d.at(s3d.extrude("ear", profile, t, both=True), rx=90)
    ears = s3d.at(ear, on=s3d.grid(1, n, 0, pitch, on=s3d.Frame((x, y, z))))
    s3d.join(shoulder, ears)
    s3d.hole(shoulder, pin, on=s3d.Frame((x, y, z), normal=(0, 1, 0)))
    return shoulder
