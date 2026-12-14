import math

import sand3d as s3d


def recoil_housing_alone():
    b0 = recoil_housing_body()
    return s3d.assembly("recoil_housing_alone", b0)


def recoil_housing_body():
    return s3d.group(
        "recoil_housing_body",
        s3d.transform(recoil_housing("recoil_housing"), x=0, y=0, z=12, rx=0, ry=0, rz=0),
    )


def recoil_housing(
    name,
    length=70,
    width=39.6,
    height=24,
    wall=2,
    corner=4,
    bore=14,
    bore_y=9.8,
    groove_y=13.7,
    groove_width=4,
    groove_depth=3,
    lip=3,
    fixing_d=3,
    fixing_y=17.03,
    fixing_z=6.56,
    fixing_depth=10,
    window_length=22,
    window_height=8,
):
    frame = s3d.Frame((-length / 2, 0, 0), normal=(1, 0, 0))
    body = s3d.extrude(name, s3d.rect(width, height, r=corner), length, on=frame)
    cavity_profile = housing_cavity(width, height, wall, corner, bore, bore_y, lip)
    tool = s3d.extrude("interior", cavity_profile, length - wall, on=frame.offset(wall))
    body = s3d.cut(body, tool)
    body = guide_grooves(body, length, width, height, groove_y, groove_width, groove_depth, wall)
    body = end_openings(
        body, length, wall, bore, bore_y, fixing_d, fixing_y, fixing_z, fixing_depth
    )
    body = side_window(body, width, bore, window_length, window_height, wall)
    return body


def housing_cavity(width, height, wall, corner, bore, bore_y, lip):
    left = -width / 2 + wall
    top = height / 2 - wall
    radius = bore / 2
    return s3d.poly(
        [
            (left, -top + wall),
            s3d.arc(center=(left + wall, -top + wall), r=wall, start=180, end=270),
            (bore_y, -top),
            (bore_y - 0.4, -radius),
            s3d.arc(center=(bore_y, 0), r=radius, start=270, end=450),
            (bore_y - 0.4, radius),
            (bore_y, top),
            (left + wall, top),
            s3d.arc(center=(left + wall, top - wall), r=wall, start=90, end=180),
            (left, corner),
            (left + lip, corner + 0.4),
            (left + lip, -corner - 0.4),
            (left, -corner),
        ]
    )


def guide_grooves(body, length, width, height, position, width_g, depth, wall):
    top = height / 2
    half = width_g / 2
    profile = s3d.poly(
        [
            (position - half + 0.3, top),
            (position + half - 0.3, top),
            (position + half, top - depth),
            (position - half, top - depth),
        ]
    )
    tool = s3d.extrude(
        "upper_guide", profile, length, on=s3d.Frame((-length / 2, 0, 0), normal=(1, 0, 0))
    )
    lower = s3d.transform(s3d.copy(tool), mirror="z")
    body = s3d.cut(body, tool, lower)
    side = s3d.poly(
        [
            (-width / 2, -wall),
            (-width / 2 + wall + 1, -wall - 0.5),
            (-width / 2 + wall + 1, wall + 0.5),
            (-width / 2, wall),
        ]
    )
    tool = s3d.extrude(
        "side_guide", side, length, on=s3d.Frame((-length / 2, 0, 0), normal=(1, 0, 0))
    )
    return s3d.cut(body, tool)


def end_openings(body, length, wall, bore, bore_y, diameter, y, z, depth):
    body = s3d.hole(
        body, bore - 0.9, on=s3d.Frame((-length / 2, bore_y, 0), normal=(-1, 0, 0)), depth=wall
    )
    frames = s3d.grid(1, 2, 0, 2 * z, on=s3d.Frame((length / 2, y, 0), normal=(1, 0, 0)))
    return s3d.hole(body, diameter, on=frames, depth=depth)


def side_window(body, width, bore, length, height, wall):
    frame = s3d.Frame((bore, width / 2, -wall / 2), normal=(0, 1, 0))
    return s3d.pocket(body, s3d.rect(length, height), depth=height, on=frame)
