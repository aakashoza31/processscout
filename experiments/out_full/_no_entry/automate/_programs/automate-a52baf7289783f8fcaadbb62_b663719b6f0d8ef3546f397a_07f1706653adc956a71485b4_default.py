import sand3d as s3d
import math


def telescoping_link():
    sleeve_mount = sleeve_mount_body()
    sliding_rod = link(sleeve_mount, "sliding_rod", x=0.02, y=0.02, z=161.35)
    return s3d.assembly("telescoping_link", sleeve_mount, sliding_rod)


def link(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_rod = s3d.at(sliding_rod_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_rod, frame, kind="prismatic", range=(-62.6, 0))
    s3d.joint(f"{name}_spin", sliding_rod, frame, kind="continuous")
    return sliding_rod


def sleeve_mount_body():
    flanged_sleeve_piece = flanged_sleeve("sleeve_mount_piece")
    flanged_sleeve_piece = s3d.transform(flanged_sleeve_piece, x=0.02, y=0.02, z=57.18, rx=0, ry=0, rz=0)
    return s3d.group("sleeve_mount", flanged_sleeve_piece)


def sliding_rod_body(name):
    eye_rod_piece = eye_rod(f"{name}_piece")
    eye_rod_piece = s3d.transform(eye_rod_piece, x=0, y=0, z=-23.48, rx=0, ry=0, rz=-29.48)
    return s3d.group(name, eye_rod_piece)


def eye_rod(name, diameter=38.1, length=114.3, eye_d=34.64, eye_width=15.88, bore_d=19.05, height=150.67):
    bottom = -height / 2
    shoulder = bottom + length
    eye_z = height / 2 - eye_d / 2
    rod = s3d.at(s3d.cylinder(name, diameter, length), z=bottom)
    neck = eye_neck(diameter, eye_d, eye_width, shoulder, eye_z)
    eye = s3d.at(s3d.extrude("eye", s3d.circle(eye_d), eye_width, both=True), z=eye_z, rx=90)
    part = s3d.join(rod, neck, eye)
    return eye_bore(part, bore_d, eye_z)


def eye_neck(diameter, eye_d, width, shoulder, eye_z):
    return s3d.loft(
        "neck",
        s3d.station(shoulder, diameter, diameter),
        s3d.station((shoulder + eye_z) / 2, (diameter + eye_d) / 2, (diameter + width) / 2, n=3),
        s3d.station(eye_z, eye_d, width, n=12),
    )


def eye_bore(part, diameter, height):
    return s3d.hole(part, diameter, on=s3d.Frame((0, 0, height), normal=(0, 1, 0)))


def flanged_sleeve(
    name,
    flange_d=63.5,
    flange_t=9.52,
    bore_d=38.1,
    body_d=50.8,
    body_l=72.39,
    shoulder_r=5.08,
    height=114.42,
    bore_depth=95.25,
):
    top = height / 2
    upper_shoulder = top - flange_t
    lower_shoulder = upper_shoulder - body_l - 2 * shoulder_r
    bottom_flange = lower_shoulder - flange_t
    radius = body_d / 2
    rim = flange_d / 2
    profile = s3d.poly(
        [
            (0, -top),
            s3d.spline(
                [
                    (0, -top),
                    (radius / 2, -top + (bottom_flange + top) * 0.134),
                    (radius, bottom_flange),
                ],
                tangents=((1, 0), (0, 1)),
            ),
            (rim, bottom_flange),
            (rim, lower_shoulder),
            (radius + shoulder_r, lower_shoulder),
            s3d.arc(
                center=(radius + shoulder_r, lower_shoulder + shoulder_r),
                r=shoulder_r,
                start=270,
                end=180,
            ),
            (radius, upper_shoulder - shoulder_r),
            s3d.arc(
                center=(radius + shoulder_r, upper_shoulder - shoulder_r),
                r=shoulder_r,
                start=180,
                end=90,
            ),
            (rim, upper_shoulder),
            (rim, top),
            (0, top),
        ]
    )
    part = s3d.revolve(name, profile)
    return blind_bore(part, bore_d, bore_depth)


def blind_bore(part, diameter, depth):
    return s3d.hole(part, diameter, depth=depth, on=part.face("top"))
