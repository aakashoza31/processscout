import sand3d as s3d
import math


def articulated_crank():
    drive_arm = drive_arm_body()
    follower_arm = arm(drive_arm, "follower_arm", x=-32.2, y=19.9, z=69.33, rx=90, ry=-0.44)
    return s3d.assembly("articulated_crank", drive_arm, follower_arm)


def arm(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    follower_arm = s3d.at(follower_arm_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", follower_arm, frame, kind="continuous")
    return follower_arm


def drive_arm_body():
    crank_arm_1 = crank_arm("crank_arm_1")
    crank_arm_1 = s3d.transform(crank_arm_1, x=67.8, y=0, z=70.09, ry=-0.14)
    pivot_pin_piece = pivot_pin("pivot_pin")
    pivot_pin_piece = s3d.transform(pivot_pin_piece, x=-32.2, y=-14.9, z=69.33, ry=-0.44)
    return s3d.group("drive_arm", crank_arm_1, pivot_pin_piece)


def follower_arm_body(name):
    follower_arm_piece = crank_arm(f"{name}_piece")
    follower_arm_piece = s3d.transform(follower_arm_piece, x=0.01, y=0, z=19.9, rx=-90, rz=91.61)
    return s3d.group(name, follower_arm_piece)


def crank_arm(
    name,
    width=70.73,
    depth=39.8,
    length=140.01,
    waist=60,
    bore=20,
    counterbore=25,
    throat=10,
    pilot=6,
    pilot_pitch=100,
    front_depth=10,
    land=4.9,
):
    radius = width / 2
    offset = (length - width) / 2
    outline = s3d.poly(
        [
            (radius, offset),
            s3d.arc(center=(0, offset), r=radius, start=0, end=180),
            s3d.spline(
                [
                    (-radius, offset),
                    (-(radius + waist / 2) / 2, offset / 2),
                    (-waist / 2, 0),
                    (-(radius + waist / 2) / 2, -offset / 2),
                    (-radius, -offset),
                ],
                tangents=((0, -1), (0, -1)),
            ),
            s3d.arc(center=(0, -offset), r=radius, start=180, end=360),
            s3d.spline(
                [
                    (radius, -offset),
                    ((radius + waist / 2) / 2, -offset / 2),
                    (waist / 2, 0),
                    ((radius + waist / 2) / 2, offset / 2),
                    (radius, offset),
                ],
                tangents=((0, 1), (0, 1)),
            ),
        ]
    )
    part = s3d.at(s3d.extrude(name, outline, depth, both=True), rx=90)
    stepped_bore(
        part,
        depth=depth,
        bore=bore,
        counterbore=counterbore,
        throat=throat,
        front_depth=front_depth,
        land=land,
    )
    pilot_holes(part, depth=depth, diameter=pilot, pitch=pilot_pitch, reach=front_depth)
    return part


def stepped_bore(part, depth, bore, counterbore, throat, front_depth, land):
    front = s3d.Frame((0, -depth / 2, 0), (0, -1, 0))
    back = s3d.Frame((0, depth / 2, 0), (0, 1, 0))
    s3d.hole(part, throat, on=front)
    s3d.hole(part, bore, on=front, depth=front_depth)
    s3d.hole(part, counterbore, on=back, depth=depth - front_depth - land)


def pilot_holes(part, depth, diameter, pitch, reach):
    front = s3d.Frame((0, -depth / 2, 0), (0, -1, 0))
    s3d.hole(part, diameter, on=s3d.grid(1, 2, py=pitch, on=front), depth=reach)


def pivot_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(18.31), 10.0, both=True), rx=90)
