import math

import sand3d as s3d


def tray_base_alone():
    b0 = tray_base_body()
    return s3d.assembly("tray_base_alone", b0)


def tray_base_body():
    return s3d.group(
        "tray_base_body",
        s3d.transform(tray_base("tray_base"), x=0, y=0, z=19.05, rx=0, ry=0, rz=0),
    )


def tray_base(name, w=254, length=508, height=38.1, ball_d=25.4, pitch_r=25.66):
    t = height / 3
    r = w / 2 - t
    cy = length / 4
    base = s3d.extrude(name, s3d.rect(w, length), t, both=True)
    base = s3d.at(base, z=-height / 2 + t / 2)
    upper = s3d.at(s3d.extrude("rim", s3d.rect(w, length), height - t), z=-height / 2 + t)
    cavity = s3d.poly(
        [
            (-r, -length / 2 + 3 * t),
            (r - t, -length / 2 + t),
            (r, -length / 2 + t),
            (r, cy),
            s3d.arc(center=(0, cy), r=r, start=0, end=180),
            (-r, -length / 2 + 3 * t),
        ]
    )
    upper = s3d.pocket(upper, cavity, depth=height - t, on=upper.face("top"))
    base = s3d.join(base, upper)
    guides = guide_walls(t, cy, r, height - t)
    base = s3d.join(base, s3d.at(guides, z=-height / 2 + t))
    posts = s3d.cylinder("posts", ball_d, height - t)
    posts = s3d.at(
        posts,
        on=s3d.ring(3, pitch_r, start=30, on=s3d.Frame((t * 0.9, cy + t * 1.69, -height / 2 + t))),
    )
    return s3d.join(base, posts)


def guide_walls(t, cy, r, h):
    inner_r = r - t * 2
    outer_r = r - t
    wall_profile = s3d.poly(
        [
            (outer_r, -cy * 1.8),
            (outer_r, cy),
            s3d.arc(center=(0, cy), r=outer_r, start=0, end=60),
            (inner_r / 2, cy + inner_r * 0.866),
            s3d.arc(center=(0, cy), r=inner_r, start=60, end=0),
            (t * 4.3, cy - t * 4.5),
            (t * 4.3, cy - t * 6.5),
            (inner_r, cy - t * 9),
            (inner_r, -cy * 1.8),
        ]
    )
    walls = s3d.extrude("curved guide", wall_profile, h)
    triangle = s3d.extrude(
        "deflector", s3d.poly([(-t * 7, t * 2.5), (-t * 5.5, t * 8), (-t * 4.5, 0)]), h
    )
    top_triangle = s3d.extrude(
        "upper deflector",
        s3d.poly([(-t * 8, cy + t), (-t * 6.5, cy + t * 4), (-t * 3.5, cy + t * 4.5)]),
        h,
    )
    tab = s3d.at(s3d.extrude("tab", s3d.rect(t, t * 3), h), x=-t * 3, y=cy + t * 6.5, rz=30)
    rail_profile = s3d.poly(
        [
            (t * 4.3, -cy / 2),
            (t * 4.8, -cy / 2),
            (t * 4.8, -cy * 1.1),
            (t * 3.8, -cy * 1.25),
            (t * 3.5, -cy * 1.22),
            (t * 4.3, -cy * 1.08),
        ]
    )
    rail = s3d.extrude("rail", rail_profile, h)
    twin = s3d.transform(s3d.copy(rail), mirror="x")
    return s3d.join(walls, triangle, top_triangle, tab, rail, twin)
