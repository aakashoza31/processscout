import math

import sand3d as s3d


def curved_support_alone():
    b0 = curved_support_body()
    return s3d.assembly("curved_support_alone", b0)


def curved_support_body():
    return s3d.group(
        "curved_support_body",
        s3d.transform(curved_support("curved_support"), x=0, y=0, z=43.54, rx=0, ry=0, rz=0),
    )


def curved_support(
    name,
    width=31.08,
    length=146.78,
    height=87.08,
    bore_d=161,
    bore_x=71.92,
    thickness=10,
    post_width=10.37,
    post_y=-39,
    pad_pitch=120,
    bevel=1.4,
):
    back = -width / 2
    top = height / 2
    base_top = top - 65
    base_bottom = base_top - thickness
    end = length / 2 - 3
    pad_y = pad_pitch / 2
    outline = s3d.poly(
        [
            (back, -end),
            (width / 2 - 6, -end),
            (width / 2, -pad_y),
            (width / 2 - 6, -pad_y + thickness),
            (width / 2 - 6, pad_y - thickness),
            (width / 2, pad_y),
            (width / 2 - 6, end),
            (back, end),
        ]
    )
    plate = s3d.at(s3d.extrude(name, outline, thickness), z=base_bottom)
    plate = curve_bore(plate, bore_d, bore_x)
    plate = s3d.chamfer(plate, bevel, edges="top bottom")
    post_profile = s3d.poly(
        [
            (back, post_y - 3),
            (back + 4, post_y - 7),
            (back + post_width, post_y - 0.5),
            (back + post_width, post_y + 3),
            (back + 4, post_y + 9),
            (back, post_y + 5),
        ]
    )
    post = s3d.at(s3d.extrude("post", post_profile, top - base_top), z=base_top)
    socket_profile = s3d.poly(
        [
            (back, -post_y - 10),
            (back + post_width + 2, -post_y - 4),
            (back + post_width + 2, -post_y + 4),
            (back, -post_y + 10),
        ]
    )
    socket = s3d.at(s3d.extrude("socket", socket_profile, thickness), z=base_bottom - thickness)
    plate = s3d.join(plate, post, socket)
    plate = socket_opening(plate, back, -post_y, post_width, base_top, thickness)
    plate = pad_holes(plate, pad_pitch, 4, 11, base_top)
    plate = web_holes(plate, back + 5)
    foot = s3d.extrude(
        "end foot",
        s3d.poly(
            [
                (end, base_bottom + bevel),
                (length / 2, -height / 2),
                (length / 2 - 2, -height / 2),
                (pad_y, base_bottom),
            ]
        ),
        2,
        on=s3d.Frame((back, 0, 0), (1, 0, 0), (0, 0, 1)),
    )
    other = s3d.transform(s3d.copy(foot), mirror="y")
    return s3d.join(plate, foot, other)


def curve_bore(part, diameter, x):
    return s3d.hole(part, diameter, on=s3d.Frame((x, 0, 0)))


def pad_holes(part, pitch, x, diameter, z):
    frames = s3d.grid(1, 2, 0, pitch).move(x=x, z=z)
    part = s3d.pocket(part, s3d.polygon(6, diameter + 8), depth=2, on=frames)
    return s3d.pocket(part, s3d.polygon(6, diameter), on=frames)


def web_holes(part, x):
    part = s3d.hole(part, 4.2, on=s3d.grid(1, 2, 0, 49).move(x=x))
    return s3d.hole(part, 2.8, on=s3d.grid(1, 2, 0, 36).move(x=x - 0.5))


def socket_opening(part, back, y, w, z, t):
    profile = s3d.poly(
        [
            (back - t, y - 8),
            (back + 4, y - 8),
            (back + w, y - 2),
            (back + w, y + 2),
            (back + 4, y + 8),
            (back - t, y + 8),
        ]
    )
    return s3d.pocket(part, profile, depth=t * 2, on=s3d.Frame((0, 0, z)))
