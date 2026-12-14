import sand3d as s3d
import math


def hand_clamp():
    fixed_arm = fixed_arm_body()
    moving_arm = arm(fixed_arm, "moving_arm", x=-3.18, y=-5.84, z=21.86, rx=-9.62, ry=-23.04, rz=-93.17)
    return s3d.assembly("hand_clamp", fixed_arm, moving_arm)


def arm(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    moving_arm = s3d.at(moving_arm_body(name), on=frame)
    s3d.joint(f"{name}_spin", moving_arm, frame, kind="continuous")
    return moving_arm


def fixed_arm_body():
    clamp_arm_2 = s3d.transform(clamp_arm("clamp_arm_2"), x=0, y=13.52, z=67.73, rx=113.34, ry=-8.84, rz=173.04)
    pivot_pin = s3d.transform(pivot_pin_part("pivot_pin"), x=1.52, y=3.56, z=44.54, rx=67.91, ry=11.72, rz=0)
    return s3d.group("fixed_arm", clamp_arm_2, pivot_pin)


def moving_arm_body(name):
    piece = s3d.transform(clamp_arm(f"{name}_piece"), x=-5.93, y=-1.97, z=0.5, rx=-90, ry=0, rz=-161.59)
    return s3d.group(name, piece)


def clamp_arm(name, length=62.5, width=15, height=25):
    radius = height / 2
    end_x = length / 2 - radius
    shank = s3d.at(
        s3d.extrude(name + "_shank", s3d.rect(length - radius, height), width, both=True),
        x=-radius / 2,
        rx=90,
    )
    end = s3d.at(s3d.extrude(name + "_end", s3d.circle(height), width, both=True), x=end_x, rx=90)
    arm = s3d.join(shank, end)
    bore = s3d.at(s3d.extrude(name + "_bore", s3d.circle(10), 8, both=True), x=-6.25, y=-3.5, rx=90)
    s3d.cut(arm, bore)
    return arm


def pivot_pin_part(name):
    return s3d.at(s3d.extrude(name, s3d.circle(10.0), 50.0, both=True), rx=90)
