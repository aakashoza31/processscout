import sand3d as s3d
import math


def cam_linkage():
    base = base_body()
    sliding_spindle = spindle(base, "sliding_spindle", x=20.98, y=-27.8, z=85.38, rx=-179.32, ry=-4.95, rz=147.18)
    auxiliary_spindle = spindle(base, "auxiliary_spindle", x=74.02, y=6.72, z=49.68, rx=2.12, ry=4.53, rz=0.08)
    return s3d.assembly("cam_linkage", base, sliding_spindle, auxiliary_spindle)


def spindle(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    spindle_body_obj = s3d.at(spindle_body(name), on=frame)
    s3d.joint(f"{name}_slide", spindle_body_obj, frame, kind="prismatic", range=(-13, 13))
    s3d.joint(f"{name}_spin", spindle_body_obj, frame, kind="continuous")
    return spindle_body_obj


def base_body():
    mounting_plate_1 = s3d.transform(
        mounting_plate("mounting_plate_1"), x=63.98, y=-26.8, z=56.51, rx=2.12, ry=4.53, rz=0.08
    )
    crank_arm_1 = s3d.transform(crank_arm("crank_arm_1"), x=35.95, y=19.74, z=80.11)
    mounting_plate_2 = s3d.transform(mounting_plate("mounting_plate_2"), x=7.9, y=-18.3, z=59.7)
    cam_wheel_1 = s3d.transform(cam_wheel("cam_wheel_1"), x=-102.3, y=-12.11, z=53.35)
    cam_wheel_2 = s3d.transform(cam_wheel("cam_wheel_2"), x=13.49, y=-30.42, z=79.5, rx=0.68, ry=-4.95, rz=147.18)
    crank_arm_2 = s3d.transform(crank_arm("crank_arm_2"), x=57.66, y=5.14, z=74.13, rx=-4.45, ry=2.28, rz=-87.9)
    return s3d.group(
        "base_body", mounting_plate_1, crank_arm_1, mounting_plate_2, cam_wheel_1, cam_wheel_2, crank_arm_2
    )


def spindle_body(name):
    piece = s3d.transform(drive_shaft(f"{name}_piece"), z=19.95)
    return s3d.group(name, piece)


def mounting_plate(name, w=127, d=101.6, t=25.4):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    s3d.hole(plate, 12.7, on=[s3d.local(plate, -45.14, 0), s3d.local(plate, 10.6, 33.26)])
    return plate


def drive_shaft(name):
    return s3d.at(s3d.extrude(name, s3d.circle(12.7), 130.05, both=True))


def crank_arm(name, width=24.47, length=116.64, thick=6.35, shank_w=13.11, bore_d=12.7):
    hub_y = 18.26
    shank = s3d.extrude("shank", s3d.rect(shank_w, length), thick, both=True)
    hub = s3d.at(s3d.extrude("hub", s3d.circle(width), thick, both=True), y=hub_y)
    arm = s3d.join(shank, hub)
    s3d.hole(arm, bore_d, on=s3d.local(arm, y=hub_y))
    return arm


def cam_wheel(name, width=52.11, depth=51.08, thickness=12.7, bore_d=12.7):
    outer_d = width
    wheel = s3d.extrude(name, s3d.circle(outer_d), thickness, both=True)
    wheel = s3d.split(wheel, s3d.Frame(origin=(-16, -13.51, 0), normal=(0.6, 0.8, 0)), keep="above")
    s3d.hole(wheel, bore_d, on=(-4.36, -6.19))
    return wheel
