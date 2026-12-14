import math

import sand3d as s3d


def thumb_screw_alone():
    b0 = thumb_screw_body()
    return s3d.assembly("thumb_screw_alone", b0)


def thumb_screw_body():
    return s3d.group(
        "thumb_screw_body",
        s3d.transform(thumb_screw("thumb_screw"), x=0, y=0, z=3.54, rx=0, ry=0, rz=0),
    )


def thumb_screw(
    name,
    shank_d=2.84,
    root_d=2.02,
    shank_l=4.76,
    head_d=5.56,
    pitch=0.635,
    base_z=1.45,
    ball_d=8.63,
    ball_z=-0.83,
    rim_r=0.37,
    drive_w=0.60,
    drive_l=2.28,
    drive_floor=1.76,
):
    screw = s3d.at(s3d.thread(name, shank_d, shank_l, pitch), z=base_z - shank_l, rz=220)
    core = s3d.at(s3d.cylinder("root", root_d, shank_l), z=base_z - shank_l)
    screw = s3d.join(screw, core)
    screw = lead_in(screw, shank_d, root_d, base_z - shank_l, base_z)
    head = button_head(head_d, base_z, ball_d, ball_z, rim_r)
    screw = s3d.join(screw, head)
    return cross_drive(screw, drive_l, drive_w, drive_floor, ball_d / 2 + ball_z - drive_floor)


def lead_in(ob, d, root, bottom, top):
    envelope = s3d.revolve(
        "tip_envelope",
        s3d.poly(
            [
                (0, bottom),
                (root / 2, bottom),
                (d / 2, bottom + (d - root) / 2),
                (d / 2, top),
                (0, top),
            ]
        ),
    )
    return s3d.intersect(ob, envelope)


def button_head(d, bottom, sphere_d, sphere_z, r):
    radius = d / 2
    sphere_r = sphere_d / 2
    shoulder = sphere_z + math.sqrt(sphere_r**2 - radius**2)
    angle = math.degrees(math.atan2(shoulder - sphere_z, radius))
    profile = s3d.poly(
        [
            (0, bottom),
            (radius - r, bottom),
            s3d.arc(center=(radius - r, bottom + r), r=r, start=-90, end=0),
            (radius, shoulder),
            s3d.arc(center=(0, sphere_z), r=sphere_r, start=angle, end=90),
            (0, bottom),
        ]
    )
    return s3d.revolve("head", profile)


def cross_drive(ob, length, width, floor, depth):
    reach = length
    outline = s3d.poly(
        [
            (-width / 2, -reach),
            (width / 2, -reach),
            (width / 2, -width / 2),
            (reach, -width / 2),
            (reach, width / 2),
            (width / 2, width / 2),
            (width / 2, reach),
            (-width / 2, reach),
            (-width / 2, width / 2),
            (-reach, width / 2),
            (-reach, -width / 2),
            (-width / 2, -width / 2),
        ]
    )
    tool = s3d.extrude("drive", outline, depth * 2, taper=-5)
    envelope = s3d.extrude("drive_envelope", s3d.circle(length), depth * 2, taper=-15)
    tool = s3d.at(s3d.intersect(tool, envelope), z=floor)
    return s3d.cut(ob, tool)
