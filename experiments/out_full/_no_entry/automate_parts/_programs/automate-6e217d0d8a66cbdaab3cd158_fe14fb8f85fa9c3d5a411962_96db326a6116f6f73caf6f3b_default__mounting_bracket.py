import math

import sand3d as s3d


def mounting_bracket_alone():
    b0 = mounting_bracket_body()
    return s3d.assembly("mounting_bracket_alone", b0)


def mounting_bracket_body():
    return s3d.group(
        "mounting_bracket_body",
        s3d.transform(mounting_bracket("mounting_bracket"), x=0, y=0, z=6.71, rx=0, ry=0, rz=0),
    )


def mounting_bracket(
    name,
    width=25,
    length=50,
    plate_t=5,
    boss_h=7,
    step=5,
    neck_length=20,
    window=5,
    rib_width=13,
    rib_t=5,
    rib_radius=4,
    bore=2,
    edge_r=0.5,
    base_z=-5.62,
):
    end_left = -width / 2 + step
    mid_right = width / 2 - step - edge_r
    outline = s3d.poly(
        [
            (-width / 2, -neck_length / 2),
            (end_left, -neck_length / 2),
            (end_left, -length / 2),
            (width / 2, -length / 2),
            (width / 2, -neck_length / 2),
            (mid_right, -neck_length / 2),
            (mid_right, neck_length / 2),
            (width / 2, neck_length / 2),
            (width / 2, length / 2),
            (end_left, length / 2),
            (end_left, neck_length / 2),
            (-width / 2, neck_length / 2),
        ],
        fillet=2 * edge_r,
    )
    plate = s3d.at(s3d.extrude(name, outline, plate_t), z=base_z)
    s3d.fillet(plate, edge_r, edges="top bottom")
    cut_windows(plate, window, length, plate_t, base_z)
    cut_bores(plate, width, length, plate_t, base_z, bore)
    rib = arched_rib(rib_width, rib_t, boss_h, rib_radius, base_z + plate_t, -edge_r * 3)
    s3d.join(plate, rib)
    return plate


def cut_windows(ob, window, length, t, z):
    frames = s3d.grid(1, 2, 0, length - 2 * window).move(z=z + t)
    s3d.pocket(ob, s3d.rect(window, window), depth=t, on=frames)


def cut_bores(ob, width, length, t, z, d):
    s3d.hole(ob, d, on=s3d.Frame((-width / 2 + t / 2, 0, z + t / 2), (0, 1, 0)))
    s3d.hole(ob, d, on=s3d.Frame((width / 2 - d, -length / 2, z + t / 2), (0, -1, 0)))


def arched_rib(w, t, h, r, z, x):
    shoulder = z + h - r
    profile = s3d.poly(
        [
            (-w / 2, z),
            (w / 2, z),
            (w / 2, shoulder),
            s3d.arc(center=(w / 2 - r, shoulder), r=r, start=0, end=90),
            (-w / 2 + r, z + h),
            s3d.arc(center=(-w / 2 + r, shoulder), r=r, start=90, end=180),
        ]
    )
    ob = s3d.extrude("rib", profile, t, both=True)
    s3d.fillet(ob, t / 10, edges="top bottom")
    return s3d.at(ob, rx=90, x=x)
