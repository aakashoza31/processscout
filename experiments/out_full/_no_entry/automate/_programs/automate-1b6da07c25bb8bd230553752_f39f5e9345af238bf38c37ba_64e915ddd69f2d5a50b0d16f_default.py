import math
import sand3d as s3d


def project_enclosure():
    fixed_housing = fixed_housing_body()
    sliding_cover = lid(fixed_housing, "sliding_cover", x=21.51, y=-16.48, z=20)
    return s3d.assembly(
        "project_enclosure", fixed_housing, sliding_cover, fixed_housing=fixed_housing, sliding_cover=sliding_cover
    )


def lid(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_cover = s3d.at(sliding_cover_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_cover, frame, kind="prismatic", range=(-20, 0))
    return sliding_cover


def fixed_housing_body():
    enclosure_base_piece = enclosure_base("fixed_housing_piece")
    enclosure_base_piece = s3d.transform(enclosure_base_piece, x=0.01, y=0.02, z=10, rx=0, ry=0, rz=0)
    return s3d.group("fixed_housing", enclosure_base_piece)


def sliding_cover_body(name):
    enclosure_lid_piece = enclosure_lid(f"{name}_piece")
    enclosure_lid_piece = s3d.transform(enclosure_lid_piece, x=-21.5, y=16.5, z=1, rx=0, ry=0, rz=0)
    return s3d.group(name, enclosure_lid_piece)


def enclosure_lid(name, w=50, d=40, t=2, hole_d=3, inset_x=3.5, inset_y=3.5):
    plate = s3d.extrude(name, s3d.rect(w, d, r=2), t, both=True)
    s3d.hole(plate, hole_d, on=s3d.grid(2, 2, w - 2 * inset_x, d - 2 * inset_y))
    return plate


def enclosure_base(
    name,
    w=50,
    d=40,
    h=20,
    wall=1,
    corner=2,
    screw=3,
    post_depth=10,
    mount_d=10,
    mount_step=2,
    mount_h=3,
    window=5,
):
    case = s3d.extrude(name, s3d.rect(w, d, r=corner), h, both=True)
    case = s3d.cut(
        case,
        s3d.at(s3d.extrude("cavity", cavity_profile(w, d, wall, corner), h - wall), z=-h / 2 + wall),
    )
    case = corner_holes(case, w, d, h, wall, corner, screw, post_depth)
    case = floor_mount(case, -4, -4, h, wall, mount_d, mount_step, mount_h, screw)
    case = floor_mount(case, 11, 6, h, wall, mount_d, mount_step, mount_h, screw)
    opening = s3d.at(
        s3d.extrude("window", s3d.rect(window, window), wall * 2, both=True),
        rx=90,
        y=-d / 2 + wall / 2,
        z=window / 2,
    )
    return s3d.cut(case, opening)


def cavity_profile(w, d, t, r):
    x = w / 2 - t
    y = d / 2 - t
    a = x - r
    b = y - r
    c = x - 3 * r - 1
    e = y - 3 * r - 1
    return s3d.poly(
        [
            (-c, -y),
            (c, -y),
            s3d.arc(center=(c, -b), r=r, start=270, end=360),
            (c + r, -b + t),
            s3d.arc(center=(c + 2 * r, -b + t), r=r, start=180, end=90),
            (a, -e - r),
            s3d.arc(center=(a, -e), r=r, start=270, end=360),
            (x, e),
            s3d.arc(center=(a, e), r=r, start=0, end=90),
            (c + 2 * r, b - t - r),
            s3d.arc(center=(c + 2 * r, b - t), r=r, start=270, end=180),
            (c + r, b),
            s3d.arc(center=(c, b), r=r, start=0, end=90),
            (-c, y),
            s3d.arc(center=(-c, b), r=r, start=90, end=180),
            (-c - r, b - t),
            s3d.arc(center=(-c - 2 * r, b - t), r=r, start=0, end=-90),
            (-a, e + r),
            s3d.arc(center=(-a, e), r=r, start=90, end=180),
            (-x, -e),
            s3d.arc(center=(-a, -e), r=r, start=180, end=270),
            (-c - 2 * r, -b + t + r),
            s3d.arc(center=(-c - 2 * r, -b + t), r=r, start=90, end=0),
            (-c - r, -b),
            s3d.arc(center=(-c, -b), r=r, start=180, end=270),
        ]
    )


def corner_holes(case, w, d, h, t, r, bore, depth):
    frames = s3d.grid(2, 2, w - 2 * (t + r + t / 2), d - 2 * (t + r + t / 2), on=s3d.Frame((0, 0, h / 2)))
    return s3d.hole(case, bore, depth=depth, on=frames)


def floor_mount(case, x, y, h, t, diameter, step, rise, bore):
    base = -h / 2 + t
    pad = s3d.at(s3d.cylinder("mount_base", diameter, step), x=x, y=y, z=base)
    boss = s3d.at(s3d.cylinder("mount_boss", diameter / 2, rise), x=x, y=y, z=base + step)
    case = s3d.join(case, pad, boss)
    return s3d.hole(case, bore, depth=step + rise - t, on=s3d.Frame((x, y, base + step + rise)))
